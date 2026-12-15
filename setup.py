from setuptools import setup

setup(
    name='tierlist',
    author='Joan A. Pinol  (japinol)',
    version='0.1.0',
    license='MIT',
    description="Simple Tier List",
    long_description="Simple Tier List",
    url='https://github.com/japinol7/tier-list',
    packages=['tierlist'],
    python_requires='>=3.15',
    install_requires=['pygame-ce', 'pygame-gui'],
    entry_points={
        'console_scripts': [
            'tierlist=tierlist.__main__:main',
            ],
    },
)
