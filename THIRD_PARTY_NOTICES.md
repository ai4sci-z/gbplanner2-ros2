# Third-party notices

This repository contains a ROS 2 adaptation of GBPlanner 2 and the dependencies needed by its simulation and validation tools. Original copyright notices, licenses and source manifests are retained with the corresponding files.

| Component | Source and notices |
| --- | --- |
| GBPlanner 2 | [ntnu-arl/gbplanner_ros](https://github.com/ntnu-arl/gbplanner_ros/tree/gbplanner2), BSD-3-Clause; root `LICENSE` |
| Voxblox and kindr | `ros2/src/voxblox_core/LICENSE`, vendor notices and `provenance.json` |
| Ignition Rendering | `ros2/upstream/ignition-rendering6_6.6.4/LICENSE` and `SOURCE.json`; local changes in `ros2/patches` |
| RotorS, SMB, lidar models and execution adapters | Package `LICENSE`, `SOURCE.json`, `SOURCE.md` and `*_SOURCE.json` files under `ros2/src` |
| PCI and other migration references | Notices and pinned source manifests under `ros2/upstream` |

Some upstream assets do not provide a package-wide license declaration. `planner_gazebo_sim` retains its `NOASSERTION` declaration, and `adaptive_obb_ros` retains the upstream `TODO` declaration and source record. These files are not relicensed under the root BSD license. Refer to their upstream sources and provenance when reusing them.

Figures under `media/03 官方参考图片` are upstream reference material. Experimental figures and simulation recordings are organized separately in the gallery.
