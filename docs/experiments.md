# 从两指手势到真机关节反馈

[返回项目](../README.md)　·　[源码与版本](source-map.md)

## 从画面看手形

![人手与 SAPIEN 中的 Allegro 手](../media/hand-sim.jpg)

相机画面上的连线表示检测到的手部关键点。伸出两根手指时，先看虚拟手的伸屈方向，再看拇指和其余指尖能否接近。真实人手与四指机构的骨长、关节数和指尖位置不同，控制端需要把人的动作换成机器人可以执行的姿态。

在实时示例里，检测器给出各关键点的三维位置。程序按配置挑出起点和终点，以两者之差描述手指之间的关系。重定向求解器输出关节角后，程序按关节名称重排，再调用 SAPIEN 的 `set_qpos`。如果直接按数组下标复制，即便角度完全相同，弯曲的也可能是另一根手指。

<a id="hardware"></a>
## 让真实手指动起来

<img src="../media/hand-real.jpg" width="390" alt="AIRS 实机上的 Allegro 手">

我们先用 Windows 下的 C++ 示例检查 USB–CAN 通信、四指反馈与基本手势，再在 Ubuntu 20.04 上调试 ROS Noetic、PCAN 与 libBHand，结合 [DIME 的 Allegro 控制器](https://github.com/NYU-robot-learning/Allegro-Hand-Controller-DIME) 接入 Python。视觉端根据相机输入更新目标手形，控制端负责把关节目标交给真实的手。

一次联调中，Python 脚本无法驱动手指。切回 Windows 的控制程序后手能正常运动，Linux 下 ROS 的控制示例也能响应。随后定位到 Python 进程导入 `allegro_hand.controller` 失败。分开检查这三条路径，能把驱动、控制器和上层脚本的问题区分开来。

照片里灵巧手安装在机械臂上。这次记录的控制对象是手指，材料没有展示手臂与灵巧手同步完成抓取任务。

## 后续的相机采集实验

另一组实验使用 D435i 和 SAPIEN 2.2.2。我们把采集入口接到 RealSense 的图像读取类，保留原有的手部姿态估计与仿真逻辑。相机端有彩色与深度帧，不能据此推断手腕定位使用了深度。在这次演示里，手指弯曲和手腕朝向跟随较直观，手腕的空间位置仍有漂移。以上是现场观察，没有据此推算精度或延迟。

[相机接入改动](https://github.com/jojo8888883/dex-hand-teleop/commit/bfc673aca90fd85451d2dd854259cd2e888d6b58) · [采集入口](../references/d435i/example/teleop_collect_data.py)
