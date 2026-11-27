# GBPlanner 2 的 ROS 2 迁移与自主探索

项目报告与演示视频对应 ROS 2 Humble、Ubuntu 22.04 ARM64 和 Gazebo Fortress／DART。主工程与独立估计实验使用同一套规划、地图和执行模块，分别从自己的入口运行。

## 建立环境

安装并启动 Docker Desktop 后，进入仓库的 `ros2` 目录：

```bash
bash tools/course/build_image.sh
bash tools/course/container.sh bash tools/course/build_workspace.sh 2
```

第一条命令建立 ROS、Gazebo 和课程依赖镜像；第二条编译 ROS 2 工作空间、雷达渲染器及独立实验使用的地形校验器。首次构建需要联网下载依赖。构建产物写入 `install_course`、`install_renderer` 等目录。

## 空地任务与视频

在 Mac 的同一目录运行，输出目录应使用尚不存在的名字：

```bash
bash tools/course/container.sh bash tools/course/run_demo.sh rmf /work/gbplanner_ros2/ros2/course_runs/rmf_01
bash tools/course/container.sh bash tools/course/run_demo.sh smb /work/gbplanner_ros2/ros2/course_runs/smb_01
```

无人机入口启动起飞、探索、续接、返航和降落任务。地面入口先进行监督建图，再运行探索与返航；监督初始化不计入自主探索。两个入口均保存本次记录和 RViz 视频，任务是否完成以该次记录为准。报告和随附视频列出的数值来自已完成的历史运行。

## 独立轮速／IMU 估计与激光旁路

进入课程容器：

```bash
bash tools/course/container.sh
```

以下命令在容器内运行。先准备官方 `robot_localization` 及其依赖；依赖解压到临时目录，每次重新建立容器需重新准备：

```bash
apt-get update -qq
bash experiments/state_estimation_shadow/prepare_runtime.sh
```

报告中的官方 EKF 版本为 3.5.4。准备脚本会记录实际下载的软件版本与哈希。课程容器已包含 NumPy、Matplotlib、PyYAML 和中文绘图字体。

运行连续两目标实验：

```bash
bash experiments/state_estimation_shadow/run_followup.sh \
  --run-dir /work/gbplanner_ros2/ros2/course_runs/estimate_01 \
  --profile tracking --controller-source ekf_slip --control-point center \
  --wheel-window 1 --calibration-duration 10 --accuracy-profile baseline \
  --path-profile kinematic --route-profile gentle --imu-seed 31 \
  --offset-m 0.2159 --mapping-trial --execute-planned-path \
  --planned-target 2.4 0.4 --additional-planned-target -0.8 2.3 \
  --search-policy tree_first_target_refined --additional-path-geometry center_dubins \
  --alignment-yaw-accel 0.25 --wall-budget 300
```

这些选项指定了报告中连续两目标实验的场景与算法配置；`wall-budget` 是本次运行的外层墙钟上限。运行 ICP 旁路时，换一个新输出目录，并在同一命令末尾添加 `--icp-shadow`。旁路候选不反馈规划与控制，真值只用于评分。

完成后可对实际记录绘图和计算指标：

```bash
python3 experiments/estimated_mapping/analyze_execution.py --run-dir course_runs/estimate_01
python3 experiments/estimated_mapping/analyze_execution.py --run-dir course_runs/estimate_01 \
  --execution-relative-path round2/planned_execution.json
```

对开启 ICP 的记录另外运行：

```bash
python3 experiments/estimated_mapping/analyze_icp_shadow.py --run-dir course_runs/icp_01
```

`--run-dir` 应替换为对应的实际输出目录。绘图不需要课程报告的字体文件。研究用的离线重放脚本需要另行提供相应地图与日志，在线实验会自行生成输入。

## 工程结构

- `ros2/src`：ROS 2 消息、地图、局部／全局规划、任务调度及空地执行包。
- `ros2/experiments`：独立状态估计、估计建图、曲率连接及 ICP 旁路实验。
- `ros2/upstream`、`ros2/patches`：固定上游源码、雷达渲染器及适配补丁。
- `ros2/tools`：构建、任务记录与结果分析程序。
- 工程根目录的原 ROS 1 包：上游实现和迁移参照，课程构建只选择 `ros2/src`。

Pittsburgh 场景、复杂路线执行及进一步的定位闭环研究代码也保留在工程中，未完成的整任务能力见报告展望。它们不改变独立估计分支与主工程的关系。
