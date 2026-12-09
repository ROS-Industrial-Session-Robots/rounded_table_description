#!/usr/bin/env bash
# Check the installed ROS 2 package: the launch file loads, the table expands
# and check_urdf accepts it.
# Run in a sourced workspace after `colcon build`.
set -euo pipefail
PACKAGE=rounded_table_description
SHARE=$(ros2 pkg prefix --share "$PACKAGE")
URDF=$(mktemp --suffix=.urdf)

ros2 launch "$PACKAGE" view_rounded_table.launch.py --show-args

xacro "$SHARE/urdf/rounded_table.urdf.xacro" > "$URDF"
check_urdf "$URDF"
