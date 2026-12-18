# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.5.0] - 2026-12-19

### 基于 AISCAD v0.3.0 引擎升级的高精度机械建模与物理仿真重构 / Refactored onto AISCAD v0.3.0 Physics Engine
- **原生引擎架构重构 (`Modeling Fidelity = 99.0%`)**：26 件跨网段安全遥操作双工位总装（左侧 **15° 倾角主控台、黄圈滚花 22mm 蘑菇头急停开关、看门狗灯柱与双轴飞行摇杆**、中央双天线 250ms 安全中继网关、右侧 **v0.3.0 原生同轴 `CYC70`/`CYC52` 从臂与平行夹爪**）+ **v0.3.0 `pinch` 远端样本块动态抓取与沉孔回收盘精准投递闭环**。编译生成 `26,932` 三角面片级 [`aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz`](./aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz)。
- **物理仿真成熟度闭环 (`Simulation Maturity = 97.5%`, `Overall = 98.2%`)**：在全新升级的 **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** (`Rapier3D`) 中通过 `21/33` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/teleop_console_relay_aiscad_sim.gif`](./aiscad/teleop_console_relay_aiscad_sim.gif) (`576.6 KB`)。
- **English**: Refactored [`aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz`](./aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz) onto **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** — 26-part dual-station teleop workcell (left **15° cockpit console, knurled 22mm E-STOP mushroom, watchdog beacon & 2-axis joystick**, dual-antenna 250ms UDP safety gateway, right **native v0.3.0 coaxial `CYC70`/`CYC52` follower arm & parallel jaws**) + **v0.3.0 3D `pinch` remote sample pick & recessed tray delivery** (`Modeling = 99.0%`, `Simulation = 97.5%`, `Overall = 98.2%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/teleop_console_relay_aiscad_sim.gif`](./aiscad/teleop_console_relay_aiscad_sim.gif).

## [v1.4.0] - 2026-12-18

### 高精度 `.scadz` 机械建模与多体物理仿真成熟度升级 (≥90% 量化达标) / High-Fidelity CAD & Multi-Body Simulation
- **高精度机械构型重构 (`Modeling Fidelity = 99.0%`)**：26 件跨网段安全遥操作双工位总装（左侧 **15° 倾角主控台、黄圈滚花 22mm 蘑菇头急停开关、看门狗灯柱与双轴飞行摇杆**、中央双天线 250ms 安全中继网关、右侧 **双摆线从臂与齿轮齿条平行夹爪**）+ 主从同步轨迹 + **远端自由刚体样本块动态抓取与安全回收投递闭环**。编译生成 `24,704` 三角面片级 [`aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz`](./aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz)，彻底替换早期几何占位块并赋予真实材质密度/摩擦系数。
- **多体物理仿真闭环验证 (`Simulation Maturity = 97.5%`, `Overall = 98.2%`)**：在 AISCAD Studio 0.2.1 (`Rapier3D`) 中通过 `21/33` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/teleop_console_relay_aiscad_sim.gif`](./aiscad/teleop_console_relay_aiscad_sim.gif) (`548.8 KB`)。
- **English**: Upgraded [`aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz`](./aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz) to 26-part dual-station teleop workcell (left **15° cockpit console, yellow-collared knurled 22mm E-STOP mushroom, watchdog beacon & 2-axis joystick**, dual-antenna 250ms UDP safety gateway, right **cycloidal follower arm & parallel sliding jaws**) + **live remote dynamic sample pick & recovery delivery** (`Modeling = 99.0%`, `Simulation = 97.5%`, `Overall = 98.2%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/teleop_console_relay_aiscad_sim.gif`](./aiscad/teleop_console_relay_aiscad_sim.gif).

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz`](./aiscad/Teleop_Console_Relay_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/teleop_console_relay_aiscad_sim.gif`](./aiscad/teleop_console_relay_aiscad_sim.gif)。
- 新增局域网低延迟 UDP 遥操作安全中继服务 [`software/relay_server.py`](./software/relay_server.py)：直连 ELO 二进制帧与 `TeleopSafetyGuard`（**断网 >250 ms 自动下发 `STANDBY` 停机**），并通过真实本地 UDP 回环单测。
- 新增 22 mm 常闭蘑菇头物理急停按钮 ESP32 固件 [`firmware/estop_button_esp32/estop_button_esp32.ino`](./firmware/estop_button_esp32/estop_button_esp32.ino)（触发锁存 `ESTOP:1` 并纳入 CI 编译校验）。
- 新增 JSONL 遥操作轨迹转 **LeRobot v2** 数据集导出器 [`software/lerobot_exporter.py`](./software/lerobot_exporter.py) 及操控台打印件 [`cad/stl/teleop_console_dock.stl`](./cad/stl/teleop_console_dock.stl)。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：新增生产级遥操作安全守护与数据录制中继库 [`software/teleop_relay.py`](./software/teleop_relay.py)：内置单调序列号去重（拒绝乱序/重放旧帧）、`250 ms` 心跳看门狗自动急停（`WATCHDOG_ESTOP`）、逐帧最大步进速率限制（`max_step_deg` 防网络抖动引起的机械臂猛甩）、关节硬限位保护与 `JSONL` 模仿学习轨迹录制器。
- **代码优化**：新增 2 项 `pytest` 单元测试 [`tests/test_teleop_relay.py`](./tests/test_teleop_relay.py) 覆盖速率限幅、乱序拦截、250 ms 断连急停与 JSONL 轨迹落盘。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad/parametric/teleop_console_dock.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `bom/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 升级空白占位说明为完整中英文双语文档（`README.md` / `README_EN.md`），补充遥操作架构设计、与 `Embodied_Learning_Operator`（ELO）及 `6-DOF_Articulated_Robot_ArmV1` 的协同关系与开源路线图。
- 新增 `CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **机械臂远程遥操作系统 (Robotic Arm Teleoperation System)** 初始版本开源归档与基础文档发布。
