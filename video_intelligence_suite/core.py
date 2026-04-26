"""
Core Video Intelligence implementation supporting both V1 and V2 APIs.
"""

import os
import asyncio
import time
from typing import Dict, List, Optional, Any, Union
from urllib.parse import urlparse
import aiohttp
import json

class VideoIntelligenceError(Exception):
    """Base exception for video intelligence operations."""
    pass

class APIError(VideoIntelligenceError):
    """API request failed."""
    def __init__(self, message: str, status_code: int = None):
        super().__init__(message)
        self.status_code = status_code

class ConfigurationError(VideoIntelligenceError):
    """Configuration error."""
    pass

class VideoIntelligence:
    """
    Core video intelligence class supporting both V1 and V2 APIs.
    
    V1: Video library management (upload, search, chat)
    V2: Social media analysis (transcripts, creator screening, trends)
    """
    
    def __init__(self, api_key: str = None, v1_api_key: str = None):
        """
        Initialize VideoIntelligence.
        
        Args:
            api_key: V2 API key for social media analysis
            v1_api_key: V1 API key for video library features
        """
        # V2 API configuration (social media analysis)
        self.api_key = api_key or os.getenv("MEMORIES_API_KEY")
        self.base_url_v2 = "https://mavi-backend.memories.ai/serve/api/v2"
        
        # V1 API configuration (video library)
        self.v1_api_key = v1_api_key or os.getenv("MEMORIES_V1_API_KEY")
        self.base_url_v1 = "https://api.memories.ai/serve/api/v1"
        
        self._session: Optional[aiohttp.ClientSession] = None
        
        # Platform mapping
        self.platforms = {
            "youtube": ["youtube.com", "youtu.be"],
            "tiktok": ["tiktok.com"],
            "instagram": ["instagram.com"], 
            "twitter": ["twitter.com", "x.com"]
        }
    
    def _get_headers(self, api_version: str = "v2") -> Dict[str, str]:
        """Get appropriate headers for API version."""
        if api_version == "v2":
            if not self.api_key:
                raise ConfigurationError("V2 API key required. Set MEMORIES_API_KEY.")
            return {
                "Authorization": self.api_key,
                "Content-Type": "application/json"
            }
        elif api_version == "v1":
            if not self.v1_api_key:
                raise ConfigurationError("V1 API key required. Set MEMORIES_V1_API_KEY.")
            return {
                "Authorization": f"Bearer {self.v1_api_key}",
                "Content-Type": "application/json"
            }
        else:
            raise ValueError(f"Unknown API version: {api_version}")
    
    def detect_platform(self, url: str) -> str:
        """Auto-detect video platform from URL."""
        try:
            domain = urlparse(url).netloc.lower()
            for platform, domains in self.platforms.items():
                if any(d in domain for d in domains):
                    return platform
            return "direct"
        except Exception:
            return "unknown"

    async def _get_session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession(
                headers={"User-Agent": "OpenClaw-Video-Intelligence-Suite/1.0"}
            )
        return self._session

    async def close(self) -> None:
        """Close the underlying HTTP session."""
        if self._session and not self._session.closed:
            await self._session.close()

    async def _make_request(self, method: str, endpoint: str, data: Dict = None,
                            api_version: str = "v2", timeout: int = 300) -> Dict:
        """Make API request with appropriate configuration."""
        base_url = self.base_url_v2 if api_version == "v2" else self.base_url_v1
        url = f"{base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        headers = self._get_headers(api_version)
        session = await self._get_session()
        timeout_obj = aiohttp.ClientTimeout(total=timeout)

        try:
            if method.upper() == "POST":
                ctx = session.post(url, json=data, headers=headers, timeout=timeout_obj)
            elif method.upper() == "GET":
                ctx = session.get(url, headers=headers, timeout=timeout_obj)
            else:
                raise ValueError(f"Unsupported method: {method}")

            async with ctx as response:
                if response.status == 429:
                    raise APIError("Rate limit exceeded. Please wait before retrying.", 429)

                if not response.ok:
                    error_msg = f"API request failed: {response.status}"
                    try:
                        error_data = await response.json()
                        if "message" in error_data:
                            error_msg += f" - {error_data['message']}"
                    except (ValueError, aiohttp.ContentTypeError):
                        pass
                    raise APIError(error_msg, response.status)

                return await response.json()

        except asyncio.TimeoutError:
            raise APIError("Request timeout. Video may be too long or API is slow.")
        except aiohttp.ClientError as e:
            raise APIError(f"Request failed: {str(e)}")
    
    # V2 API Methods (Social Media Analysis)
    
    async def analyze_social_video(self, url: str, analysis_type: str = "full", 
                                 include_metrics: bool = True) -> Dict:
        """
        Comprehensive analysis of social media videos using V2 API.
        
        Args:
            url: Video URL (TikTok, Instagram, YouTube, Twitter)
            analysis_type: "transcript", "metadata", "full", "performance"
            include_metrics: Include performance metrics if available
            
        Returns:
            Comprehensive video analysis
        """
        platform = self.detect_platform(url)
        if platform not in self.platforms:
            raise VideoIntelligenceError(f"Platform {platform} not supported for social analysis")
        
        result = {
            "url": url,
            "platform": platform,
            "analysis_type": analysis_type
        }
        
        try:
            if analysis_type in ["transcript", "full"]:
                # Get transcript
                transcript_endpoint = f"{platform}/video/transcript"
                transcript_data = await self._make_request(
                    "POST", transcript_endpoint, 
                    {"video_url": url, "channel": "rapid"}
                )
                result["transcript"] = transcript_data
            
            if analysis_type in ["metadata", "full"]:
                # Get metadata
                metadata_endpoint = f"{platform}/video/metadata"
                metadata_data = await self._make_request(
                    "POST", metadata_endpoint,
                    {"video_url": url, "channel": "rapid"}
                )
                result["metadata"] = metadata_data
            
            if analysis_type in ["performance", "full"] and include_metrics:
                # Get MAI analysis for deeper insights
                try:
                    mai_endpoint = f"{platform}/video/mai/transcript"
                    mai_data = await self._make_request(
                        "POST", mai_endpoint,
                        {"video_url": url}
                    )
                    result["mai_analysis"] = mai_data
                except APIError:
                    pass
            
            # Add content analysis
            if "transcript" in result:
                result["content_analysis"] = self._analyze_content(result["transcript"])
            
            result["status"] = "completed"
            
        except Exception as e:
            result["status"] = "failed"
            result["error"] = str(e)
        
        return result
    
    def _analyze_content(self, transcript_data: Dict) -> Dict:
        """Basic content analysis from transcript."""
        if not transcript_data or "data" not in transcript_data:
            return {}
        
        transcript = transcript_data["data"].get("transcript", [])
        if not transcript:
            return {}
        
        # Extract text
        text = " ".join([seg.get("text", "") for seg in transcript])
        
        # Simple analysis (in production, use more sophisticated NLP)
        analysis = {
            "word_count": len(text.split()),
            "estimated_reading_time": len(text.split()) / 200,  # words per minute
            "topics": self._extract_topics(text),
            "sentiment": self._analyze_sentiment(text),
            "language": transcript_data["data"].get("language", "unknown")
        }
        
        return analysis
    
    def _extract_topics(self, text: str) -> List[str]:
        """Simple topic extraction."""
        # Common topic keywords (in production, use proper NLP)
        topic_keywords = {
            "business": ["business", "startup", "entrepreneur", "company", "revenue"],
            "technology": ["tech", "AI", "software", "app", "digital", "innovation"],
            "education": ["learn", "tutorial", "guide", "how to", "tips", "course"],
            "lifestyle": ["life", "daily", "routine", "habits", "wellness", "health"],
            "entertainment": ["funny", "comedy", "music", "dance", "movie", "show"],
            "fitness": ["workout", "exercise", "gym", "fitness", "health", "diet"],
            "travel": ["travel", "trip", "vacation", "explore", "destination"],
            "food": ["food", "recipe", "cooking", "restaurant", "meal", "delicious"],
            "fashion": ["fashion", "style", "outfit", "clothing", "brand", "trend"],
            "beauty": ["makeup", "skincare", "beauty", "cosmetics", "hair"]
        }
        
        text_lower = text.lower()
        detected_topics = []
        
        for topic, keywords in topic_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                detected_topics.append(topic)
        
        return detected_topics[:5]  # Return top 5 topics
    
    def _analyze_sentiment(self, text: str) -> str:
        """Simple sentiment analysis."""
        positive_words = ["great", "amazing", "awesome", "love", "best", "excellent", "good", "happy", "wonderful"]
        negative_words = ["bad", "terrible", "hate", "worst", "awful", "disappointing", "sad", "angry"]
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            return "positive"
        elif negative_count > positive_count:
            return "negative"
        else:
            return "neutral"
    
    async def get_transcript(self, url: str, language: str = "auto", 
                           text_only: bool = False) -> Dict:
        """Get video transcript using V2 API."""
        platform = self.detect_platform(url)
        endpoint = f"{platform}/video/transcript"
        
        data = {"video_url": url, "channel": "rapid"}
        if language != "auto":
            data["language"] = language
        
        result = await self._make_request("POST", endpoint, data)
        
        if text_only and "data" in result and "transcript" in result["data"]:
            segments = result["data"]["transcript"]
            text = " ".join([seg.get("text", "") for seg in segments])
            result["text"] = text
        
        return result
    
    async def get_metadata(self, url: str) -> Dict:
        """Get video metadata using V2 API."""
        platform = self.detect_platform(url)
        endpoint = f"{platform}/video/metadata"
        
        return await self._make_request("POST", endpoint, {"video_url": url, "channel": "rapid"})
    
    # V1 API Methods (Video Library Management)
    
    async def upload_video(self, file_path: str = None, url: str = None, 
                          title: str = None, description: str = None, 
                          tags: List[str] = None) -> Dict:
        """
        Upload video to library using V1 API.
        
        Args:
            file_path: Local file path to upload
            url: URL of video to upload
            title: Video title
            description: Video description
            tags: List of tags
            
        Returns:
            Upload result with media_id
        """
        if not file_path and not url:
            raise ValueError("Either file_path or url must be provided")
        
        data = {}
        if url:
            data["url"] = url
        if title:
            data["title"] = title
        if description:
            data["description"] = description
        if tags:
            data["tags"] = tags
        
        if file_path:
            # For file uploads, we'd need to handle multipart form data
            # This is a simplified version
            data["file_path"] = file_path
        
        return await self._make_request("POST", "upload", data, api_version="v1")
    
    async def search_videos(self, query: str, limit: int = 10, 
                          filters: Dict = None) -> Dict:
        """Search video library using V1 API."""
        data = {
            "query": query,
            "limit": limit
        }
        if filters:
            data.update(filters)
        
        return await self._make_request("POST", "search", data, api_version="v1")
    
    async def chat_with_video(self, media_id: str, question: str) -> Dict:
        """Chat with specific video using V1 API."""
        data = {
            "media_id": media_id,
            "question": question
        }
        
        return await self._make_request("POST", "chat", data, api_version="v1")
    
    async def video_qa(self, media_id: str, questions: List[str]) -> Dict:
        """Ask multiple questions about a video."""
        results = {}
        for question in questions:
            try:
                response = await self.chat_with_video(media_id, question)
                results[question] = response.get("answer", "No answer available")
            except Exception as e:
                results[question] = f"Error: {str(e)}"
        
        return results
    
    # Utility Methods
    
    async def batch_analyze(self, urls: List[str], analysis_type: str = "transcript",
                          max_concurrent: int = 3) -> List[Dict]:
        """Process multiple videos in batch."""
        async def analyze_single(url):
            try:
                return await self.analyze_social_video(url, analysis_type)
            except Exception as e:
                return {"url": url, "error": str(e), "status": "failed"}
        
        # Process in batches to respect rate limits
        results = []
        for i in range(0, len(urls), max_concurrent):
            batch = urls[i:i + max_concurrent]
            batch_tasks = [analyze_single(url) for url in batch]
            batch_results = await asyncio.gather(*batch_tasks, return_exceptions=True)
            
            for result in batch_results:
                if isinstance(result, Exception):
                    results.append({"error": str(result), "status": "failed"})
                else:
                    results.append(result)
            
            # Small delay between batches to respect rate limits
            if i + max_concurrent < len(urls):
                await asyncio.sleep(2)
        
        return results
    
    def get_supported_platforms(self) -> List[str]:
        """Get list of supported platforms."""
        return list(self.platforms.keys())
    
    def validate_api_config(self) -> Dict[str, bool]:
        """Check which API features are available."""
        return {
            "v2_social_analysis": bool(self.api_key),
            "v1_video_library": bool(self.v1_api_key),
            "platform_support": self.get_supported_platforms()
        }