from setuptools import find_packages, setup

package_name = 'altitude_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ros2-vb',
    maintainer_email='ros2-vb@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
   'altitude_sensor =  altitude_monitor.altitude_sensor:main',
'monitor_node = altitude_monitor.monitor_node:main',
        ],
    },
)

