# 从 Python 关节目标到 CAN 反馈

[实验记录](experiments.md#hardware)　·　[代码与许可](source-map.md)　·　[解码示例](protocol.md)

## 先在 Windows 确认手的型号

手背朝向相同的情况下，左右手的拇指位于不同侧。我们的实物是右手。将 Windows 里的 `myAllegroHand.cpp` 和 Wonik Robotics 的 [V4 示例](https://github.com/Wonikrobotics-git/allegro_hand_windows_v4/blob/9c0d9cfc296372ce09eb9bbc26aba5d1dff7bd7a/myAllegroHand.cpp#L17-L19)逐字节对照，主程序的改动集中在一行。`RIGHT_HAND` 由 `false` 改为 `true`，`HAND_VERSION` 仍为 4。[单行差异](../references/windows/right-hand.patch)省略了行尾空格。

[Windows PEAK 接口](https://github.com/Wonikrobotics-git/allegro_hand_windows_v4/blob/9c0d9cfc296372ce09eb9bbc26aba5d1dff7bd7a/src/Peak/canAPI.cpp#L124-L149)和工作副本内容一致。原工程从 CAN 帧中取出手指编号，每个手指有四个关节。[这一段](https://github.com/Wonikrobotics-git/allegro_hand_windows_v4/blob/9c0d9cfc296372ce09eb9bbc26aba5d1dff7bd7a/myAllegroHand.cpp#L108-L135)展示了从字节到弧度的转换。

## Ubuntu 上，命令与反馈分开走

下表依据 [DIME 的公开实现](https://github.com/NYU-robot-learning/Allegro-Hand-Controller-DIME/tree/7a03c3a85e1927796b26c0077e64ec601658be7d)整理，帮助理解实机调试时用到的接口。仓库节选保留了原作者与许可。

| 查看位置 | 需要核对的量 |
| --- | --- |
| [controller.py](../references/dime/src/allegro_hand/src/allegro_hand/controller.py#L59-L76) | `hand_pose` 等待当前状态，根据绝对目标或相对增量填写 `JointState.position`，通过 `/allegroHand/joint_cmd` 发布 |
| [allegro_node.h](../references/dime/src/allegro_hand_controllers/src/allegro_node.h#L31-L34) 和 [allegro_node.cpp](../references/dime/src/allegro_hand_controllers/src/allegro_node.cpp#L68-L96) | C++ 节点订阅关节命令。实际关节位置从 `joint_states` 返回。话题名还会受 ROS 命名空间影响 |
| [pcan.cpp](../references/dime/src/allegro_hand_driver/src/candrv/pcan.cpp#L141-L166) | PEAK 设备读回原始帧，屏蔽标识符最低两位并右移 |
| [AllegroHandDrv.cpp](../references/dime/src/allegro_hand_driver/src/AllegroHandDrv.cpp#L319-L345) | 根据手指编号填写四个关节的角度，记录哪些手指的反馈已到齐 |
| [allegro_node.cpp](../references/dime/src/allegro_hand_controllers/src/allegro_node.cpp#L116-L145) | 汇总反馈并滤波。上层读到的是控制节点整理后的状态 |

一次调试时，Windows 示例和 Linux 控制示例都能驱动手指，Python 入口却没有反应。继续往上查时发现脚本在导入 `allegro_hand.controller` 时就已失败，关节目标根本没有发到 ROS 节点。先确认卡在哪个接口，就不需要从头重复排查整条设备链。

[离线解码程序](../tools/decode_pose.cpp)只解析四指的位置反馈，不会向机械手发送命令。
