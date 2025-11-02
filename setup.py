from setuptools import find_packages, setup

package_name = 'belajar-game-controller'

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
    maintainer='sheva',
    maintainer_email='sheva@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
	    'publisher_game = belajar_game_controller.publisher_game:main',
            'subscriber_game = belajar_game_controller.subscriber_game:main',
        ],
    },
)
