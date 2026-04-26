"""
Video Intelligence Suite for OpenClaw

Complete video intelligence solution for marketers, media companies, and content creators.
Supports both V1 (video library) and V2 (social analytics) APIs from Memories.ai.
"""

from .core import VideoIntelligence, VideoIntelligenceError
from .marketing import MarketingIntelligence
from .media import MediaIntelligence  
from .content import ContentCreatorTools
from .workflows import VideoWorkflows

__version__ = "1.0.0"
__author__ = "Shawn Shen <shawn.shen@memories.ai>"
__license__ = "MIT"

# OpenClaw Skill Entry Point
class VideoIntelligenceSkill:
    """OpenClaw skill entry point for video intelligence suite."""
    
    name = "video-intelligence-suite"
    description = "Comprehensive video analysis and intelligence platform"
    version = __version__
    
    def __init__(self):
        self.video_intelligence = VideoIntelligence()
        self.marketing = MarketingIntelligence()
        self.media = MediaIntelligence()
        self.content = ContentCreatorTools()
        self.workflows = VideoWorkflows()
    
    async def execute(self, command: str, args: dict = None) -> dict:
        """Execute video intelligence commands."""
        if args is None:
            args = {}
        
        try:
            if command.startswith("analyze"):
                url = args.get("url")
                if url:
                    return await self.video_intelligence.analyze_social_video(url)
                else:
                    raise ValueError("URL required for video analysis")
            
            elif command.startswith("chat-video"):
                url = args.get("url")
                question = args.get("question")
                if url and question:
                    return await self.video_intelligence.chat_with_video(url, question)
                else:
                    raise ValueError("URL and question required for video chat")
            
            elif command.startswith("summarize"):
                url = args.get("url")
                if url:
                    analysis = await self.video_intelligence.analyze_social_video(url)
                    # Extract summary from analysis
                    return {"summary": self._extract_summary(analysis)}
                else:
                    raise ValueError("URL required for video summary")
            
            elif command.startswith("influencer-discovery"):
                return await self.workflows.influencer_discovery_workflow(args)
            
            elif command.startswith("creator-search"):
                niche = args.get("niche")
                platform = args.get("platform", "tiktok")
                return await self.marketing.search_creators_by_niche(niche, platform)
            
            elif command.startswith("screen-influencer"):
                username = args.get("username")
                platform = args.get("platform", "tiktok")
                return await self.marketing.screen_influencer(username, platform)
            
            elif command.startswith("upload-video"):
                file_path = args.get("file_path")
                return await self.media.upload_and_index_video(file_path=file_path)
            
            elif command.startswith("search-library"):
                query = args.get("query")
                return await self.media.search_video_library(query)
            
            elif command.startswith("analyze-performance"):
                platforms = args.get("platforms", ["tiktok"])
                username = args.get("username")
                return await self.content.analyze_creator_performance(platforms, username)
            
            elif command.startswith("generate-script"):
                topic = args.get("topic")
                platform = args.get("platform", "tiktok")
                return await self.content.generate_video_script(topic, platform)
            
            elif command.startswith("trend-analysis"):
                niche = args.get("niche")
                platform = args.get("platform", "tiktok")
                return await self.content.analyze_niche_trends(niche, platform)
            
            else:
                raise ValueError(f"Unknown command: {command}")
        
        except Exception as e:
            return {"error": str(e), "command": command, "args": args}
    
    def _extract_summary(self, analysis: dict) -> str:
        """Extract a summary from video analysis."""
        # Try to get transcript summary
        if "transcript" in analysis and "data" in analysis["transcript"]:
            transcript_data = analysis["transcript"]["data"]
            if "summary" in transcript_data:
                return transcript_data["summary"]
            elif "transcript" in transcript_data:
                # Generate simple summary from transcript
                segments = transcript_data["transcript"]
                full_text = " ".join([seg.get("text", "") for seg in segments])
                # Simple extractive summary
                sentences = full_text.split(". ")
                if len(sentences) <= 3:
                    return full_text
                # Take first, middle, and last sentence
                return ". ".join([sentences[0], sentences[len(sentences)//2], sentences[-1]]) + "."
        
        # Fallback to content analysis
        content_analysis = analysis.get("content_analysis", {})
        topics = content_analysis.get("topics", [])
        sentiment = content_analysis.get("sentiment", "neutral")
        
        if topics:
            return f"This {sentiment} video covers: {', '.join(topics)}."
        else:
            return "Video analysis completed successfully."

__all__ = [
    "VideoIntelligence",
    "VideoIntelligenceError",
    "MarketingIntelligence", 
    "MediaIntelligence",
    "ContentCreatorTools",
    "VideoWorkflows",
    "VideoIntelligenceSkill"
]

# Quick start instances
def get_video_intelligence(api_key=None, v1_api_key=None):
    """Get configured VideoIntelligence instance."""
    return VideoIntelligence(api_key=api_key, v1_api_key=v1_api_key)

def get_marketing_intelligence(api_key=None):
    """Get configured MarketingIntelligence instance for V2 features."""
    return MarketingIntelligence(api_key=api_key)

def get_media_intelligence(api_key=None, v1_api_key=None):
    """Get configured MediaIntelligence instance for V1 + V2 features.""" 
    return MediaIntelligence(api_key=api_key, v1_api_key=v1_api_key)

def get_content_creator_tools(api_key=None):
    """Get configured ContentCreatorTools instance for V2 features."""
    return ContentCreatorTools(api_key=api_key)

def get_workflows(api_key=None, v1_api_key=None):
    """Get configured VideoWorkflows instance for automated workflows."""
    return VideoWorkflows(api_key=api_key, v1_api_key=v1_api_key)