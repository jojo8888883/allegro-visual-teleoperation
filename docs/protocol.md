# 四帧还原一只手

[返回项目](../README.md)　·　[解码程序](../tools/decode_pose.cpp)　·　[合成帧](../examples/pose.hex)

参考 [Allegro Hand V4 的 Windows 控制示例](https://github.com/Wonikrobotics-git/allegro_hand_windows_v4/tree/9c0d9cfc296372ce09eb9bbc26aba5d1dff7bd7a)。程序只读已经分好组的位置反馈。每次给它一组四帧，格式为一个十六进制标准帧 ID 加八个数据字节，空格分隔。这里不能直接输入包含时间、远程请求帧或其他报文的总线日志。

| 字段 | 解码规则 |
| --- | --- |
| 原始 CAN ID 的低两位 | 设备编号，同组四帧须一致 |
| ID 右移两位 | 位置反馈消息号 0x20 至 0x23，分别对应四根手指 |
| 8 字节数据 | 每相邻两个字节按低字节在前组合成一个有符号 16 位计数 |
| 关节角 | 计数 × 333.3 / 65536 得到度，再乘 π / 180 得到弧度 |

举例看 `080 00 00 00 01 00 ff ff ff`。消息号为 0x20，手编号为 0，对应的四个计数是 0、256、−256 和 −1。若把后两个数当无符号数处理，会把接近零的负角读成很大的正角。

工具按手指编号写入 16 个槽位，允许四帧到达顺序不同。它无法判断各帧时间是否足够接近，调用者要先完成分组。硬件槽位与仿真器的关节顺序需要单独核对。

**实现出处**　[PEAK 接口](https://github.com/Wonikrobotics-git/allegro_hand_windows_v4/blob/9c0d9cfc296372ce09eb9bbc26aba5d1dff7bd7a/src/Peak/canAPI.cpp) 负责帧 ID 的拆分。[Windows 主程序](https://github.com/Wonikrobotics-git/allegro_hand_windows_v4/blob/9c0d9cfc296372ce09eb9bbc26aba5d1dff7bd7a/myAllegroHand.cpp) 给出反馈字节和角度换算。此处另写了可在普通电脑上运行的只读实现。
