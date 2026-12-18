# 机械臂远程遥操作系统 — 完整项目全套实施方案（从零复刻到联调验收）

[English Full Solution](./FULL_SOLUTION_EN.md) | [中文系统说明](./SYSTEM_SPEC_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [机读 BOM.csv](../bom/BOM.csv)

---

## 阶段一：物料采购与预算清单

- **整套预估预算**：操控台与急停中继增量约 ¥130（完整主从硬件总计约 ¥1,650）
- **可导入采购软件的机读清单**：[`../bom/BOM.csv`](../bom/BOM.csv)

| 类别 | 器件名称 | 规格型号 | 数量 | 参考单价 | 备注 |
|---|---|---|---:|---:|---|
| 主手系统 | Embodied_Learning_Operator (ELO) | 4路 AS5600 主手 | 1套 | ¥120 | 见 ELO 仓库 |
| 受控执行端 | 6-DOF_Articulated_Robot_ArmV1 + 末端 | 受控机械臂 | 1套 | ¥1400 | 见六轴机械臂仓库 |
| 操控台 | 3D 打印桌面底座 + 22mm 急停开关 | 1NC+1NO 自锁蘑菇头 | 1套 | ¥35 | cad/parametric/teleop_console_dock.scad |
| 视觉回传 | 低延迟 USB / ESP32-S3-CAM 摄像头 | 腕部+全局双视角 | 2 | ¥90 | 远程操作深度感知 |

---

## 阶段二：3D 打印、机加工与参数化定制

1. **原始 CAD 加工**：使用仓库现有 SolidWorks / `.STEP` / `.STL` / `.3MF` 文件切片或委托机加工。
2. **参数化增强件**：在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 或 OpenSCAD 中打开 [`../cad/parametric/teleop_console_dock.scad`](../cad/parametric/teleop_console_dock.scad)，按实测打印机公差微调并导出 `.STL` 打印。
3. **推荐打印工艺**：`PLA+ / PETG | 底座 4 层壁、35% 填充 + 底部防滑硅胶脚垫`

---

## 阶段三：机械装配与润滑动调

1. 核对全部轴承、热熔铜螺母、销轴与紧固件数量，先用烙铁（`240°C~260°C`）垂直压入所有热熔螺母并冷却定型。
2. 涉及舵机类关节，**严禁在未上电归中前紧固摇臂**；涉及摆线/齿轮类关节，合盖前务必在齿面和滚子处均匀涂抹低黏度润滑脂（虎头 0#）。
3. 机械总装完成后先手动盘动各自由度，确认全程顺滑无干涉后再接入电机动力。

---

## 阶段四：电气接线与分级上电检查

- **电控方案**：操作端：ELO（ESP32-S3 USB/UDP）+ Ø22 mm 常闭急停按钮接入操作端 PC/MCU；网络层：局域网 UDP（`< 10 ms`）或跨网段 VPN/WebRTC 中继；执行端：5 轴 FOC 机械臂 + BLE/串口网关 + 低延迟图传摄像头。
- **分级上电准则**：
  1. 断电状态下使用万用表蜂鸣档确认主电源正负极无短路。
  2. 先仅给主控板 USB 供电，烧录固件并确认串口/传感器读数正常。
  3. 再接入经限流设置的动力电源，空载低速验证每个执行器旋转方向与软限位。

---

## 阶段五：固件烧录、Python SDK 部署与自动化测试

1. 按仓库主 [README.md](../README.md) 及子目录固件说明烧录对应下位机程序（所有 Wi-Fi 凭据与设备 ID 已脱敏为占位符，请按实际环境填写）。
2. 安装 Python 依赖并执行离线回归单元测试：
   ```bash
   python -m pytest -v tests/test_teleop_relay.py
   ```
3. 核心 SDK 入口：[`../software/teleop_relay.py`](../software/teleop_relay.py)

---

## 阶段六：整机联调验收清单（Acceptance Checklist）

- [ ] 运行 `pytest tests/test_teleop_relay.py` 全部通过（2/2）。
- [ ] 模拟拔掉网线超过 250 ms，验证 `TeleopSafetyGuard` 立即置位 `WATCHDOG_ESTOP` 并向执行端下发 `STANDBY`。
- [ ] 录制一段 10 秒操作轨迹，确认生成的 `.jsonl` 文件时间戳单调递增且所有关节角在安全包络内。

---

## 阶段七：开源平台维护与同步发布

完成二次开发或硬件改版后，可参考工作区根目录的 `OPEN_SOURCE_PUBLISH_GUIDE.md` 或使用标准 Git 工作流同步至 GitHub / Gitee / GitCode（务必确保不提交 `~$*` 锁文件、`__pycache__` 及个人 Wi-Fi 密码）。
