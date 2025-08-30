from setuptools import setup

package_name = 'scan_to_cloud'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='rafie',
    maintainer_email='rafie@example.com',
    description='LaserScan → PointCloud2 converter',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'scan_to_cloud = scan_to_cloud.scan_to_cloud:main',
        ],
    },
)
