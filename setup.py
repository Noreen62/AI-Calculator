from setuptools import setup, find_packages

setup(
    name="ai-calculator-agent",
    version="1.0.0",
    author="Your Name",
    description="AI Calculator Agent with memory and structured output",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "colorama>=0.4.4",
    ],
    extras_require={
        "api": ["flask>=2.0.0", "fastapi>=0.68.0", "uvicorn>=0.15.0"],
        "test": ["pytest>=6.0.0", "pytest-cov>=2.12.0"],
    },
    entry_points={
        "console_scripts": [
            "calc-agent=cli.main:main",
        ],
    },
)