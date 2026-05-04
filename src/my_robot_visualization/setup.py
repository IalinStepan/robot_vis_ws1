from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'my_robot_visualization'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # URDF
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),
        # Меши и текстуры
        (os.path.join('share', package_name, 'meshes'), glob('meshes/*')),
        # Конфиги
        (os.path.join('share', package_name, 'config'), glob('config/*')),
        # Launch-файлы
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='you',
    maintainer_email='you@example.com',
    description='Robot visualization with URDF',
    license='TODO',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # здесь больше не нужен marker_publisher, но можешь оставить
        ],
    },
)