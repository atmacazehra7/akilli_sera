from setuptools import find_packages, setup

package_name = 'akilli_sera'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ogrenci',
    maintainer_email='ogrenci@todo.todo',
    description='Akilli sera sulama projesi',
    license='Apache-2.0',
    extras_require={'test': ['pytest']},
    entry_points={
        'console_scripts': [
            'sensor_run = akilli_sera.nem_sensor:main',
            'sulama_run = akilli_sera.sulama:main',
        ],
    },
)
