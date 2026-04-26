from setuptools import setup, find_packages
import os

# Read the README file
current_directory = os.path.abspath(os.path.dirname(__file__))
try:
    with open(os.path.join(current_directory, 'SKILL.md'), encoding='utf-8') as f:
        long_description = f.read()
except Exception:
    long_description = 'Video Intelligence Suite for OpenClaw'

setup(
    name="video-intelligence-suite",
    version="1.0.0",
    description="Comprehensive video analysis and intelligence platform powered by Memories.ai",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Shawn Shen",
    author_email="shawn.shen@memories.ai",
    url="https://github.com/memories-ai/video-intelligence-suite",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Multimedia :: Video",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=[
        "aiohttp>=3.8.0",
        "asyncio",
        "requests>=2.28.0",
        "python-dateutil>=2.8.2",
        "pydantic>=1.10.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=1.0.0",
        ],
        "enterprise": [
            "redis>=4.3.0",
            "celery>=5.2.0",
            "sqlalchemy>=1.4.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "vi=video_intelligence_suite.cli:main",
        ],
        "openclaw.skills": [
            "video-intelligence=video_intelligence_suite:VideoIntelligenceSkill",
        ],
    },
    include_package_data=True,
    package_data={
        "video_intelligence_suite": [
            "config/*.json",
            "templates/*.json",
            "examples/*.py",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/memories-ai/video-intelligence-suite/issues",
        "Source": "https://github.com/memories-ai/video-intelligence-suite",
        "Documentation": "https://docs.video-intelligence-suite.com",
    },
)