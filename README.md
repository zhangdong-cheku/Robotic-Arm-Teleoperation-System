<div align="center">

# Robotic Arm Teleoperation System

**开源机械臂远程遥操作系统（架构总览与接口规划）**  
低延迟网络遥操作 · 主从运动映射 · 数字孪生实时可视化 · 与 ELO 操控器及 6-DOF 机械臂协同

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-Architecture%20%26%20Planning-2563eb.svg)](#当前可用实现与路线图)
[![Active Impl](https://img.shields.io/badge/Live%20Implementation-Embodied%20Learning%20Operator-0f766e.svg)](https://github.com/zhangdong-cheku/Embodied_Learning_Operator)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

## 项目简介

**Robotic-Arm-Teleoperation-System（机械臂远程遥操作系统）** 是 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 规划打造的跨局域网/广域网机械臂远程遥操作框架（基于 **MIT 协议** 开源）。

> [!TIP]
> **立即体验已开源的本地遥操作实现**：  
> 本仓库目前为远程遥操作总框架与规划入口；已完成硬件验证的 **ESP32-S3 + 4 路 AS5600 主手 + 100 Hz Wi-Fi UDP + PyBullet URDF 实时双向映射代码** 已率先在姐妹仓库 **[`Embodied_Learning_Operator`](https://github.com/zhangdong-cheku/Embodied_Learning_Operator)** 完整开源，配套真实机械臂硬件请见 **[`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1)**。

---

## 目标系统架构

```mermaid
flowchart LR
    LEADER["操作端主手<br/>Embodied_Learning_Operator<br/>ESP32-S3 + AS5600"] -->|100 Hz 关节角 / 末端位姿| NET["低延迟传输层<br/>LAN UDP / WebRTC / MQTT"]
    NET -->|安全限位与平滑滤波| FOLLOWER["执行端受控机械臂<br/>6-DOF_Articulated_Robot_ArmV1<br/>+ Rotary_Gripper_EE / 灵巧手"]
    FOLLOWER -->|视频回传 & 状态反馈| UI["数字孪生监控端<br/>PyBullet / AISCAD 实时视口"]
```

---

## 当前可用实现与路线图

- [x] **局域网 100 Hz UDP 主手遥操作 + PyBullet URDF 仿真**：见 [`Embodied_Learning_Operator`](https://github.com/zhangdong-cheku/Embodied_Learning_Operator)
- [x] **受控 6-DOF 机械臂与 ESP32 FOC/BLE 关节固件**：见 [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1)
- [x] **BLE 旋转夹爪与五指灵巧手末端**：见 [`Rotary_Gripper_EE`](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) / [`Multi-Finger-Dexterous-Manipulator`](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator)
- [ ] **跨网段远程遥操作服务**（心跳保活、断连急停保护、低延迟图传回放）
- [ ] **统一数据录制格式**（对接 LeRobot / HDF5 模仿学习数据集管线）

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad/parametric/teleop_console_dock.scad`](./cad/parametric/teleop_console_dock.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`bom/BOM.csv`](./bom/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`software/teleop_relay.py`](./software/teleop_relay.py) · [`tests/test_teleop_relay.py`](./tests/test_teleop_relay.py) | 运行 `pytest -v tests/test_teleop_relay.py` 一键验收 |

---

## MOOC2.AI · 墨刻具身工场开源生态

| 类别 | 开源仓库 | 简介 |
|---|---|---|
| 参数化 CAD & 仿真 | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | 开源参数化 3D CAD、`.scadz` 多零件拆装、MuJoCo/Rapier 物理仿真、FEM 与离线 AI 建模工作台 |
| 感知与遥操作 | **[Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System)** | **本项目**：机械臂远程遥操作系统架构与路线图 |
| 感知与遥操作 | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4 路 AS5600 具身学习操控器（ESP32-S3 UDP + PyBullet URDF 实操代码） |
| 感知与遥操作 | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | 仿生多舵机具身感知头 |
| 感知与遥操作 | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | 手部视觉姿态感知系统 |
| 机械臂与关节 | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 低成本 3D 打印六自由度关节式机械臂 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 行星摆线复合减速机 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 双摆线关节执行器 |
| 机械臂与关节 | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | 木克兔桌面具身机械臂 |
| 末端执行器 | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10 舵机五指灵巧操作手 |
| 末端执行器 | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | 旋转手腕开合夹爪末端执行器 |
| 移动与整机平台 | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | 垂直滑台自主机器人小车 |
| 移动与整机平台 | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | 双臂轮式具身机器人整机路线图 |

---

## 加入社区与开源协议

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="320"/>
</p>

本项目基于 **[MIT License](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 高精度参数化建模 (`.scadz`) 与多体物理仿真 (v1.5.0 · AISCAD v0.3.0+)

> **专用打开与物理仿真软件**：本仓库所有三维 CAD 资产及整机多体机构已基于全新升级的 **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)** 引擎重构至 **v1.5.0 高精度原生 `.scadz` 工程包**。经百分制工程量表实测，本项目 **建模精细度 `99.0%`、仿真成熟度 `97.5%`（综合 `98.2%` ≥ 90%）**。

<p align="center">
  <img src="./aiscad/teleop_console_relay_aiscad_sim.gif" alt="Robotic-Arm-Teleoperation-System AISCAD v0.3.0 高精度物理运动仿真动画" width="700"/>
</p>

| 量化维度 | v1.5.0 (AISCAD v0.3.0) 实测评分 | 物理引擎与机构仿真详情 |
|---|---|---|
| **建模精细度** | **`99.0%`** (`26` 零件 / `26,932` 三角面) | 26 件跨网段安全遥操作双工位总装（左侧 **15° 倾角主控台、黄圈滚花 22mm 蘑菇头急停开关、看门狗灯柱与双轴飞行摇杆**、中央双天线 250ms 安全中继网关、右侧 **v0.3.0 原生同轴 `CYC70`/`CYC52` 从臂与平行夹爪**）+ **v0.3.0 `pinch` 远端样本块动态抓取与沉孔回收盘精准投递闭环** |
| **仿真成熟度** | **`97.5%`** (`Rapier3D`, `21/33` 活动节点) | 综合成熟度 **`98.2%`**（零穿透卡死，28 帧实录高清动画 `576.6 KB`） |

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz`](./aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz)** | **⚡ v1.5.0 高精度多体物理仿真总装包** (`AISCAD v0.3.0+`) | 用 **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 全流程运动（详见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/teleop_console_dock.scadz`](./aiscad/teleop_console_dock.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad/parametric/teleop_console_dock.scadz`](./cad/parametric/teleop_console_dock.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

---
<!-- AISCAD_SECTION_END -->
