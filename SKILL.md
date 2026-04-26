# Video Intelligence Suite

A comprehensive video analysis and intelligence platform powered by Memories.ai API. This skill suite provides advanced video understanding, social media analytics, content creation tools, and automated workflows for marketers, media companies, content creators, and everyday users.

## 🚀 Quick Start

**For Marketers:**
- `/vi influencer-discovery` - Find and vet influencers for campaigns
- `/vi creator-search beauty lifestyle` - Search creators by niche
- `/vi screen-influencer @username tiktok` - Deep influencer analysis

**For Media Companies:**
- `/vi upload-video /path/to/video.mp4` - Upload and index videos
- `/vi search-library "training materials"` - Search your video library
- `/vi library-report` - Generate analytics report

**For Content Creators:**
- `/vi analyze-performance tiktok instagram` - Multi-platform performance analysis
- `/vi generate-script "productivity tips" tiktok 60` - AI script generation
- `/vi trend-analysis productivity tiktok` - Niche trend analysis

**For Everyone:**
- `/vi analyze https://tiktok.com/@user/video/123` - Analyze any social video
- `/vi chat-video https://youtube.com/watch?v=abc "What is this about?"` - Video Q&A
- `/vi summarize https://youtube.com/watch?v=abc` - Quick video summary

## 🎯 Core Capabilities

### 📊 Social Media Intelligence (V2 API)
- **Platform Support**: TikTok, Instagram, YouTube, Twitter
- **Video Analysis**: Transcripts, visual analysis, sentiment, topics
- **Creator Analytics**: Performance metrics, audience insights, content patterns
- **Trend Analysis**: Real-time trend monitoring, viral pattern detection
- **Competitive Intelligence**: Competitor analysis, market gap identification

### 📚 Video Library Management (V1 API)
- **Video Upload & Indexing**: Automated content organization
- **Semantic Search**: AI-powered video discovery
- **Library Analytics**: Usage patterns, content gaps, performance insights
- **Automated Workflows**: Content categorization, summary generation
- **Enterprise Features**: Bulk operations, access controls, integration APIs

### 🎬 Content Creation Tools
- **AI Script Generation**: Platform-optimized scripts with timing
- **Storyboard Creation**: Visual production planning
- **Trend-Based Ideation**: Data-driven content ideas
- **Production Planning**: Equipment, crew, budget estimation
- **Performance Optimization**: Engagement analysis, A/B testing insights

### ⚙️ Automated Workflows
- **Influencer Discovery**: Complete vetting pipeline
- **Content Production**: End-to-end creation workflows
- **Social Monitoring**: Competitor and trend tracking
- **Library Management**: Automated organization and optimization

## 🏢 Use Cases by User Type

### 🎯 Marketers & Agencies

**Influencer Marketing:**
- `/vi influencer-discovery --niche "beauty" --platform "instagram" --budget 50000`
- `/vi screen-influencer @beautyguru123 instagram --depth comprehensive`
- `/vi campaign-brief @influencer1 @influencer2 --goal awareness --audience "gen-z"`

**Competitive Analysis:**
- `/vi competitor-analysis @brand1 @brand2 @brand3 --platforms tiktok instagram`
- `/vi market-gaps beauty --platforms instagram tiktok`
- `/vi trend-opportunities beauty --timeframe last_30_days`

**Content Strategy:**
- `/vi content-ideation beauty --platform tiktok --trends --competitors`
- `/vi viral-analysis https://tiktok.com/@viral/video/123 --extract-patterns`
- `/vi campaign-performance --campaign-id summer2024 --platforms all`

**Creator Search & Discovery:**
- `/vi creator-search --niche "fitness" --followers "100k-500k" --engagement ">5%"`
- `/vi creator-database-search --keywords "sustainable fashion" --location "US"`
- `/vi bulk-creator-analysis creators_list.csv --metrics full`

### 🎬 Media Companies & Enterprises

**Video Library Management:**
- `/vi upload-batch /path/to/videos/ --auto-categorize --generate-summaries`
- `/vi library-audit --identify-duplicates --missing-metadata --optimization-opportunities`
- `/vi search-library "quarterly results presentation" --filters category:meetings,date:2024`

**Content Organization:**
- `/vi auto-categorize --rules config/categorization_rules.json`
- `/vi generate-collections --criteria trending --criteria department:sales`
- `/vi metadata-enhancement --batch-size 50 --ai-analysis`

