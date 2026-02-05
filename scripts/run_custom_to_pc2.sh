#!/usr/bin/env bash
set -e

# ========= 可改参数 =========
WS=~/ws_livox
USE_SIM_TIME=true

IN_TOPIC="/livox/lidar"          # CustomMsg 输入
OUT_TOPIC="/cloud_pcd_pc2"       # PointCloud2 输出（强烈建议用新名字，别用 /cloud_pcd）
FRAME_ID="livox_frame"
# ===========================

source /opt/ros/humble/setup.bash
source "$WS/install/setup.bash"

echo "[INFO] Starting Livox CustomMsg -> PointCloud2 converter"
echo "       in_topic  = $IN_TOPIC"
echo "       out_topic = $OUT_TOPIC"
echo "       frame_id  = $FRAME_ID"
echo "       use_sim_time = $USE_SIM_TIME"

ros2 run livox_custom_to_pc2 livox_custom_to_pc2 --ros-args \
  -p use_sim_time:="$USE_SIM_TIME" \
  -p in_topic:="$IN_TOPIC" \
  -p out_topic:="$OUT_TOPIC" \
  -p frame_id:="$FRAME_ID"

