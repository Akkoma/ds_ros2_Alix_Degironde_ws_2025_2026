from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'distance_mng'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='alix.degironde',
    maintainer_email='alix.Degironde@cpe.fr',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'distance_mng_pose_node_v0 = distance_mng.distance_mng_pose_node_v0:main',
            'distance_mng_node = distance_mng.distance_mng_node:main',
            'collision_mng_simple = distance_mng.collision_mng_simple:main',
            'collision_mng_service = distance_mng.collision_mng_service:main',
            'safe_controller = distance_mng.collision_mng_service:main',
            'long_nav_task = distance_mng.long_nav_task:main',
        ],
    },
)