**Analytics & Reporting:**
- `/vi library-analytics --timeframe last_quarter --include-usage --include-engagement`
- `/vi content-performance --top-viewed --completion-rates --search-patterns`
- `/vi roi-analysis --content-types --department-usage --storage-optimization`

**Workflow Automation:**
- `/vi setup-workflows --auto-categorization --summary-generation --quality-monitoring`
- `/vi scheduled-reports weekly --recipients management@company.com --metrics engagement,usage`
- `/vi integration-setup --crm salesforce --cms wordpress --analytics google`

### 🎨 Content Creators & Influencers

**Performance Analysis:**
- `/vi analyze-performance @username --platforms tiktok instagram youtube --period last_30_days`
- `/vi engagement-audit --identify-drop-offs --content-patterns --audience-insights`
- `/vi cross-platform-comparison --optimize-for engagement --identify-top-platform`

**Content Planning:**
- `/vi trend-analysis fitness --platform tiktok --competitor-gaps --viral-patterns`
- `/vi content-calendar --niche fitness --posting-frequency daily --platform-optimization`
- `/vi hashtag-research fitness --trending --engagement-boost --reach-optimization`

**Script & Storyboard Generation:**
- `/vi generate-script "morning routine tips" --platform tiktok --duration 30 --style educational`
- `/vi storyboard-creation script.json --visual-planning --equipment-list --shot-list`
- `/vi production-planning scripts/ --timeline --budget --crew-requirements`

**Growth Optimization:**
- `/vi audience-insights @username --demographics --interests --peak-activity`
- `/vi content-optimization --hook-analysis --call-to-action-optimization --thumbnail-suggestions`
- `/vi collaboration-opportunities --similar-creators --cross-promotion --partnership-ideas`

### 👥 Everyday Users

**Video Understanding:**
- `/vi analyze https://tiktok.com/@user/video/123` - Get transcript, topics, sentiment
- `/vi summarize https://youtube.com/watch?v=abc123 --length brief` - Quick summary
- `/vi chat-video https://youtube.com/watch?v=abc123 "What are the main points?"` - Interactive Q&A

**Social Media Insights:**
- `/vi explain-trend #productivitytok` - Understand social trends
- `/vi video-details https://instagram.com/reel/abc123` - Detailed video analysis
- `/vi creator-insights @username tiktok` - Learn about creators you follow

**Personal Analytics:**
- `/vi my-watching-patterns` - Analyze your viewing habits (if logged in)
- `/vi content-discovery fitness --personalized` - Find content you'll like
- `/vi save-analysis url --tag "inspiration" --notes "great editing style"`

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- OpenClaw framework
- Memories.ai API access

### API Keys Setup

**V2 API Key (Social Media Analysis):**
```bash
export MEMORIES_API_KEY="sk-mavi-your-v2-key-here"
```

**V1 API Key (Video Upload/Library - Optional):**
```bash
export MEMORIES_V1_API_KEY="your-v1-key-here"
```

### Install the Skill

```bash
# Install via clawhub
clawhub install video-intelligence-suite

# Or clone and install locally
git clone https://github.com/your-repo/video-intelligence-suite
cd video-intelligence-suite
pip install -e .
```

### Verify Installation

```bash
/vi health-check
```

## 📋 Command Reference

### Core Analysis Commands

#### `/vi analyze <url>`
Analyze any social media video for transcript, topics, sentiment, and insights.

**Examples:**
```bash
/vi analyze https://tiktok.com/@user/video/123
/vi analyze https://youtube.com/watch?v=abc123 --include-visual-analysis
/vi analyze https://instagram.com/reel/abc123 --format detailed
```

**Options:**
- `--include-visual-analysis` - Add visual scene descriptions
- `--format brief|detailed|json` - Output format
- `--save-analysis` - Save results for later reference

#### `/vi chat-video <url> "<question>"`
Interactive Q&A with any video content.

**Examples:**
```bash
/vi chat-video "https://youtube.com/watch?v=abc123" "What are the key takeaways?"
/vi chat-video "https://tiktok.com/@user/video/123" "How long is this tutorial?"
/vi chat-video "https://youtube.com/watch?v=abc123" "Is this suitable for beginners?"
```

#### `/vi summarize <url>`
Generate AI-powered summaries of video content.

