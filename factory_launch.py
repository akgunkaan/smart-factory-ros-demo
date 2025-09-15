from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='factory_robot_controller',
            executable='mock_sensor_node',
            name='mock_sensor_node'
        ),
        Node(
            package='factory_robot_controller',
            executable='navigation_node',
            name='navigation_node'
        ),
    ])