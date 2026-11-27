# GBPlanner 2 for ROS 2

ROS 2 Humble port of [GBPlanner 2](https://github.com/ntnu-arl/gbplanner_ros/tree/gbplanner2), with aerial and ground robot simulation in Gazebo Fortress.

The system connects lidar observations, Voxblox mapping, graph-based exploration planning and trajectory execution. The port contains 16 ROS 2 packages, including message interfaces, graph management, local/global planning, task coordination, platform control and an RViz2 panel.

## Demos

| Aerial exploration | Ground exploration |
| --- | --- |
| ![Aerial exploration](assets/aerial-exploration.png) | ![Ground exploration](assets/ground-exploration.png) |

[Videos and experimental figures](https://github.com/ai4sci-z/gbplanner2-ros2/releases) · [Report](docs/report.pdf) · [Slides](docs/presentation.pptx) · [中文运行说明](docs/running.zh-CN.md)

## Implementation

- **ROS 2 interfaces:** ament/colcon builds, rosidl messages and services, asynchronous service clients and Action-based execution with progress and cancellation.
- **Mapping:** timestamped TF transforms, dual-lidar input and Voxblox TSDF integration, map snapshots, persistence and distance queries.
- **Planning:** local exploration graphs, global frontiers, homing, path validation and task coordination, adapted from the upstream planner.
- **Execution:** trajectory retiming, aerial tracking and ground motion control. Gazebo Fortress and DART provide physics and sensor simulation; RViz2 displays the map, candidate graph and executed path.
- **State estimation experiments:** wheel odometry and IMU fusion with `robot_localization` EKF, a turning-center model, mapping and path execution using estimated poses, and a separate ICP correction experiment.

The primary simulations use simulator odometry and build the map online from lidar scans. The state-estimation experiments use sensor-derived poses with separate launch configurations; ground truth is retained for evaluation.

## Build

The recorded environment is Ubuntu 22.04 ARM64, ROS 2 Humble and Gazebo Fortress. Docker Desktop was used on Apple Silicon. Install Docker, then run:

```bash
git clone https://github.com/ai4sci-z/gbplanner2-ros2.git
cd gbplanner2-ros2/ros2
bash tools/course/build_image.sh
bash tools/course/container.sh bash tools/course/build_workspace.sh 2
```

The build compiles `ros2/src`, the pinned Ogre2 lidar renderer and the terrain-query helper used by the independent experiments. The renderer source and precision patch are included under `ros2/upstream` and `ros2/patches`.

## Run

From the `ros2` directory, choose a new output directory for each run:

```bash
# Aerial exploration, continuation, return and landing
bash tools/course/container.sh bash tools/course/run_demo.sh rmf /work/gbplanner_ros2/ros2/course_runs/rmf_01

# Ground exploration and return
bash tools/course/container.sh bash tools/course/run_demo.sh smb /work/gbplanner_ros2/ros2/course_runs/smb_01
```

Both commands save run records and an RViz recording. The ground demo first performs supervised mapping before its autonomous exploration stage. See the [run guide](docs/running.zh-CN.md) for the independent EKF and mapping experiments.

## Packages

| Function | Packages |
| --- | --- |
| Interfaces | `planner_msgs`, `planner_semantic_msgs`, `voxblox_msgs`, `hector_gazebo_plugins` |
| Graph and exploration | `kdtree`, `gbplanner_graph`, `gbplanner_local` |
| Mapping | `voxblox_core`, `gbplanner_voxblox` |
| Execution | `gbplanner_execution`, `gbplanner_tracking` |
| Platforms and simulation | `gbplanner_dynamics`, `gbplanner_smb`, `gbplanner_gazebo`, `planner_gazebo_sim` |
| Visualization | `gbplanner_ui` |

The original ROS 1 packages remain at the repository root as migration references. The ROS 2 build selects only `ros2/src`. Tools under `ros2/tools` include comparisons, replay checks and analysis scripts; replay tools require the corresponding recorded maps and measurements.

## Results

The project includes aerial exploration, continuation, return and landing, along with ground exploration and return in the original mine environment. The report describes the module migration, execution issues, map-query optimization and independent state-estimation experiments. More complex ground routes and full upstream feature parity remain ongoing work.

The release includes all 12 recordings, experimental figures and the HTML gallery. Download `media.zip`, extract it into the repository root, and open `media/图片与视频.html` to browse the videos and figures locally. All links in the downloaded gallery use relative paths.

## Upstream and licenses

The exploration algorithm is based on GBPlanner 2 from the UNR/NTNU Autonomous Robots Lab. This repository adapts the system to ROS 2; the original algorithm and its publications remain credited to their authors.

- [GBPlanner 2 upstream](https://github.com/ntnu-arl/gbplanner_ros/tree/gbplanner2)
- [Original ROS 1 documentation and citations](docs/upstream-ros1.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)

The original BSD-3-Clause license is preserved in [LICENSE](LICENSE). Third-party packages and assets retain their own license and provenance files.
