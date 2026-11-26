cmake_minimum_required(VERSION 3.8)
project(rounded_table_description)

find_package(ament_cmake REQUIRED)

# Add new resource folders (meshes, launch, rviz, ...) to this list.
install(
  DIRECTORY urdf
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
