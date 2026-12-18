"""LAN UDP Teleoperation Relay Server with 250 ms Watchdog & Physical E-STOP Latch (v1.3.0).

Accepts:
  - ELO binary UDP frames: `0xAA 0x55 0x03 0x01 <count> <dev_id> <int16_be * count>`
  - JSON TeleopFrame datagrams: `{"seq": 1, "timestamp_ms": 100, "joints_deg": [...]}`
  - Physical E-STOP ESP32 datagrams: `b"ESTOP:1"` (latches STANDBY immediately) / `b"ESTOP:RESET"`
Forwards rate-clamped, safety-checked frames to the follower arm UDP/BLE sink and optional JSONL log.
"""

from __future__ import annotations

import json
import socket
import struct
import time
from pathlib import Path
from typing import Callable, List, Optional, Tuple

from teleop_relay import TeleopFrame, TeleopSafetyGuard, append_episode_jsonl

ELO_HEADER = b"\xAA\x55\x03\x01"


def encode_follower_ble_struct(joints_deg: List[float]) -> bytes:
    """Encode 5-DOF follower target into DengFOC V2/6-DOF big-endian struct packet (`0xAA 0x55 0x03 0x01 0x05 ...`)."""
    buf = bytearray([0xAA, 0x55, 0x03, 0x01, 5])
    for idx, deg in enumerate(joints_deg[:5], start=1):
        raw = max(-32768, min(32767, int(round(float(deg) * 10.0))))
        buf.extend(struct.pack(">Bh", idx, raw))
    return bytes(buf)


class TeleopRelayNode:
    """Deterministic UDP packet processor wrapping TeleopSafetyGuard + physical E-STOP latch."""

    def __init__(
        self,
        timeout_ms: int = 250,
        max_step_deg: float = 12.0,
        episode_log: Optional[str | Path] = None,
        follower_sink: Optional[Callable[[bytes], None]] = None,
    ) -> None:
        self.guard = TeleopSafetyGuard(timeout_ms=timeout_ms, max_step_deg=max_step_deg)
        self.episode_log = Path(episode_log) if episode_log else None
        self.follower_sink = follower_sink
        self._auto_seq = 0
        self.hw_estop_latched = False
        self.forwarded_packets: List[bytes] = []
        self.standby_events: int = 0

    def _trigger_standby(self) -> bytes:
        self.standby_events += 1
        pkt = b"STANDBY\n"
        if self.follower_sink is not None:
            self.follower_sink(pkt)
        return pkt

    def handle_datagram(self, data: bytes, now_ms: Optional[int] = None) -> Tuple[bool, str, Optional[bytes]]:
        ts = int(time.time() * 1000) if now_ms is None else int(now_ms)
        text = data.decode("utf-8", errors="ignore").strip()

        if text.startswith("ESTOP:1"):
            self.hw_estop_latched = True
            self.guard.estop_active = True
            return False, "HW_ESTOP_LATCHED", self._trigger_standby()

        if text.startswith("ESTOP:RESET"):
            self.hw_estop_latched = False
            self.guard.clear_estop()
            return True, "ESTOP_CLEARED", None

        if self.hw_estop_latched:
            return False, "HW_ESTOP_ACTIVE", self._trigger_standby()

        if len(data) >= 6 and data[:4] == ELO_HEADER:
            count = data[4]
            if len(data) != 6 + count * 2:
                return False, "BAD_ELO_LEN", None
            vals = [struct.unpack_from(">h", data, 6 + i * 2)[0] / 10.0 for i in range(count)]
            while len(vals) < 5:
                vals.append(0.0)
            self._auto_seq += 1
            frame = TeleopFrame(seq=self._auto_seq, timestamp_ms=ts, joints_deg=vals[:5])
        else:
            payload = json.loads(text)
            frame = TeleopFrame(
                seq=int(payload["seq"]),
                timestamp_ms=int(payload.get("timestamp_ms", ts)),
                joints_deg=[float(x) for x in payload["joints_deg"]],
                gripper_pct=float(payload.get("gripper_pct", 100.0)),
            )

        ok, safe_joints, status = self.guard.process_frame(frame)
        if not ok:
            if status == "WATCHDOG_ESTOP":
                return False, status, self._trigger_standby()
            return False, status, None

        out_pkt = encode_follower_ble_struct(safe_joints)
        self.forwarded_packets.append(out_pkt)
        if self.follower_sink is not None:
            self.follower_sink(out_pkt)
        if self.episode_log is not None:
            append_episode_jsonl(
                self.episode_log,
                TeleopFrame(seq=frame.seq, timestamp_ms=frame.timestamp_ms, joints_deg=safe_joints, gripper_pct=frame.gripper_pct),
            )
        return True, "OK", out_pkt

    def poll_watchdog(self, now_ms: int) -> Optional[bytes]:
        was_estop = self.guard.estop_active
        if self.guard.check_watchdog(now_ms) and not was_estop:
            return self._trigger_standby()
        return None


def serve_udp_loop(listen_host: str = "0.0.0.0", listen_port: int = 40001, follower_addr: Tuple[str, int] = ("127.0.0.1", 40002), max_packets: int = 0) -> None:
    tx_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    node = TeleopRelayNode(follower_sink=lambda pkt: tx_sock.sendto(pkt, follower_addr))
    rx_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    rx_sock.bind((listen_host, listen_port))
    rx_sock.settimeout(0.05)
    processed = 0
    try:
        while max_packets <= 0 or processed < max_packets:
            now_ms = int(time.time() * 1000)
            try:
                data, _ = rx_sock.recvfrom(2048)
                node.handle_datagram(data, now_ms=now_ms)
                processed += 1
            except socket.timeout:
                node.poll_watchdog(now_ms)
    finally:
        rx_sock.close()
        tx_sock.close()
