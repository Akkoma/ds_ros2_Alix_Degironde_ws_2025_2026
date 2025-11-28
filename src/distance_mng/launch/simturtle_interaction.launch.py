from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            name='turtle1',
            executable='turtlesim_node',
            output='screen',
            arguments=['--ros-args', '--log-level', 'info'],
            respawn=False
        ),
        Node(
            package='distance_mng',
            name='collision_mng_service',
            executable='collision_mng_service',
            output='screen',
            arguments=['--ros-args', '--log-level', 'info'],
            respawn=False
        ),
        Node(
            package='distance_mng',
            name='distance_mng_node',
            executable='distance_mng_node',
            output='screen',
            arguments=['--ros-args', '--log-level', 'info'],
            respawn=False
        ),
    ])