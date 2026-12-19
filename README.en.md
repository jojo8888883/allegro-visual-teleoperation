# Visual teleoperation of an Allegro Hand

[中文](README.md) · [Experiment notes](docs/experiments.md) · [Source map and licenses](docs/source-map.md)

At AIRS, we tracked a human hand with a single camera, retargeted its pose to a four-finger Allegro Hand and inspected the resulting motion in SAPIEN. On the physical hand we used a Python interface to ROS Noetic and a PCAN adapter. The two photographs show the same type of gesture in separate views.

| In simulation | On hardware |
| --- | --- |
| <img src="media/hand-sim.jpg" width="455" alt="Detected human hand landmarks and retargeted fingers"> | <img src="media/hand-real.jpg" width="230" alt="Physical Allegro Hand"> |

A separate [RealSense D435i change](https://github.com/jojo8888883/dex-hand-teleop/commit/bfc673aca90fd85451d2dd854259cd2e888d6b58) connected a camera to the MANO demonstration collector in dex-hand-teleop. We observed better tracking of finger flexion and wrist orientation than of absolute wrist position. The repository includes licensed source excerpts, the Windows right-hand configuration diff and an [annotated upstream ROS/PCAN path](docs/ros.md). The original robot-side ROS workspace is not distributed.

Run `python3 -m unittest discover -s tests -v` with Python 3.9+ and a C++17 compiler. The tests exercise a new offline decoder for V4 position frames, directed keypoint vectors and joint reordering. Inputs are synthetic and the tools have no device access.
