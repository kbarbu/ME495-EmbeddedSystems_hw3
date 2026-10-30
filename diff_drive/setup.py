from setuptools import find_packages, setup

package_name = 'diff_drive'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name, ['config/ddrive_rviz.rviz']),
        ('share/' + package_name + '/config', ['config/physical.yaml']),
        ('share/' + package_name + '/urdf', ['urdf/ddrive.urdf.xacro']),
        ('share/' + package_name + '/urdf', ['urdf/macros.xacro']),
        ('share/' + package_name + '/launch', ['launch/ddrive_rviz.launch.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Karissa Barbu',
    maintainer_email='karissabarbu2027@u.northwestern.edu',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
