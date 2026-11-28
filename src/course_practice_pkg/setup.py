from setuptools import find_packages, setup
from glob import glob

package_name = 'course_practice_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/urdf', glob('urdf/*.xacro')),
        ('share/' + package_name + '/rviz', glob('rviz/*.rviz')),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/third_party/ros2_control_demos',
            ['third_party/ros2_control_demos/LICENSE',
            'third_party/ros2_control_demos/SOURCE.txt']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='root@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'hello_node = course_practice_pkg.hello_node:main',
            'min_distance_node = course_practice_pkg.min_distance_node:main',
            'sum_server = course_practice_pkg.sum_server:main',
            'sum_client = course_practice_pkg.sum_client:main',
        ],
    },
)
