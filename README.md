# rounded_table_description

<p align="center">
  <img src="doc/rounded_table_rviz.png" alt="Rounded Table" width="60%">
</p>


<p align="center">
  <a href="https://github.com/ROS-Industrial-Session-Robots/rounded_table_description/actions/workflows/test.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/rounded_table_description/actions/workflows/test.yml/badge.svg" alt="URDF integrity">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/rounded_table_description/actions/workflows/ros-humble.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/rounded_table_description/actions/workflows/ros-humble.yml/badge.svg" alt="ROS 2 Humble">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/rounded_table_description/actions/workflows/ros-jazzy.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/rounded_table_description/actions/workflows/ros-jazzy.yml/badge.svg" alt="ROS 2 Jazzy">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/rounded_table_description/actions/workflows/ros-lyrical.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/rounded_table_description/actions/workflows/ros-lyrical.yml/badge.svg" alt="ROS 2 Lyrical">
  </a>
</p>


Rounded table description assets.

## Build

```sh
colcon build --packages-select rounded_table_description
```

# View the table in RViz

```bash
ros2 launch rounded_table_description view_rounded_table.launch.py
```

## Tests

```bash
sudo apt install liburdfdom-tools   # provides check_urdf
pip install -r tests/requirements.txt
pytest tests
```

Installed-package smoke check (sourced workspace after `colcon build`):

```bash
./scripts/check_ros_package.sh
```
