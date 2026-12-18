<div align="center">

# Robotic Arm Teleoperation System

**Open-Source Remote Robotic Arm Teleoperation Architecture & Roadmap**  
Low-Latency Teleoperation · Leader–Follower Retargeting · Digital Twin Feedback · Companion to ELO & 6-DOF Robotic Arm

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-Architecture%20%26%20Planning-2563eb.svg)](#available-implementations--roadmap)
[![Active Impl](https://img.shields.io/badge/Live%20Implementation-Embodied%20Learning%20Operator-0f766e.svg)](https://github.com/zhangdong-cheku/Embodied_Learning_Operator)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

## Overview

**Robotic-Arm-Teleoperation-System** is the remote robotic arm teleoperation architecture repository by **MOOC2.AI · ZhangGong Garage** under the **[MIT License](./LICENSE)**.

> [!TIP]
> **Looking for runnable code right now?**  
> Our active local teleoperation stack (**ESP32-S3 + 4× AS5600 leader arm + 100 Hz Wi-Fi UDP + real-time PyBullet URDF mapping**) is already open-sourced in **[`Embodied_Learning_Operator`](https://github.com/zhangdong-cheku/Embodied_Learning_Operator)**, paired with the physical follower arm in **[`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1)**.

---

## Target Architecture

```mermaid
flowchart LR
    LEADER["Leader Arm<br/>Embodied_Learning_Operator<br/>ESP32-S3 + AS5600"] -->|100 Hz Joint / Pose Stream| NET["Low-Latency Transport<br/>LAN UDP / WebRTC / MQTT"]
    NET -->|Safety Limits & Filtering| FOLLOWER["Follower Arm<br/>6-DOF_Articulated_Robot_ArmV1<br/>+ End-Effector"]
    FOLLOWER -->|Video & Joint Telemetry| UI["Digital Twin Console<br/>PyBullet / AISCAD"]
```

---

## Available Implementations & Roadmap

- [x] **LAN 100 Hz UDP leader-arm teleoperation + PyBullet URDF**: [`Embodied_Learning_Operator`](https://github.com/zhangdong-cheku/Embodied_Learning_Operator)
- [x] **Follower 6-DOF arm & ESP32 FOC/BLE firmware**: [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1)
- [x] **End-effectors**: [`Rotary_Gripper_EE`](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) & [`Multi-Finger-Dexterous-Manipulator`](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator)
- [ ] **WAN remote teleoperation relay** (heartbeat watchdog, e-stop failsafe, low-latency camera feedback)
- [ ] **Standardized episode recording** (compatible with LeRobot / HDF5 imitation learning datasets)

---

## Community & License

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
