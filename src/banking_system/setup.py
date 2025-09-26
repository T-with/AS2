from setuptools import setup, find_packages

setup(
    name="simple-banking-system",
    version="0.1",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=["pytest>=8.0.0"],
)