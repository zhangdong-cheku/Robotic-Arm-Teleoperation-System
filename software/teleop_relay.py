"""Remote Robotic Arm Teleoperation Relay — Watchdog, Safety Clamper & Episode Logger."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List, Sequence, Tuple

JOINT_BOUNDS_DEG: Tuple[Tuple[float, float], ...] = (
    (-165.0, 165.0),
    (-90.0, 90.0),
    (-135.0, 135.0),
    (-160.0, 160.0),
    (-110.0, 110.0),
)


@dataclass(frozen=True)
class TeleopFrame:
    seq: int
    timestamp_ms: int
    joints_deg: List[float]
    gripper_pct: float = 100.0


class TeleopSafetyGuard:
    """Enforces packet monotonicity, 250 ms heartbeat watchdog, and max joint velocity."""

    def __init__(self, timeout_ms: int = 250, max_step_deg: float = 12.0) -> None:
        self.timeout_ms = timeout_ms
        self.max_step_deg = max_step_deg
        self.last_seq: int = -1
        self.last_ts_ms: int | None = None
        self.last_safe_joints: List[float] | None = None
        self.estop_active: bool = False

    def check_watchdog(self, now_ms: int) -> bool:
        if self.last_ts_ms is not None and (now_ms - self.last_ts_ms) > self.timeout_ms:
            self.estop_active = True
        return self.estop_active

    def process_frame(self, frame: TeleopFrame) -> Tuple[bool, List[float], str]:
        if len(frame.joints_deg) != 5:
            return False, self.last_safe_joints or [0.0] * 5, "INVALID_DOF"
        if frame.seq <= self.last_seq:
            return False, self.last_safe_joints or [0.0] * 5, "OUT_OF_ORDER_SEQ"
        if self.last_ts_ms is not None and (frame.timestamp_ms - self.last_ts_ms) > self.timeout_ms:
            self.estop_active = True
            return False, self.last_safe_joints or [0.0] * 5, "WATCHDOG_ESTOP"

        clamped = [
            max(lo, min(hi, float(v)))
            for v, (lo, hi) in zip(frame.joints_deg, JOINT_BOUNDS_DEG)
        ]
        if self.last_safe_joints is not None:
            rate_limited: List[float] = []
            for prev, tgt in zip(self.last_safe_joints, clamped):
                delta = max(-self.max_step_deg, min(self.max_step_deg, tgt - prev))
                rate_limited.append(round(prev + delta, 3))
            clamped = rate_limited

        self.last_seq = frame.seq
        self.last_ts_ms = frame.timestamp_ms
        self.last_safe_joints = clamped
        return True, clamped, "OK"

    def clear_estop(self) -> None:
        self.estop_active = False
        self.last_ts_ms = None


def append_episode_jsonl(path: str | Path, frame: TeleopFrame) -> None:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(asdict(frame), ensure_ascii=False) + "\n")
