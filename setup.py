from setuptools import setup, find_packages

setup(
    name="hazel-ledger",
    version="0.1.0",
    packages=find_packages(),
    python_requires=">=3.8",
    entry_points={"console_scripts": ["tasker=tasker.cli:main"]},
)
