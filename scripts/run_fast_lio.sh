#!/usr/bin/env bash
set -e

# ========= 可改参数 =========
WS=~/ws_livox
USE_SIM_TIME=true

# 你的 mapping.launch.py 在哪个包就写哪个（你现在是 fast_lio 包）
PKG="fast_lio"
LAUNCH_FILE="mapping.launch.py"

# config_file:=mid360.yaml 这里的 mid360.yaml 是 launch 里预期的参数名
CONFIG_FILE="mid360.yaml"
# ===========================

source /opt/ros/humble/setup.bash
source "$WS/install/setup.bash"

echo "[INFO] Starting FAST-LIO"
echo "       package     = $PKG"
echo "       launch      = $LAUNCH_FILE"
echo "       config_file = $CONFIG_FILE"
echo "       use_sim_time = $USE_SIM_TIME"

# 注意：ros2 launch 本身不接受 --ros-args 透传给节点，所以我们启动后再 set 参数（最稳）
ros2 launch "$PKG" "$LAUNCH_FILE" config_file:="$CONFIG_FILE" &
LAUNCH_PID=$!

sleep 1

# 你的节点名现在是 /laser_mapping（之前你查到过）
# 如果你机器上节点名不同，用：ros2 node list | grep -E "laser|lio|mapping"
NODE="/laser_mapping"

echo "[INFO] Setting use_sim_time for $NODE => $USE_SIM_TIME"
ros2 param set "$NODE" use_sim_time "$USE_SIM_TIME" || true

wait $LAUNCH_PID

