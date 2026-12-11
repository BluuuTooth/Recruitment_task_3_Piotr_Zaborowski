import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    pkg = get_package_share_directory('turtlebot3_nav2_cfg')
    tb3_nav = get_package_share_directory('turtlebot3_navigation2')

    params_file = LaunchConfiguration('params_file')
    use_sim_time = LaunchConfiguration('use_sim_time')
    map_file = LaunchConfiguration('map')

    return LaunchDescription([
        DeclareLaunchArgument(
            'params_file',
            default_value=os.path.join(pkg, 'config', 'my_nav2_params.yaml'),
            description='Full path to custom Nav2 params file'),
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='True',
            description='Use simulation (Gazebo) clock if true'),
        DeclareLaunchArgument(
            'map',
            default_value=os.path.join(tb3_nav, 'map', 'map.yaml'),
            description='Full path to map file to load'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(tb3_nav, 'launch', 'navigation2.launch.py')),
            launch_arguments={
                'params_file': params_file,
                'use_sim_time': use_sim_time,
                'map': map_file,
            }.items(),
        ),
    ])
