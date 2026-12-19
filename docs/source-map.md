# 实验代码与来源

[返回项目](../README.md)

| 目录 | 版本与作者 | 可以核对的内容 |
| --- | --- | --- |
| [references/d435i](../references/d435i) | Yuzhe Qin 等的 [dex-hand-teleop](https://github.com/yzqin/dex-hand-teleop)，[适配提交 bfc673a](https://github.com/jojo8888883/dex-hand-teleop/commit/bfc673aca90fd85451d2dd854259cd2e888d6b58)，[MIT 许可](../references/d435i/LICENSE) | 采集入口改用 RealSense，手部监视器与相机连接逻辑随之调整 |
| [references/retargeting](../references/retargeting) | Windows 工作副本中的 [dex-retargeting 0.4.6](https://github.com/dexsuite/dex-retargeting/tree/8632b2cab32e1b51ce379940c414a0f78332ff6b)，[MIT 许可](../references/retargeting/LICENSE) | 原始实时样例、左右手配置及序列求解接口。该副本保留上游版本 |
| [references/windows](../references/windows) | 对照 Windows 工作副本与 [V4 厂商示例](https://github.com/Wonikrobotics-git/allegro_hand_windows_v4/tree/9c0d9cfc296372ce09eb9bbc26aba5d1dff7bd7a) | 右手选项的单行差异 |
| [references/dime](../references/dime) | [NYU DIME 控制器](https://github.com/NYU-robot-learning/Allegro-Hand-Controller-DIME/tree/7a03c3a85e1927796b26c0077e64ec601658be7d)，[BSD 许可](../references/dime/LICENSE) | 上游 Python 接口、ROS 节点、PCAN 读写与角度解码 |
| [tools](../tools) | 本次整理编写 | 从关键点构造向量、关节名重排、离线解码 CAN 位置反馈 |

相机、重定向与 DIME 目录是便于对照的代码节选，保留了相对路径、原作者署名与许可。整理时去除了行末空格与注释中的联系邮箱。DIME 代码取自公开上游，不能替代当时实验机器上的本地修改。运行原项目时需使用各自完整仓库及相应版本的依赖。两套 SAPIEN 环境独立配置。采集代码的入口可在 [相机类](../references/d435i/hand_detector/record3d_app_realsense.py) 和 [控制器](../references/d435i/hand_detector/hand_monitor.py) 中对照。

## 实机端

[对照 Python、ROS 节点与 CAN 反馈](ros.md)

- Windows 端用 [Wonik Robotics 的 V4 工程](https://github.com/Wonikrobotics-git/allegro_hand_windows_v4) 和 PEAK 接口核对通信与手势。厂商工程和二进制驱动从原项目获取。
- Linux 端参考 [Allegro Hand Linux V4](https://github.com/Wonikrobotics-git/allegro_hand_linux_v4) 和 [NYU 团队的 DIME 控制器](https://github.com/NYU-robot-learning/Allegro-Hand-Controller-DIME)。在 [Python 接口](https://github.com/NYU-robot-learning/Allegro-Hand-Controller-DIME/blob/7a03c3a85e1927796b26c0077e64ec601658be7d/src/allegro_hand/src/allegro_hand/controller.py) 中可看到关节目标与反馈分属不同的 ROS 话题。
- 实机记录来自 AIRS 团队当时的遥操作实验。该版本没有附上实验机器上的 ROS 定制部分，离线测试只覆盖可独立核对的接口逻辑。

[AnyTeleop 研究介绍](https://research.nvidia.com/publication/2023-06_anyteleop-general-vision-based-dexterous-robot-arm-hand-teleoperation-system)
