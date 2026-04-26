# 🤝 Contributing to Video Intelligence Suite

Thank you for your interest in contributing to the Video Intelligence Suite! We welcome contributions from developers, content creators, marketers, and anyone who wants to help improve video intelligence for the OpenClaw community.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- A Memories.ai API key for testing

### Development Setup

1. **Fork the repository**
   ```bash
   # Fork on GitHub, then clone your fork
   git clone https://github.com/YOUR_USERNAME/video-intelligence-suite.git
   cd video-intelligence-suite
   ```

2. **Set up development environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install in development mode
   pip install -e ".[dev]"
   ```

3. **Configure API keys for testing**
   ```bash
   # Copy example environment file
   cp .env.example .env
   
   # Edit .env with your API keys
   MEMORIES_API_KEY="sk-mavi-your-test-key"
   MEMORIES_V1_API_KEY="your-v1-test-key"  # Optional
   ```

4. **Verify installation**
   ```bash
   # Run health check
   vi health-check
   
   # Run tests
   pytest tests/
   
   # Check code style
   black --check video_intelligence_suite/
   flake8 video_intelligence_suite/
   mypy video_intelligence_suite/
   ```

## 📝 How to Contribute

### Types of Contributions

We welcome several types of contributions:

#### 🐛 **Bug Reports**
- Use the bug report template
- Include clear reproduction steps
- Provide system information
- Include relevant logs/screenshots

#### ✨ **Feature Requests**
- Use the feature request template
- Explain the use case and benefit
- Provide examples if possible
- Consider implementation approach

#### 🔧 **Code Contributions**
- Bug fixes
- New features
- Performance improvements
- Documentation improvements

#### 📚 **Documentation**
- API documentation
- Tutorials and examples
- Use case guides
- Troubleshooting guides

#### 🎨 **Examples and Templates**
- Real-world usage examples
- Integration templates
- Best practice guides

### Contribution Workflow

1. **Check existing issues**
   - Search for existing issues or discussions
   - Comment on relevant issues to avoid duplicate work

2. **Create an issue** (for significant changes)
   - Describe what you want to implement
   - Get feedback from maintainers
   - Agree on approach before coding

3. **Create a branch**
   ```bash
   # Create feature branch
   git checkout -b feature/your-feature-name
   
   # Or bug fix branch
   git checkout -b fix/issue-number-description
   ```

4. **Make your changes**
   - Write clean, readable code
   - Follow existing code style
   - Add tests for new functionality
   - Update documentation

5. **Test your changes**
   ```bash
   # Run all tests
   pytest tests/
   
   # Test specific functionality
   pytest tests/test_marketing.py -v
   
   # Check code style
   black video_intelligence_suite/
   flake8 video_intelligence_suite/
   mypy video_intelligence_suite/
   
   # Test CLI commands
   vi health-check
   vi analyze https://example-video-url.com --dry-run
   ```

6. **Commit your changes**
   ```bash
   # Stage your changes
   git add .
   
   # Commit with descriptive message
   git commit -m "feat: add creator performance comparison feature
   
   - Add compare_creators method to MarketingIntelligence
   - Include engagement rate and growth metrics
   - Add CLI command for creator comparison
   - Closes #123"
   ```

7. **Submit a pull request**
   - Use the pull request template
   - Reference related issues
   - Provide clear description of changes
   - Include screenshots/examples if relevant

## 🎯 Development Guidelines

### Code Style

We use the following tools for code quality:

- **Black**: Code formatting
- **Flake8**: Linting
- **MyPy**: Type checking
- **Pytest**: Testing

#### Formatting
```bash
# Format all code
black video_intelligence_suite/

# Check formatting
black --check video_intelligence_suite/
```

#### Linting
```bash
# Run linter
flake8 video_intelligence_suite/

# Configuration in setup.cfg
```

#### Type Hints
```python
# Use type hints for all functions
from typing import Dict, List, Optional