**Examples:**
```bash
/vi summarize https://youtube.com/watch?v=abc123
/vi summarize https://youtube.com/watch?v=abc123 --length brief
/vi summarize https://youtube.com/watch?v=abc123 --focus-on "main arguments"
```

**Options:**
- `--length brief|medium|detailed` - Summary length
- `--focus-on "<topic>"` - Focus summary on specific aspects
- `--bullet-points` - Format as bullet points

### Marketing Commands

#### `/vi influencer-discovery`
Complete influencer discovery workflow with vetting and recommendations.

**Example:**
```bash
/vi influencer-discovery \
  --niche "sustainable fashion" \
  --platform instagram \
  --budget 25000 \
  --audience "millennials,gen-z" \
  --location "US,Canada"
```

**Options:**
- `--niche` - Content niche/category
- `--platform` - Target platform
- `--budget` - Campaign budget
- `--follower-range` - e.g., "50k-500k"
- `--engagement-min` - Minimum engagement rate
- `--location` - Geographic targeting
- `--audience` - Target audience characteristics

#### `/vi creator-search <niche>`
Search for creators in specific niches with filtering options.

**Examples:**
```bash
/vi creator-search fitness --platform tiktok --followers "100k-1M"
/vi creator-search "productivity tips" --engagement ">6%" --location US
/vi creator-search beauty --verified-only --brand-safe
```

**Options:**
- `--platform` - Platform filter
- `--followers` - Follower count range
- `--engagement` - Engagement rate filter
- `--location` - Geographic filter
- `--verified-only` - Only verified creators
- `--brand-safe` - Only brand-safe content

#### `/vi screen-influencer <username> <platform>`
Deep influencer analysis and brand safety screening.

**Examples:**
```bash
/vi screen-influencer @beautyguru123 instagram
/vi screen-influencer @fitnesslover tiktok --depth comprehensive
/vi screen-influencer @techreviewer youtube --include-audience-analysis
```

**Options:**
- `--depth quick|standard|comprehensive` - Analysis depth
- `--include-audience-analysis` - Add audience insights
- `--brand-safety-focus` - Focus on brand safety metrics
- `--competitive-analysis` - Compare to similar creators

#### `/vi campaign-brief <influencers>`
Generate campaign briefs and collaboration suggestions.

**Example:**
```bash
/vi campaign-brief @influencer1 @influencer2 \
  --goal awareness \
  --product "eco-friendly water bottle" \
  --audience "environmentally conscious millennials"
```

### Media & Enterprise Commands

#### `/vi upload-video <path>`
Upload and automatically index videos with AI analysis.

**Examples:**
```bash
/vi upload-video /path/to/training_video.mp4
/vi upload-video /path/to/presentation.mp4 --category meetings --auto-summary
/vi upload-video https://youtube.com/watch?v=abc123 --title "Product Demo"
```

**Options:**
- `--category` - Content category
- `--tags` - Comma-separated tags
- `--auto-summary` - Generate AI summary
- `--department` - Department/team assignment
- `--access-level` - Access permissions

#### `/vi search-library "<query>"`
Semantic search across your video library.

**Examples:**
```bash
/vi search-library "quarterly sales results"
/vi search-library "onboarding materials" --category training --date-range "last_month"
/vi search-library "product demo" --duration "5-15 minutes" --department sales
```

**Options:**
- `--category` - Filter by category
- `--date-range` - Date range filter
- `--duration` - Duration filter
- `--department` - Department filter
- `--tags` - Tag filter
- `--sort-by` - relevance|date|views|duration

#### `/vi library-audit`
Comprehensive library analysis with optimization recommendations.

**Examples:**
```bash
/vi library-audit --identify-duplicates --missing-metadata
/vi library-audit --usage-analysis --storage-optimization
/vi library-audit --content-gaps --categorization-review
```

**Options:**
- `--identify-duplicates` - Find duplicate content
- `--missing-metadata` - Find incomplete metadata
- `--usage-analysis` - Analyze usage patterns
- `--content-gaps` - Identify content gaps
- `--storage-optimization` - Storage recommendations

#### `/vi library-analytics`
Generate comprehensive library analytics and reports.

**Examples:**
```bash
/vi library-analytics --timeframe last_quarter
/vi library-analytics --include-usage --include-engagement --export-report
/vi library-analytics --department-breakdown --roi-analysis
```

### Content Creation Commands

#### `/vi analyze-performance <platforms>`
Multi-platform creator performance analysis.

