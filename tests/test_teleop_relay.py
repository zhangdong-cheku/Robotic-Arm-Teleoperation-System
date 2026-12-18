import socket
import struct
import sys
import threading
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "software"))
from lerobot_exporter import convert_jsonl_to_lerobot
from relay_server import TeleopRelayNode, serve_udp_loop
from teleop_relay import TeleopFrame, TeleopSafetyGuard, append_episode_jsonl


def test_rate_limiting_and_watchdog():
    guard = TeleopSafetyGuard(timeout_ms=250, max_step_deg=10.0)
    ok, joints, status = guard.process_frame(TeleopFrame(1, 1000, [0, 0, 0, 0, 0]))
    assert ok and status == "OK"

    ok, joints, _ = guard.process_frame(TeleopFrame(2, 1050, [45, 0, 0, 0, 0]))
    assert ok and joints[0] == 10.0

    ok, _, status = guard.process_frame(TeleopFrame(1, 1060, [0, 0, 0, 0, 0]))
    assert not ok and status == "OUT_OF_ORDER_SEQ"

    ok, _, status = guard.process_frame(TeleopFrame(3, 1400, [10, 0, 0, 0, 0]))
    assert not ok and status == "WATCHDOG_ESTOP" and guard.estop_active


def test_relay_node_hw_estop_elo_binary_and_lerobot_export(tmp_path):
    sunk: list[bytes] = []
    ep_file = tmp_path / "episode.jsonl"
    node = TeleopRelayNode(timeout_ms=250, episode_log=ep_file, follower_sink=sunk.append)

    elo_pkt = b"\xAA\x55\x03\x01\x04\x01" + struct.pack(">hhhh", 100, -50, 200, 0)
    ok, status, out = node.handle_datagram(elo_pkt, now_ms=1000)
    assert ok and status == "OK" and out is not None and out[:5] == b"\xAA\x55\x03\x01\x05"

    # Watchdog poll >250ms triggers STANDBY
    wd_pkt = node.poll_watchdog(1300)
    assert wd_pkt == b"STANDBY\n"

    # Physical E-STOP latches STANDBY and blocks motion until ESTOP:RESET
    ok, status, _ = node.handle_datagram(b"ESTOP:1", now_ms=1310)
    assert not ok and status == "HW_ESTOP_LATCHED"
    ok, status, _ = node.handle_datagram(elo_pkt, now_ms=1320)
    assert not ok and status == "HW_ESTOP_ACTIVE"
    ok, status, _ = node.handle_datagram(b"ESTOP:RESET", now_ms=1330)
    assert ok and status == "ESTOP_CLEARED"

    ds_dir = convert_jsonl_to_lerobot(ep_file, tmp_path / "lerobot_out")
    assert (ds_dir / "meta" / "info.json").exists()
    assert (ds_dir / "data" / "chunk-000" / "episode_000000.csv").exists()


def test_live_localhost_udp_relay_loopback():
    follower_rx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    follower_rx.bind(("127.0.0.1", 0))
    follower_rx.settimeout(2.0)
    follower_port = follower_rx.getsockname()[1]

    # Pick an ephemeral relay port
    probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    probe.bind(("127.0.0.1", 0))
    relay_port = probe.getsockname()[1]
    probe.close()

    t = threading.Thread(
        target=serve_udp_loop,
        kwargs={"listen_host": "127.0.0.1", "listen_port": relay_port, "follower_addr": ("127.0.0.1", follower_port), "max_packets": 1},
        daemon=True,
    )
    t.start()

    tx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    elo_pkt = b"\xAA\x55\x03\x01\x04\x01" + struct.pack(">hhhh", 150, 200, -100, 50)
    tx.sendto(elo_pkt, ("127.0.0.1", relay_port))
    forwarded, _ = follower_rx.recvfrom(1024)
    tx.close()
    follower_rx.close()
    t.join(timeout=2.0)
    assert forwarded[:5] == b"\xAA\x55\x03\x01\x05"
