# Allegro Hand · 单目视觉遥操作

[English](README.en.md)　·　[实机与仿真](docs/experiments.md)　·　[代码索引](docs/source-map.md)　·　[ROS 接口](docs/ros.md)　·　[CAN 帧解析](docs/protocol.md)

我们在深圳市人工智能与机器人研究院（AIRS）用一台相机捕捉人手姿态，将手指间的相对位置映射到四指 Allegro Hand。在 SAPIEN 中可以直接观察手形，实机端通过 Python 和 ROS 发送关节目标，经 PCAN 接口驱动灵巧手。

| 相机画面与 SAPIEN 仿真 | Allegro Hand 实机 |
|:---:|:---:|
| <img src="media/hand-sim.jpg" alt="左侧是相机检测到的人手关键点，右侧是仿真中的四指手" width="490"> | <img src="media/hand-real.jpg" alt="安装在机械臂末端的 Allegro 右手，两根手指伸直" width="254"> |

人手有五指，Allegro 只有四指。以图里的手势为例，直接复制人的关节角很难保持指尖的相对位置。我们采用 [dex-retargeting](https://github.com/dexsuite/dex-retargeting) 的手势重定向方法，从检测到的关键点构造相对向量，求取适合机器人手结构的关节角。

## 从相机到指尖

| 环节 | 传递的量 | 可核对的实现 |
| --- | --- | --- |
| 视觉 | 一帧图像 → 三维手部关键点 | [实时示例](references/retargeting/example/vector_retargeting/show_realtime_retargeting.py) |
| 手势映射 | 关键点间向量 → 机器人关节角 | [右手 DexPilot 配置](references/retargeting/dex_retargeting/configs/teleop/allegro_hand_right_dexpilot.yml) |
| 仿真 | 关节名对齐 → SAPIEN 模型的活动关节 | [顺序检查](tools/reorder.py) |
| 实机 | Python → ROS 控制器 → PCAN → 四指关节反馈 | [Python、ROS 与 CAN 源码对照](docs/ros.md) |

后来我们还将 RealSense D435i 接入了 [dex-hand-teleop 的数据采集示例](https://github.com/jojo8888883/dex-hand-teleop/commit/bfc673aca90fd85451d2dd854259cd2e888d6b58)。这次改动解决了相机输入问题。该示例在仿真里控制 MANO 手模型，和上图的 Allegro 真机实验是两次不同的工作。

## 离线检查

下面两个小工具用合成输入演示接口的约定。只需 Python 3.9+ 和 C++17 编译器，无需接入相机、ROS 或机械手。

```sh
python3 tools/reorder.py examples/order.json
c++ -std=c++17 tools/decode_pose.cpp -o /tmp/allegro-pose
/tmp/allegro-pose < examples/pose.hex
python3 -m unittest discover -s tests -v
```

第一条命令把同一组角度改排成目标模型的关节顺序。第二个程序把四帧位置反馈解成 16 个以弧度表示的数。缺少任一手指、重复读到同一手指或混用设备编号时，程序拒绝输出整手姿态。

[代码索引](docs/source-map.md) 区分了团队适配、上游代码片段和为整理项目补写的工具。实机端的整套 Ubuntu 工作空间未随仓库发布。
