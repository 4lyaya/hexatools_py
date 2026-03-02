from setuptools import setup, find_packages

setup(
    name="hexatools-cli",
    version="1.0.0.0",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        "console_scripts": [
            "hexatools=hexatools.main:main",
        ],
    },
    author="Akmal Raditya Wijaya",
    author_email="akmal.raditya.wijaya@gmail.com",
    description="Master CLI Tool by HEXA",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/4lyaya/hexatools",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10.6",
)
