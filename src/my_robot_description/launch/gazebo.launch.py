from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
from launch.substitutions import Command
import os

def generate_launch_description():
    urdf_file = os.path.join(
        os.getenv('HOME'),
        'Desktop/ros2_ws/src/my_robot_description/urdf/my_robot.urdf.xacro'
    )

    return LaunchDescription([
        ExecuteProcess(
            cmd=['gazebo', '--verbose', '-s', 'libgazebo_ros_factory.so'],
            output='screen'
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': Command(['xacro ', urdf_file])}]
        )
    ])
