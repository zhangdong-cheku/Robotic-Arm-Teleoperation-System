# Robotic Arm Teleoperation System — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../bom/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 操控台与急停中继增量约 ¥130（完整主从硬件总计约 ¥1,650）
- **Machine-Readable BOM**: [`../bom/BOM.csv`](../bom/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 主手系统 | Embodied_Learning_Operator (ELO) | 4路 AS5600 主手 | 1套 | ¥120 | 见 ELO 仓库 |
| 受控执行端 | 6-DOF_Articulated_Robot_ArmV1 + 末端 | 受控机械臂 | 1套 | ¥1400 | 见六轴机械臂仓库 |
| 操控台 | 3D 打印桌面底座 + 22mm 急停开关 | 1NC+1NO 自锁蘑菇头 | 1套 | ¥35 | cad/parametric/teleop_console_dock.scad |
| 视觉回传 | 低延迟 USB / ESP32-S3-CAM 摄像头 | 腕部+全局双视角 | 2 | ¥90 | 远程操作深度感知 |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad/parametric/teleop_console_dock.scad`](../cad/parametric/teleop_console_dock.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `PLA+ / PETG | 底座 4 层壁、35% 填充 + 底部防滑硅胶脚垫`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: Leader: ELO (`ESP32-S3`) + NC Ø22 mm E-STOP; Transport: LAN UDP (`< 10 ms`) or WAN VPN/WebRTC relay; Follower: 5-axis FOC arm + BLE/serial bridge + low-latency camera feedback.
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_teleop_relay.py
   ```
3. Reference SDK module: [`../software/teleop_relay.py`](../software/teleop_relay.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 运行 `pytest tests/test_teleop_relay.py` 全部通过（2/2）。
- [ ] 模拟拔掉网线超过 250 ms，验证 `TeleopSafetyGuard` 立即置位 `WATCHDOG_ESTOP` 并向执行端下发 `STANDBY`。
- [ ] 录制一段 10 秒操作轨迹，确认生成的 `.jsonl` 文件时间戳单调递增且所有关节角在安全包络内。
