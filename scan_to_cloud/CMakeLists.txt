cmake_minimum_required(VERSION 3.5)
project(scan_to_cloud)

# This tells colcon it's a Python package, not C++.
find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)

ament_python_install_package(${PROJECT_NAME})

ament_package()
