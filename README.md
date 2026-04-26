# 🎬 Video Intelligence Suite

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Powered by Memories.ai](https://img.shields.io/badge/Powered%20by-Memories.ai-purple.svg)](https://memories.ai)

> **The most comprehensive video intelligence platform for OpenClaw** — Analyze, understand, and optimize video content across TikTok, Instagram, YouTube, and Twitter with advanced AI-powered insights.

## 🚀 Quick Start

### Installation

```bash
# Install via pip
pip install video-intelligence-suite

# Or install from source
git clone https://github.com/memories-ai/video-intelligence-suite.git
cd video-intelligence-suite
pip install -e .
```

### Setup API Keys

```bash
# Required: V2 API key for social media analysis
export MEMORIES_API_KEY="sk-mavi-your-v2-key-here"

# Optional: V1 API key for video uploads (enterprise features)
export MEMORIES_V1_API_KEY="your-v1-key-here"
```

### First Analysis

```bash
# Analyze any social media video
vi analyze https://tiktok.com/@user/video/123456789

# Chat with a YouTube video
vi chat-video https://youtube.com/watch?v=abc123 "What is this video about?"

# Find fitness creators on TikTok
vi search-creators fitness --platform tiktok --follower-range "100k-500k"
```

## 🎯 Perfect For

### 🎯 **Marketers & Agencies**
- **Influencer Discovery**: Find and vet creators with AI-powered screening
- **Campaign Planning**: Generate data-driven collaboration strategies
- **Competitive Analysis**: Monitor competitor content and performance
- **Trend Monitoring**: Stay ahead with real-time trend analysis

### 🏢 **Media Companies & Enterprises**
- **Video Library Management**: Organize and search massive video collections
- **Content Analytics**: Understand usage patterns and ROI
- **Automated Workflows**: Streamline video processing pipelines
- **Enterprise Insights**: Generate comprehensive performance reports

### 🎨 **Content Creators & Influencers**
- **Performance Analytics**: Multi-platform performance tracking
- **Content Planning**: AI-powered script and storyboard generation
- **Trend Analysis**: Identify viral content opportunities
- **Growth Optimization**: Data-driven content strategy recommendations

### 👥 **Everyday Users**
- **Video Understanding**: Get transcripts, summaries, and insights
- **Interactive Q&A**: Ask questions about any video content
- **Trend Explanation**: Understand what's trending and why
- **Smart Summaries**: Quick insights from long-form content

## ⭐ Key Features

### 🔍 **Advanced Video Analysis**
- **Multi-Platform Support**: TikTok, Instagram, YouTube, Twitter
- **AI Transcription**: Accurate speech-to-text with timestamps
- **Visual Analysis**: Scene descriptions and object detection
- **Content Classification**: Topics, sentiment, and quality scoring
- **Metadata Extraction**: Views, engagement, and performance metrics

### 🎭 **Creator Intelligence**
- **Influencer Discovery**: Search by niche, engagement, location
- **Brand Safety Screening**: Comprehensive risk assessment
- **Performance Analytics**: Growth trends and audience insights
- **Competitive Analysis**: Market positioning and gap identification
- **Collaboration Planning**: Campaign ideas and cost estimation

### 📚 **Content Management**
- **Smart Library Organization**: AI-powered categorization
- **Semantic Search**: Find content by meaning, not just keywords
- **Automated Summaries**: AI-generated content descriptions
- **Usage Analytics**: Track views, engagement, and completion rates
- **Workflow Automation**: Streamlined content processing

### 🚀 **Content Creation Tools**
- **AI Script Generation**: Platform-optimized scripts with timing
- **Trend-Based Ideation**: Data-driven content ideas
- **Storyboard Planning**: Visual production planning
- **Performance Optimization**: Engagement analysis and recommendations
- **Multi-Platform Adaptation**: Optimize content for each platform

## 🛠️ Installation & Configuration

### Prerequisites

- Python 3.8 or higher
- OpenClaw framework (for skill integration)
- Memories.ai API access

### Environment Setup

```bash
# Clone the repository
git clone https://github.com/memories-ai/video-intelligence-suite.git
cd video-intelligence-suite

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e .

# Set up API keys
echo 'export MEMORIES_API_KEY="sk-mavi-your-key"' >> ~/.bashrc
echo 'export MEMORIES_V1_API_KEY="your-v1-key"' >> ~/.bashrc
source ~/.bashrc

# Verify installation
vi health-check
```

### OpenClaw Integration

```bash
# Install as OpenClaw skill
clawhub install video-intelligence-suite

# Or link local development version
ln -s /path/to/video-intelligence-suite ~/.openclaw/skills/video-intelligence-suite
```

## 📖 Usage Examples

### For Marketers

```python
from video_intelligence_suite import MarketingIntelligence, VideoWorkflows

# Initialize marketing tools
marketing = MarketingIntelligence(api_key="your-key")
workflows = VideoWorkflows(api_key="your-key")

# Find beauty influencers
creators = await marketing.search_creators_by_niche(
    niche="beauty",
    platform="instagram",
    follower_range="100k-500k",
    location="US"
)

# Screen an influencer
screening = await marketing.screen_influencer(
    creator_handle="beautyguru123",
    platform="instagram",
    analysis_depth="comprehensive"
)

print(f"Brand Safety Score: {screening['brand_safety']['overall_score']}/10")
print(f"Engagement Rate: {screening['performance_analysis']['engagement_rate']:.2%}")

# Run complete influencer discovery workflow
campaign_brief = {
    "niche": "sustainable fashion",
    "platform": "instagram",
    "budget": 25000,
    "target_audience": {
        "age_range": "25-35",
        "interests": ["sustainability", "fashion"]
    }
}

results = await workflows.influencer_discovery_workflow(campaign_brief)
print(f"Found {len(results['top_candidates'])} qualified candidates")
```

### For Media Companies

```python
from video_intelligence_suite import MediaIntelligence

# Initialize media tools
media = MediaIntelligence(
    api_key="your-v2-key",
    v1_api_key="your-v1-key"  # For uploads
)

# Upload and index video
result = await media.upload_and_index_video(
    file_path="/path/to/training_video.mp4",
    metadata={
        "title": "Q4 Sales Training",
        "category": "training",
        "department": "sales"
    },
    auto_categorize=True,
    generate_summary=True
)

# Search video library
search_results = await media.search_video_library(
    query="quarterly results presentation",
    filters={
        "category": "meetings",
        "date_range": "last_month"
    }
)

# Generate analytics report
analytics = await media.generate_video_report(
    timeframe="last_quarter",
    include_analytics=True,
    include_recommendations=True
)

print(f"Library: {analytics['library_overview']['total_videos']} videos")
print(f"Usage: {analytics['usage_analytics']['total_views']:,} views")
```

### For Content Creators

```python
from video_intelligence_suite import ContentCreatorTools

# Initialize content tools
content = ContentCreatorTools(api_key="your-key")

# Analyze your performance
performance = await content.analyze_creator_performance(
    platforms=["tiktok", "instagram", "youtube"],
    username="your_username",
    analysis_period="last_30_days"
)

print(f"Total views: {performance['overall_metrics']['total_views']:,}")
print(f"Engagement rate: {performance['overall_metrics']['average_engagement_rate']:.2%}")

# Generate AI script
script = await content.generate_video_script(
    topic="morning routine for productivity",
    platform="tiktok",
    duration=60,
    style="educational"
)

print("Generated Script:")
print(script['full_script'])
print(f"Hashtags: {', '.join(script['optimization_elements']['hashtags'])}")

# Analyze trends
trends = await content.analyze_niche_trends(
    niche="productivity",
    platform="tiktok",
    timeframe="last_7_days"
)

print("Trending elements:")
for element in trends['trending_elements'][:3]:
    print(f"- {element['element']} (+{element['usage_growth']}% growth)")
```

### For Everyday Users

```python
from video_intelligence_suite import VideoIntelligence

# Initialize video intelligence
vi = VideoIntelligence(api_key="your-key")

# Analyze any video
analysis = await vi.analyze_social_video("https://tiktok.com/@user/video/123")

print(f"Topics: {', '.join(analysis['content_analysis']['topics'])}")
print(f"Sentiment: {analysis['content_analysis']['sentiment']}")

# Chat with a video
response = await vi.chat_with_video(
    "https://youtube.com/watch?v=abc123",
    "What are the main points of this video?"
)

print(f"Answer: {response['answer']}")

# Get video summary
summary = extract_summary_from_analysis(analysis)
print(f"Summary: {summary}")
```

## 🔧 CLI Usage

The Video Intelligence Suite includes a powerful command-line interface:

```bash
# Analyze videos
vi analyze https://tiktok.com/@user/video/123 --output analysis.json

# Interactive video Q&A
vi chat-video https://youtube.com/watch?v=abc "What is this about?"

# Creator discovery
vi search-creators fitness --platform tiktok --follower-range "100k-500k"

# Influencer screening
vi screen-influencer @username tiktok --depth comprehensive

# Content planning
vi generate-script "productivity tips" --platform tiktok --duration 30

# Trend analysis
vi trend-analysis beauty --platform instagram --timeframe last_7_days

# System health check
vi health-check
```

## 📊 API Reference

### Core Classes

#### `VideoIntelligence`
Base class for video analysis operations.

```python
class VideoIntelligence:
    async def analyze_social_video(self, video_url: str, analysis_type: str = "standard") -> Dict
    async def chat_with_video(self, video_url: str, question: str) -> Dict
    async def get_video_transcript(self, video_url: str, language: str = "auto") -> Dict
    async def get_video_metadata(self, video_url: str) -> Dict
```

#### `MarketingIntelligence`
Marketing-focused tools for influencer discovery and campaign planning.

```python
class MarketingIntelligence(VideoIntelligence):
    async def search_creators_by_niche(self, niche: str, platform: str, **filters) -> Dict
    async def screen_influencer(self, creator_handle: str, platform: str, analysis_depth: str) -> Dict
    async def analyze_video_performance(self, video_urls: List[str]) -> Dict
    async def generate_campaign_brief(self, creators: List[str], campaign_goals: Dict) -> Dict
```

#### `MediaIntelligence`
Enterprise video library management and analytics.

```python
class MediaIntelligence(VideoIntelligence):
    async def upload_and_index_video(self, file_path: str, metadata: Dict = None) -> Dict
    async def search_video_library(self, query: str, filters: Dict = None) -> Dict
    async def create_video_collection(self, name: str, criteria: Dict) -> Dict
    async def generate_video_report(self, timeframe: str, include_analytics: bool) -> Dict
```

#### `ContentCreatorTools`
Content creation and performance optimization tools.

```python
class ContentCreatorTools(VideoIntelligence):
    async def analyze_creator_performance(self, platforms: List[str], username: str) -> Dict
    async def generate_video_script(self, topic: str, platform: str, duration: int) -> Dict
    async def analyze_niche_trends(self, niche: str, platform: str, timeframe: str) -> Dict
    async def create_content_calendar(self, goals: Dict, timeframe: str) -> Dict
```

#### `VideoWorkflows`
Automated workflow orchestration for complex operations.

```python
class VideoWorkflows(VideoIntelligence):
    async def influencer_discovery_workflow(self, campaign_brief: Dict) -> Dict
    async def content_production_workflow(self, production_brief: Dict) -> Dict
    async def social_media_monitoring_workflow(self, monitoring_config: Dict) -> Dict
    async def video_library_management_workflow(self, library_config: Dict) -> Dict
```

## ⚙️ Configuration

### Environment Variables

```bash
# Required for social media analysis
MEMORIES_API_KEY="sk-mavi-your-v2-key"

# Optional for video uploads
MEMORIES_V1_API_KEY="your-v1-key"

# Optional configuration
VI_CONFIG_PATH="/path/to/config.json"
VI_CACHE_DIR="~/.cache/video_intelligence_suite"
VI_LOG_LEVEL="INFO"
```

### Configuration File

Create `~/.config/video_intelligence_suite/config.json`:

```json
{
  "api_settings": {
    "timeout_seconds": 60,
    "max_retries": 3
  },
  "rate_limiting": {
    "requests_per_minute": 60,
    "burst_limit": 10
  },
  "analysis_defaults": {
    "analysis_type": "standard",
    "include_visual_analysis": true
  },
  "platform_settings": {
    "tiktok": {
      "optimal_duration_range": [15, 30],
      "engagement_rate_benchmark": 0.08
    }
  }
}
```

## 🔒 Security & Privacy

### API Key Security
- API keys are never logged or cached
- All requests use HTTPS encryption
- Support for environment variable masking

### Data Privacy
- No video content is stored permanently
- Analysis results can be cached locally only
- User content is processed but not retained

### Enterprise Features
- Audit logging for compliance
- Custom data retention policies
- Webhook signature verification
- IP allowlist support

## 🤝 Contributing

We welcome contributions! See our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Setup

```bash
# Clone and setup development environment
git clone https://github.com/memories-ai/video-intelligence-suite.git
cd video-intelligence-suite

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest tests/

# Format code
black video_intelligence_suite/
flake8 video_intelligence_suite/

# Type checking
mypy video_intelligence_suite/
```

### Contributing Guidelines

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature-name`
3. **Add tests for new functionality**
4. **Ensure all tests pass**: `pytest`
5. **Follow code style**: `black` and `flake8`
6. **Update documentation** as needed
7. **Submit a pull request**

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Links

- **Documentation**: https://docs.video-intelligence-suite.com
- **API Reference**: https://api.video-intelligence-suite.com/docs
- **Discord Community**: https://discord.gg/video-intelligence
- **GitHub Issues**: https://github.com/memories-ai/video-intelligence-suite/issues
- **Memories.ai Platform**: https://memories.ai

## 🙏 Acknowledgments

- **Memories.ai** for providing the powerful video intelligence API
- **OpenClaw Community** for the amazing framework and ecosystem
- **Contributors** who help make this project better

---

<div align="center">

**Made with ❤️ for the OpenClaw community**

[⭐ Star us on GitHub](https://github.com/memories-ai/video-intelligence-suite) | [📖 Read the Docs](https://docs.video-intelligence-suite.com) | [💬 Join Discord](https://discord.gg/video-intelligence)

</div>