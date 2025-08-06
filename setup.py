from setuptools import setup,find_packages


with open('requirements.txt') as file:
    requires=file.read().splitlines()



setup(
    name='flipkart_bot',
    version='0.1',
    author='Ram',
    packages=find_packages(),
    install_requires=requires
)

