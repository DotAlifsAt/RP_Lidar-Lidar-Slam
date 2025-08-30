import os

import launch
import launch_ros.actions
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    main_param_dir = launch.substitutions.LaunchConfiguration(
        'main_param_dir',
        default=os.path.join(
            get_package_share_directory('lidarslam'),
            'param',
            'lidarslam.yaml'))
    
    rviz_param_dir = launch.substitutions.LaunchConfiguration(
        'rviz_param_dir',
        default=os.path.join(
            get_package_share_directory('lidarslam'),
            'rviz',
            'mapping.rviz'))
    
    # 1. RPLIDAR A1M8 node
    rplidar_node = launch_ros.actions.Node(
        package='rplidar_ros',
        executable='rplidar_composition',
        name='rplidar',
        parameters=[{
            'serial_port': '/dev/ttyUSB0',
            'serial_baudrate': 115200,  # A1 = 115200 baud
            'frame_id': 'laser',
            'angle_compensate': True
        }],
        output='screen'
    )

    # 2. LaserScan → PointCloud2 converter
    scan_to_cloud = launch_ros.actions.Node(
        package='scan_to_cloud',   # put the node inside this package
        executable='scan_to_cloud',  # we’ll add this small script
        name='scan_to_cloud',
        output='screen'
    )

    # 3. SLAM mapping (consumes /input_cloud)
    mapping = launch_ros.actions.Node(
        package='scanmatcher',
        executable='scanmatcher_node',
        parameters=[main_param_dir],
        remappings=[('/input_cloud', '/input_cloud')],  # from converter
        output='screen'
    )

    # map → odom
    map_to_odom = launch_ros.actions.Node(
    package='tf2_ros',
    executable='static_transform_publisher',
    arguments=['0', '0', '0', '0', '0', '0', '1', 'map', 'odom']
    )

    # odom → base_link
    odom_to_base = launch_ros.actions.Node(
    package='tf2_ros',
    executable='static_transform_publisher',
    arguments=['0', '0', '0', '0', '0', '0', '1', 'odom', 'base_link']
    )

    # 4. Static transform between base_link and laser
    tf = launch_ros.actions.Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        arguments=['0', '0', '0', '0', '0', '0', '1', 'base_link', 'laser']
    )

    # 5. Graph-based SLAM optimization
    graphbasedslam = launch_ros.actions.Node(
        package='graph_based_slam',
        executable='graph_based_slam_node',
        parameters=[main_param_dir],
        output='screen'
    )

    # 6. RViz for visualization
    rviz = launch_ros.actions.Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_param_dir]
    )

    return launch.LaunchDescription([
    launch.actions.DeclareLaunchArgument(
        'main_param_dir',
        default_value=main_param_dir,
        description='Full path to main parameter file to load'),
    rplidar_node,
    scan_to_cloud,
    mapping,
    map_to_odom,      
    odom_to_base,     
    tf,
    graphbasedslam,
    rviz,
])

