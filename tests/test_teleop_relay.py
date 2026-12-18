import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "software"))
from teleop_relay import TeleopFrame, TeleopSafetyGuard, append_episode_jsonl


def test_rate_limit_and_watchdog():
    guard = TeleopSafetyGuard(timeout_ms=250, max_step_deg=10.0)
    ok, q1, status = guard.process_frame(TeleopFrame(1, 1000, [0, 0, 0, 0, 0]))
    assert ok and status == "OK" and q1 == [0.0, 0.0, 0.0, 0.0, 0.0]

    # Jump of 50 deg should be rate-limited to +10 deg
    ok, q2, status = guard.process_frame(TeleopFrame(2, 1020, [50, 0, 0, 0, 0]))
    assert ok and q2[0] == 10.0

    # Stale sequence rejected
    ok, _q, status = guard.process_frame(TeleopFrame(2, 1040, [20, 0, 0, 0, 0]))
    assert not ok and status == "OUT_OF_ORDER_SEQ"

    # Gap > 250ms triggers watchdog E-STOP
    ok, _q, status = guard.process_frame(TeleopFrame(3, 1400, [20, 0, 0, 0, 0]))
    assert not ok and status == "WATCHDOG_ESTOP" and guard.estop_active


def test_episode_jsonl_logger(tmp_path):
    log_path = tmp_path / "ep001.jsonl"
    append_episode_jsonl(log_path, TeleopFrame(1, 1000, [1, 2, 3, 4, 5], 80.0))
    row = json.loads(log_path.read_text(encoding="utf-8").strip())
    assert row["seq"] == 1 and row["gripper_pct"] == 80.0
