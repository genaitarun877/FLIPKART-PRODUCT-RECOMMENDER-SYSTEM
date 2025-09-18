from setuptools import setup, find_packages

with open("requirements.txt") as f:
    reuirements=f.read().splitlines()

setup(
    name="FLIPKART RECOMMENDAR",
    version="0.1",
    author="Tarun",
    packages=find_packages(),
    install_requires=reuirements,

)