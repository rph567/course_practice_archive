from launch import LaunchDescription
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    share = FindPackageShare('course_practice_pkg')
    model = PathJoinSubstitution([share, 'urdf', 'rrbot.urdf.xacro'])
    rviz = PathJoinSubstitution([share, 'rviz', 'rrbot.rviz'])

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{
                'robot_description': Command(
                    [FindExecutable(name='xacro'), ' ', model]
                )
            }],
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz],
        ),
    ])