**Examples:**
```bash
/vi analyze-performance tiktok instagram --username @creator
/vi analyze-performance youtube --channel "Channel Name" --period last_30_days
/vi analyze-performance instagram tiktok twitter --competitive-analysis
```

**Options:**
- `--username` - Creator username
- `--channel` - YouTube channel name
- `--period` - Analysis timeframe
- `--competitive-analysis` - Include competitor comparison
- `--export-report` - Export detailed report

#### `/vi generate-script "<topic>"`
AI-powered script generation with platform optimization.

**Examples:**
```bash
/vi generate-script "morning routine tips" --platform tiktok --duration 30
/vi generate-script "productivity hacks" --style educational --audience "young professionals"
/vi generate-script "product review" --style entertaining --call-to-action subscribe
```

**Options:**
- `--platform` - Target platform
- `--duration` - Video duration in seconds
- `--style` - educational|entertainment|promotional|storytelling
- `--audience` - Target audience
- `--call-to-action` - Desired action

#### `/vi trend-analysis <niche>`
Real-time trend analysis for content planning.

**Examples:**
```bash
/vi trend-analysis fitness --platform tiktok
/vi trend-analysis "productivity tips" --competitor-gaps --viral-patterns
/vi trend-analysis beauty --hashtag-trends --audio-trends
```

**Options:**
- `--platform` - Platform focus
- `--competitor-gaps` - Identify competitive gaps
- `--viral-patterns` - Analyze viral content patterns
- `--hashtag-trends` - Include hashtag analysis
- `--audio-trends` - Include audio trend analysis (TikTok)

#### `/vi content-production`
End-to-end content production workflow.

**Example:**
```bash
/vi content-production \
  --niche fitness \
  --platform tiktok \
  --quantity 5 \
  --duration 30 \
  --budget 2000
```

**Options:**
- `--niche` - Content niche
- `--platform` - Target platform
- `--quantity` - Number of videos to plan
- `--duration` - Target duration
- `--budget` - Production budget
- `--complexity` - simple|moderate|complex

### Workflow Commands

#### `/vi setup-workflow <type>`
Set up automated video processing workflows.

**Examples:**
```bash
/vi setup-workflow influencer-monitoring --niche fitness --check-frequency daily
/vi setup-workflow content-production --weekly-batch 3 --auto-optimize
/vi setup-workflow library-management --auto-categorize --generate-summaries
```

**Types:**
- `influencer-monitoring` - Monitor influencers and competitors
- `content-production` - Automated content planning
- `library-management` - Video library automation
- `social-monitoring` - Track social media trends

#### `/vi workflow-status`
Check status of active workflows.

```bash
/vi workflow-status --active-only
/vi workflow-status --workflow-id abc123 --detailed
```

## ⚙️ Configuration

### Skill Configuration

Create `~/.openclaw/workspace/video-intelligence-suite/config.json`:

```json
{
  "api_keys": {
    "memories_v2": "sk-mavi-your-key",
    "memories_v1": "your-v1-key"
  },
  "default_platforms": ["tiktok", "instagram"],
  "analysis_depth": "standard",
  "cache_duration": 3600,
  "rate_limit": {
    "requests_per_minute": 60,
    "burst_limit": 10
  },
  "workflows": {
    "auto_save_results": true,
    "notification_webhook": "https://your-webhook.com",
    "report_schedule": "weekly"
  }
}
```

### Platform-Specific Settings

```json
{
  "platforms": {
    "tiktok": {
      "max_video_length": 180,
      "optimal_duration": "15-30",
      "trending_threshold": 100000
    },
    "instagram": {
      "max_video_length": 90,
      "optimal_duration": "30-60",
      "story_analysis": true
    },
    "youtube": {
      "max_video_length": "unlimited",
      "chapter_analysis": true,
      "comment_analysis": false
    }
  }
}
```

## 📊 Output Formats

### Analysis Results

```json
{
  "video_url": "https://tiktok.com/@user/video/123",
  "platform": "tiktok",
  "analysis": {
    "transcript": {
      "language": "en",
      "segments": [
        {"start": 0, "end": 3, "text": "Here's how to be more productive..."}
      ]
    },
    "visual_analysis": {
      "scenes": [
        {"timestamp": 0, "description": "Person sitting at desk with laptop"}
      ]
    },
    "content_analysis": {
      "topics": ["productivity", "work", "tips"],
      "sentiment": "positive",
      "word_count": 87,
      "reading_level": "grade_8"
    },
    "metadata": {
      "duration": 45,
      "view_count": 125000,
      "like_count": 8500,
      "comment_count": 234
    }
  }
}
```

