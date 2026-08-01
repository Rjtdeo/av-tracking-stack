import os
import xacro
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    world_path = os.path.join(
        get_package_share_directory('av_navigator'),
        'worlds',
        'town.world'
    )

    sdf_model_path = os.path.join(
        get_package_share_directory('turtlebot3_gazebo'),
        'models',
        'turtlebot3_burger',
        'model.sdf'
    )

    urdf_path = '/opt/ros/humble/share/turtlebot3_description/urdf/turtlebot3_burger.urdf'
    robot_description = xacro.process_file(urdf_path).toxml()

    gazebo_env = os.environ.copy()
    gazebo_env['__NV_PRIME_RENDER_OFFLOAD'] = '1'
    gazebo_env['__GLX_VENDOR_LIBRARY_NAME'] = 'nvidia'

    gazebo = ExecuteProcess(
        cmd=['gazebo', '--verbose', world_path,
             '-s', 'libgazebo_ros_init.so',
             '-s', 'libgazebo_ros_factory.so'],
        output='screen',
        additional_env=gazebo_env
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description, 'use_sim_time': True}]
    )

    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'turtlebot3_burger',
            '-file', sdf_model_path,
            '-x', '-4.0',
            '-y', '-5.5',
            '-z', '0.05'
        ],
        output='screen'
    )

    return LaunchDescription([gazebo, robot_state_publisher, spawn_robot])
