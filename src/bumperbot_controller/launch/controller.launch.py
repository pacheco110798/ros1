import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    controllers_file = os.path.join(
        get_package_share_directory("bumperbot_controller"),
        "config",
        "bumperbot_controllers.yaml"
    )

    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
            "--controller-manager",
            "/controller_manager"
        ]
    )

    simple_controller = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "simple_velocity_controller",
            "--controller-manager",
            "/controller_manager",
            "--param-file",
            controllers_file
        ]
    )
    return LaunchDescription([
        joint_state_broadcaster_spawner,
        simple_controller
    ])