from setuptools import setup
import os
from glob import glob

package_name = 'factory_robot_controller'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name), glob('launch/*launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Kaan Akgün',
    maintainer_email='info@kakgun.com',
    description='A demo package for a smart factory robot controller.',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'mock_sensor_node = factory_robot_controller.mock_sensor_node:main',
            'navigation_node = factory_robot_controller.navigation_node:main',
        ],
    },
)