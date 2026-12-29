from setuptools import find_packages, setup

package_name = 'bumper_bot_py_examples'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='andrea',
    maintainer_email='andrea@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "simple_publisher = bumper_bot_py_examples.simple_publisher:main",
            "simple_subscriber = bumper_bot_py_examples.simple_subscriber:main",
            "simple_parameter = bumper_bot_py_examples.simple_parameter:main"
        ],
    },
)
