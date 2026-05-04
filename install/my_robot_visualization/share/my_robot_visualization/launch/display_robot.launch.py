from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_share = get_package_share_directory('my_robot_visualization')
    
    # Путь к URDF
    urdf_file_path = os.path.join(pkg_share, 'urdf', 'my_robot.urdf')
    with open(urdf_file_path, 'r') as file:
        robot_description_content = file.read()

    return LaunchDescription([
        # Параметр с описанием робота
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description_content}]
        ),

        # GUI для управления суставами (опционально, можно заменить на joint_state_publisher)
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen'
        ),

        # RViz2 с готовой конфигурацией
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', os.path.join(pkg_share, 'config', 'display_robot.rviz')],
            output='screen'
        ),
    ])