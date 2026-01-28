from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="discogs-collection-explorer",
    version="1.0.0",
    author="Will Chatham",
    description="Interactive terminal tool for exploring your Discogs collection",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/willc/discogs-collection-explorer",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.7',
    install_requires=[
        'discogs-client>=2.3.0',
        'python-dotenv>=0.19.0',
        'rich>=13.0.0',
        'tabulate>=0.9.0',
    ],
    entry_points={
        'console_scripts': [
            'discogs-explorer=discogs_explorer.cli:main',
        ],
    },
)
