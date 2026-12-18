# 机械臂远程遥操作系统 — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**机械臂远程遥操作系统 (`Robotic-Arm-Teleoperation-System`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`MIT`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>software/teleop_relay.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：主手端由 [`Embodied_Learning_Operator`](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) 安装于参数化 [`teleop_console_dock.scad`](../cad/parametric/teleop_console_dock.scad)（右侧集成标准 Ø22 mm 急停按钮）；执行端为 [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) + 末端执行器。
- **参数化设计优化件**：[`cad/parametric/teleop_console_dock.scad`](../cad/parametric/teleop_console_dock.scad)（主手操控台与工业 22 mm 急停蘑菇头按钮一体化桌面基座（含 USB-C 线缆防拉槽））
- **制造与切片工艺**：PLA+ / PETG | 底座 4 层壁、35% 填充 + 底部防滑硅胶脚垫

## 3. 电气与供电系统规范

- **核心电控与配电**：操作端：ELO（ESP32-S3 USB/UDP）+ Ø22 mm 常闭急停按钮接入操作端 PC/MCU；网络层：局域网 UDP（`< 10 ms`）或跨网段 VPN/WebRTC 中继；执行端：5 轴 FOC 机械臂 + BLE/串口网关 + 低延迟图传摄像头。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：逻辑控制帧 `TeleopFrame(seq, timestamp_ms, joints_deg[5], gripper_pct)`，要求单调递增 `seq` 且帧间隔 ≤ `250 ms`；单帧最大角跃变钳位在 `±12°` 以内；同步落盘为标准 `JSONL` 示范轨迹文件。
- **核心 Python SDK**：[`software/teleop_relay.py`](../software/teleop_relay.py)
- **自动化验证套件**：[`tests/test_teleop_relay.py`](../tests/test_teleop_relay.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
