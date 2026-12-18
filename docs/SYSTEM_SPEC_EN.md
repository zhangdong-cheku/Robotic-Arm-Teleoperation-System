# Robotic Arm Teleoperation System — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**Robotic Arm Teleoperation System (`Robotic-Arm-Teleoperation-System`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `MIT`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>software/teleop_relay.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: Operator side mounts `Embodied_Learning_Operator` onto parametric [`teleop_console_dock.scad`](../cad/parametric/teleop_console_dock.scad) (with Ø22 mm E-STOP); follower side is `6-DOF_Articulated_Robot_ArmV1` + end-effector.
- **Parametric CAD Add-on**: [`cad/parametric/teleop_console_dock.scad`](../cad/parametric/teleop_console_dock.scad) (Ergonomic desktop console dock integrating the ELO leader arm, 22 mm E-STOP cutout, and USB-C strain relief)
- **Fabrication Profile**: `PLA+ / PETG | 底座 4 层壁、35% 填充 + 底部防滑硅胶脚垫`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: Leader: ELO (`ESP32-S3`) + NC Ø22 mm E-STOP; Transport: LAN UDP (`< 10 ms`) or WAN VPN/WebRTC relay; Follower: 5-axis FOC arm + BLE/serial bridge + low-latency camera feedback.
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: `TeleopFrame(seq, timestamp_ms, joints_deg[5], gripper_pct)` with strict monotonic `seq`, `≤ 250 ms` heartbeat deadline, `±12°/frame` slew clamp, and JSONL episode logging.
- **Reference Python SDK**: [`software/teleop_relay.py`](../software/teleop_relay.py)
- **Automated Test Suite**: [`tests/test_teleop_relay.py`](../tests/test_teleop_relay.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
