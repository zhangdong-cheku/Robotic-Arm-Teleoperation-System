"""Convert recorded Teleop JSONL episodes into LeRobot v2 Tabular Dataset layout (v1.3.0)."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import List


def convert_jsonl_to_lerobot(jsonl_path: str | Path, output_dir: str | Path, fps: int = 50) -> Path:
    src = Path(jsonl_path)
    out = Path(output_dir)
    (out / "meta").mkdir(parents=True, exist_ok=True)
    (out / "data" / "chunk-000").mkdir(parents=True, exist_ok=True)

    rows: List[dict] = [json.loads(line) for line in src.read_text(encoding="utf-8").splitlines() if line.strip()]
    csv_out = out / "data" / "chunk-000" / "episode_000000.csv"
    with csv_out.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["frame_index", "timestamp_s", "j1", "j2", "j3", "j4", "j5", "gripper_pct"])
        t0 = rows[0]["timestamp_ms"] if rows else 0
        for idx, r in enumerate(rows):
            j = r["joints_deg"]
            writer.writerow([idx, round((r["timestamp_ms"] - t0) / 1000.0, 4), *j, r.get("gripper_pct", 100.0)])

    (out / "meta" / "info.json").write_text(
        json.dumps({"codebase_version": "v2.0", "robot_type": "teleop_6dof_arm", "fps": fps, "total_frames": len(rows)}, indent=2) + "\n",
        encoding="utf-8",
    )
    (out / "meta" / "episodes.jsonl").write_text(
        json.dumps({"episode_index": 0, "tasks": ["remote_teleop"], "length": len(rows)}) + "\n",
        encoding="utf-8",
    )
    return out