### Performance Analysis

```json
{
  "creator": "@username",
  "platforms": ["tiktok", "instagram"],
  "analysis_period": "last_30_days",
  "overall_metrics": {
    "total_views": 2500000,
    "total_engagement": 200000,
    "average_engagement_rate": 0.08,
    "videos_analyzed": 25
  },
  "platform_performance": {
    "tiktok": {
      "metrics": {
        "total_views": 1800000,
        "engagement_rate": 0.09,
        "posting_frequency": "daily"
      }
    }
  },
  "optimization_recommendations": [
    {
      "category": "engagement",
      "recommendation": "Improve video hooks",
      "expected_impact": "20-30% increase in engagement"
    }
  ]
}
```

## 🔧 Advanced Usage

### Batch Processing

```bash
# Analyze multiple videos
/vi batch-analyze urls_list.txt --output results.json

# Bulk creator screening
/vi bulk-screen-creators creators.csv --brand-safety-focus

# Library batch upload
/vi batch-upload /path/to/videos/ --auto-categorize --parallel 5
```

### Custom Workflows

```python
# Create custom workflow
from video_intelligence_suite import VideoWorkflows

workflows = VideoWorkflows(api_key="your-key")

# Custom influencer discovery
result = await workflows.influencer_discovery_workflow({
    "niche": "sustainable fashion",
    "platform": "instagram",
    "target_audience": {"age_range": "25-35", "interests": ["sustainability", "fashion"]},
    "budget": 50000
})
```

### Integration Examples

```python
# Integration with other tools
from video_intelligence_suite import MarketingIntelligence

marketing = MarketingIntelligence()

# Get creator recommendations
creators = await marketing.search_creators_by_niche("fitness", platform="tiktok")

# Screen each creator
for creator in creators["creators"][:5]:
    screening = await marketing.screen_influencer(
        creator["handle"], "tiktok", "comprehensive"
    )
    print(f"{creator['handle']}: {screening['brand_safety']['overall_score']}/10")
```

## 🆘 Troubleshooting

### Common Issues

**API Key Errors:**
```bash
# Check API key format
echo $MEMORIES_API_KEY | grep "sk-mavi-"

# Test API connection
/vi health-check --test-api
```

**Rate Limiting:**
```bash
# Check rate limit status
/vi rate-limit-status

# Adjust rate limits in config
/vi config set rate_limit.requests_per_minute 30
```

**Video Analysis Failures:**
```bash
# Retry with different settings
/vi analyze <url> --fallback-mode --timeout 60

# Check video accessibility
/vi validate-url <url>
```

### Error Codes

- `VIE001`: Invalid API key format
- `VIE002`: Rate limit exceeded
- `VIE003`: Video not accessible
- `VIE004`: Unsupported platform
- `VIE005`: Analysis timeout
- `VIE006`: Insufficient API credits

### Support

- **Documentation**: https://docs.video-intelligence-suite.com
- **API Reference**: https://api.video-intelligence-suite.com/docs
- **Community**: https://discord.gg/video-intelligence
- **Issues**: https://github.com/your-repo/video-intelligence-suite/issues

## 📈 Roadmap

### Upcoming Features

**Q2 2024:**
- [ ] Real-time trend monitoring
- [ ] Advanced competitor analysis
- [ ] Multi-language support
- [ ] Custom model training

**Q3 2024:**
- [ ] Live video analysis
- [ ] Advanced workflow automation
- [ ] Enterprise SSO integration
- [ ] Custom reporting dashboards

**Q4 2024:**
- [ ] AI-powered content generation
- [ ] Advanced audience segmentation
- [ ] Predictive analytics
- [ ] Cross-platform campaign optimization

## 📄 License

MIT License - see LICENSE file for details.

## 🤝 Contributing

We welcome contributions! See CONTRIBUTING.md for guidelines.

1. Fork the repository
2. Create your feature branch
3. Add tests for new functionality
4. Submit a pull request

## 📞 Support

- **Email**: support@video-intelligence-suite.com
- **Discord**: https://discord.gg/video-intelligence
- **Documentation**: https://docs.video-intelligence-suite.com
- **Status Page**: https://status.video-intelligence-suite.com