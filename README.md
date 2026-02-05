# ws_livox_allinone (ROS2 Humble)

Integrated ROS2 workspace for running FAST-LIO with Livox LiDAR.

## Included packages
- FAST_LIO_ROS2
- livox_ros_driver2
- livox_custom_to_pc2

## Build
```bash
colcon build --symlink-install
source install/setup.bash
# play bag
ros2 bag play your_data.mcap --clock

# run FAST-LIO
ros2 launch fast_lio mapping.launch.py

---

This repository is intended for educational and research use.