async def analyze_video(self, url: str, options: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze video with proper type hints."""
    pass
```

### Testing Guidelines

#### Test Structure
```bash
tests/
├── conftest.py              # Test configuration and fixtures
├── test_core.py             # Core functionality tests
├── test_marketing.py        # Marketing intelligence tests
├── test_media.py            # Media intelligence tests
├── test_content.py          # Content creator tools tests
├── test_workflows.py        # Workflow tests
├── test_cli.py              # CLI tests
└── integration/
    ├── test_api_integration.py    # Real API tests
    └── test_end_to_end.py         # End-to-end workflows
```

#### Writing Tests
```python
import pytest
from video_intelligence_suite import MarketingIntelligence

@pytest.mark.asyncio
async def test_creator_search():
    """Test creator search functionality."""
    marketing = MarketingIntelligence(api_key="test-key")
    
    # Mock API response
    with patch('aiohttp.ClientSession.post') as mock_post:
        mock_post.return_value.__aenter__.return_value.json.return_value = {
            "creators": [{"handle": "test_creator", "followers": 100000}]
        }
        
        result = await marketing.search_creators_by_niche("test", "tiktok")
        
        assert "creators" in result
        assert len(result["creators"]) > 0
```

#### Running Tests
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_marketing.py

# Run with coverage
pytest --cov=video_intelligence_suite

# Run integration tests (requires API keys)
pytest tests/integration/ --api-keys
```

### Documentation Standards

#### Code Documentation
```python
class MarketingIntelligence:
    """Marketing-focused video intelligence tools.
    
    Provides functionality for influencer discovery, creator screening,
    and campaign planning using the Memories.ai V2 API.
    
    Attributes:
        api_key: Memories.ai V2 API key
        base_url: API base URL
        
    Example:
        >>> marketing = MarketingIntelligence(api_key="sk-mavi-xxx")
        >>> creators = await marketing.search_creators_by_niche("fitness", "tiktok")
        >>> print(f"Found {len(creators['creators'])} creators")
    """
    
    async def search_creators_by_niche(self, niche: str, platform: str) -> Dict[str, Any]:
        """Search for creators in a specific niche.
        
        Args:
            niche: Content niche to search for (e.g., "fitness", "beauty")
            platform: Social media platform ("tiktok", "instagram", "youtube")
            
        Returns:
            Dictionary containing:
                - creators: List of creator profiles
                - total_found: Total number of creators found
                - search_params: Parameters used for search
                
        Raises:
            VideoIntelligenceError: If API request fails or invalid parameters
            
        Example:
            >>> creators = await marketing.search_creators_by_niche("fitness", "tiktok")
            >>> for creator in creators["creators"]:
            ...     print(f"@{creator['handle']}: {creator['followers']} followers")
        """
```

#### README Updates
When adding new features, update:
- Feature list in README.md
- Usage examples
- CLI command documentation
- Installation instructions if needed

### API Integration Guidelines

#### Error Handling
```python
async def api_request(self, endpoint: str, data: Dict) -> Dict:
    """Make API request with proper error handling."""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.base_url}/{endpoint}", json=data) as response:
                if response.status == 429:
                    # Handle rate limiting
                    retry_after = int(response.headers.get('Retry-After', 60))
                    await asyncio.sleep(retry_after)
                    return await self.api_request(endpoint, data)
                
                response.raise_for_status()
                return await response.json()
                
    except aiohttp.ClientError as e:
        raise VideoIntelligenceError(f"API request failed: {e}")
```

#### Rate Limiting
- Respect API rate limits
- Implement exponential backoff
- Cache responses when appropriate
- Batch requests when possible

## 🏷️ Issue Labels

We use the following labels to organize issues:

### Type Labels
- `bug`: Something isn't working
- `enhancement`: New feature or request
- `documentation`: Improvements or additions to documentation
- `question`: Further information is requested

### Priority Labels
- `priority: high`: Critical issues that need immediate attention
- `priority: medium`: Important but not urgent
- `priority: low`: Nice to have improvements

### Area Labels
- `area: api`: API integration related
- `area: cli`: Command line interface
- `area: marketing`: Marketing intelligence features
- `area: media`: Media management features
- `area: content`: Content creation features
- `area: workflows`: Automated workflows

### Status Labels
- `status: needs-review`: Waiting for review
- `status: in-progress`: Currently being worked on
- `status: blocked`: Waiting for something else
- `status: help-wanted`: Good for new contributors

## 🎉 Recognition

Contributors will be recognized in several ways:

### Contributor Credits
- Listed in README.md contributors section
- Mentioned in release notes for significant contributions
- GitHub contributor stats and badges

### Special Recognition
- **Top Contributors**: Monthly shoutouts in community channels
- **First-time Contributors**: Special welcome and support
- **Expert Contributors**: Invited to review and mentor others

### Swag and Rewards
- Stickers and swag for significant contributions
- Early access to new features
- Recognition in conference talks and blog posts

## 📞 Getting Help

If you need help with contributing:

### Communication Channels
- **GitHub Discussions**: For general questions and ideas
- **Discord**: Real-time chat and support (#video-intelligence channel)
- **Email**: Direct contact for sensitive issues (contributors@video-intelligence-suite.com)

### Mentorship
- New contributors are paired with experienced mentors
- Regular office hours for questions and guidance
- Code review feedback focused on learning

### Resources
- [Python Development Guide](docs/python-development.md)
- [API Integration Guide](docs/api-integration.md)
- [Testing Best Practices](docs/testing-guide.md)
- [OpenClaw Skill Development](https://docs.openclaw.io/skills/)

## 📜 Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code. Please report unacceptable behavior to conduct@video-intelligence-suite.com.

## 📄 License

By contributing to Video Intelligence Suite, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Video Intelligence Suite! Together, we're building the future of AI-powered video intelligence for the OpenClaw community. 🚀