#!/usr/bin/env python3
"""
Setup configuration for PDF Solvent - PDF Watermark Removal Tool
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

# Read requirements
requirements = (this_directory / "requirements.txt").read_text(encoding="utf-8").strip().split('\n')
# Filter out comments and empty lines
requirements = [req.strip() for req in requirements if req.strip() and not req.strip().startswith('#')]

setup(
    name="pdf-solvent",
    version="0.2.0",
    description="Remove 'RETRACTED' watermarks from Academic PDF articles",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="JP. Cardenuto",
    url="https://github.com/phillipecardenuto/pdf-watermark-removal",
    license="AGL-v3",
    packages=find_packages(),
    python_requires=">=3.12",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "pdf-solvent=PDFSolvent.__main__:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Office/Business",
        "Topic :: Multimedia :: Graphics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    keywords="pdf watermark removal retracted academic",
    project_urls={
        "Bug Reports": "https://github.com/phillipecardenuto/pdf-watermark-removal/issues",
        "Source": "https://github.com/phillipecardenuto/pdf-watermark-removal",
    },
)
