"""
Marketing Intelligence module for influencer screening, competitor analysis, and content ideation.
Primarily uses V2 API for social media analysis.
"""

import asyncio
from typing import Dict, List, Optional, Any
from .core import VideoIntelligence, VideoIntelligenceError

class MarketingIntelligence(VideoIntelligence):
    """
    Marketing-focused video intelligence tools.
    Specializes in creator screening, competitor analysis, and content ideation.
    """
    
    def __init__(self, api_key: str = None):
        """Initialize marketing intelligence tools."""
        super().__init__(api_key=api_key)
        
        # Marketing-specific configuration
        self.creator_analysis_depth = 20  # Number of recent videos to analyze
        self.competitor_monitoring_days = 30
    
    async def screen_creator(self, handle: str, platform: str = "auto", 
                           analysis_depth: int = None) -> Dict:
        """
        Comprehensive influencer/creator screening and analysis.
        
        Args:
            handle: Creator handle/username (with or without @)
            platform: Platform to analyze ("auto", "tiktok", "instagram", "youtube")
            analysis_depth: Number of recent videos to analyze
            
        Returns:
            Comprehensive creator analysis including profile, metrics, content analysis
        """
        if analysis_depth is None:
            analysis_depth = self.creator_analysis_depth
        
        # Clean handle
        handle = handle.lstrip('@')
        
        # Get creator profile and recent videos
        profile_data = await self._get_creator_profile(handle, platform)
        recent_videos = await self._get_creator_recent_videos(handle, platform, analysis_depth)
        
        # Analyze content themes and quality
        content_analysis = await self._analyze_creator_content(recent_videos)
        
        # Calculate metrics and scores
        metrics = await self._calculate_creator_metrics(profile_data, recent_videos)
        
        # Brand safety assessment
        brand_safety = await self._assess_brand_safety(recent_videos, content_analysis)
        
        # Collaboration potential
        collaboration_potential = await self._assess_collaboration_potential(
            profile_data, metrics, content_analysis
        )
        
        return {
            "handle": handle,
            "platform": platform,
            "analysis_date": self._get_current_timestamp(),
            "profile": profile_data,
            "metrics": metrics,
            "content_analysis": content_analysis,
            "brand_safety": brand_safety,
            "collaboration_potential": collaboration_potential,
            "recent_videos": recent_videos[:5],  # Include top 5 for reference
            "analysis_depth": analysis_depth
        }
    
    async def _get_creator_profile(self, handle: str, platform: str) -> Dict:
        """Get creator profile information."""
        # In a real implementation, this would fetch profile data
        # For now, return simulated data structure
        return {
            "name": f"Creator {handle}",
            "handle": handle,
            "platform": platform,
            "followers": 100000,  # Would fetch real data
            "following": 500,
            "verified": False,
            "bio": "Content creator focused on lifestyle and productivity",
            "location": "United States",
            "join_date": "2022-01-15",
            "profile_image": f"https://example.com/profiles/{handle}.jpg"
        }
    
    async def _get_creator_recent_videos(self, handle: str, platform: str, 
                                       count: int) -> List[Dict]:
        """Get recent videos from creator."""
        # Simulate fetching recent video URLs
        video_urls = [
            f"https://{platform}.com/@{handle}/video/{i}"
            for i in range(1, min(count + 1, 21))
        ]
        
        # Analyze each video
        analyzed_videos = []
        for url in video_urls:
            try:
                analysis = await self.analyze_social_video(url, analysis_type="full")
                analyzed_videos.append(analysis)
                
                # Small delay to respect rate limits
                await asyncio.sleep(0.5)
                
            except Exception as e:
                print(f"Error analyzing video {url}: {e}")
                continue
        
        return analyzed_videos
    
    async def _analyze_creator_content(self, videos: List[Dict]) -> Dict:
        """Analyze creator's content themes, quality, and consistency."""
        if not videos:
            return {"error": "No videos to analyze"}
        
        # Aggregate topics
        all_topics = []
        sentiment_scores = []
        content_quality_scores = []
        
        for video in videos:
            if "content_analysis" in video:
                analysis = video["content_analysis"]
                all_topics.extend(analysis.get("topics", []))
                
                # Simple quality scoring based on engagement and content
                quality_score = self._calculate_content_quality_score(video)
                content_quality_scores.append(quality_score)
                
                sentiment = analysis.get("sentiment", "neutral")
                sentiment_scores.append(sentiment)
        
        # Calculate topic frequency
        from collections import Counter
        topic_frequency = Counter(all_topics)
        
        # Calculate average quality
        avg_quality = sum(content_quality_scores) / len(content_quality_scores) if content_quality_scores else 0
        
        # Sentiment distribution
        sentiment_dist = Counter(sentiment_scores)
        
        return {
            "primary_topics": [topic for topic, count in topic_frequency.most_common(5)],
            "topic_frequency": dict(topic_frequency),
            "content_quality_score": round(avg_quality, 1),
            "sentiment_distribution": dict(sentiment_dist),
            "posting_consistency": self._calculate_posting_consistency(videos),
            "content_variety": len(set(all_topics)) / len(all_topics) if all_topics else 0,
            "authenticity_score": self._calculate_authenticity_score(videos)
        }
    
    def _calculate_content_quality_score(self, video: Dict) -> float:
        """Calculate content quality score for a video."""
        score = 5.0  # Base score
        
        # Adjust based on content analysis
        if "content_analysis" in video:
            analysis = video["content_analysis"]
            
            # Bonus for educational content
            if "education" in analysis.get("topics", []):
                score += 1.0
            
            # Bonus for positive sentiment
            if analysis.get("sentiment") == "positive":
                score += 0.5
            
            # Bonus for good word count (not too short, not too long)
            word_count = analysis.get("word_count", 0)
            if 50 <= word_count <= 200:
                score += 0.5
        
        # Simulate engagement-based scoring
        # In real implementation, use actual engagement metrics
        score += 2.0  # Simulated engagement bonus
        
        return min(score, 10.0)  # Cap at 10
    
    def _calculate_posting_consistency(self, videos: List[Dict]) -> str:
        """Calculate how consistently the creator posts."""
        if len(videos) < 5:
            return "insufficient_data"
        
        # Simulate consistency analysis
        # In real implementation, analyze upload dates
        video_count = len(videos)
        
        if video_count >= 15:
            return "very_consistent"
        elif video_count >= 10:
            return "consistent" 
        elif video_count >= 5:
            return "moderate"
        else:
            return "inconsistent"
    
    def _calculate_authenticity_score(self, videos: List[Dict]) -> float:
        """Calculate authenticity score based on content patterns."""
        # Simplified authenticity scoring
        # In real implementation, use more sophisticated analysis
        
        score = 8.0  # Base authenticity score
        
        # Look for variety in topics
        all_topics = []
        for video in videos:
            if "content_analysis" in video:
                all_topics.extend(video["content_analysis"].get("topics", []))
        
        unique_topics = len(set(all_topics))
        if unique_topics > 5:
            score += 1.0  # Bonus for topic variety
        
        return min(score, 10.0)
    
    async def _calculate_creator_metrics(self, profile: Dict, videos: List[Dict]) -> Dict:
        """Calculate key performance metrics for the creator."""
        if not videos:
            return {"error": "No videos to analyze"}
        
        # Simulate metric calculations
        # In real implementation, calculate from actual engagement data
        
        total_views = len(videos) * 50000  # Simulated
        avg_views = total_views / len(videos)
        engagement_rate = 0.078  # 7.8% - typical good engagement
        
        return {
            "total_views": total_views,
            "avg_views": avg_views,
            "engagement_rate": engagement_rate,
            "videos_analyzed": len(videos),
            "posting_frequency": self._estimate_posting_frequency(videos),
            "best_performing_topics": self._get_best_performing_topics(videos),
            "growth_trend": "stable",  # Simulated
            "audience_retention": 0.65  # Simulated
        }
    
    def _estimate_posting_frequency(self, videos: List[Dict]) -> str:
        """Estimate how often creator posts."""
        video_count = len(videos)
        
        # Simulate frequency calculation based on video count in analysis period
        if video_count >= 20:
            return "daily"
        elif video_count >= 10:
            return "every_few_days"
        elif video_count >= 5:
            return "weekly"
        else:
            return "infrequent"
    
    def _get_best_performing_topics(self, videos: List[Dict]) -> List[str]:
        """Identify topics that perform best for this creator."""
        # Simplified - in real implementation, correlate topics with engagement
        topic_performance = {}
        
        for video in videos:
            if "content_analysis" in video:
                topics = video["content_analysis"].get("topics", [])
                # Simulate performance scoring
                video_score = self._calculate_content_quality_score(video)
                
                for topic in topics:
                    if topic not in topic_performance:
                        topic_performance[topic] = []
                    topic_performance[topic].append(video_score)
        
        # Calculate average performance per topic
        avg_performance = {}
        for topic, scores in topic_performance.items():
            avg_performance[topic] = sum(scores) / len(scores)
        
        # Return top performing topics
        return sorted(avg_performance.keys(), key=avg_performance.get, reverse=True)[:3]
    
    async def _assess_brand_safety(self, videos: List[Dict], content_analysis: Dict) -> Dict:
        """Assess brand safety for collaboration."""
        # Simplified brand safety assessment
        safety_score = 9.0  # Base safe score
        risk_factors = []
        
        # Check sentiment distribution
        sentiment_dist = content_analysis.get("sentiment_distribution", {})
        if sentiment_dist.get("negative", 0) > sentiment_dist.get("positive", 0):
            safety_score -= 1.0
            risk_factors.append("predominantly_negative_sentiment")
        
        # Check for controversial topics (simplified)
        topics = content_analysis.get("primary_topics", [])
        controversial_topics = ["politics", "controversy", "drama"]
        if any(topic in topics for topic in controversial_topics):
            safety_score -= 2.0
            risk_factors.append("controversial_content")
        
        # Determine rating
        if safety_score >= 8.0:
            rating = "safe"
        elif safety_score >= 6.0:
            rating = "moderate_risk"
        else:
            rating = "high_risk"
        
        return {
            "rating": rating,
            "safety_score": max(safety_score, 1.0),
            "risk_factors": risk_factors,
            "content_appropriateness": "family_friendly",
            "previous_controversies": [],  # Would check historical data
            "brand_alignment_score": 8.5
        }
    
    async def _assess_collaboration_potential(self, profile: Dict, metrics: Dict, 
                                           content_analysis: Dict) -> Dict:
        """Assess potential for brand collaboration."""
        # Base collaboration score
        collab_score = 7.0
        
        # Adjust based on metrics
        engagement_rate = metrics.get("engagement_rate", 0)
        if engagement_rate > 0.05:  # >5% engagement is good
            collab_score += 1.0
        
        # Adjust based on content quality
        quality_score = content_analysis.get("content_quality_score", 5)
        if quality_score > 7:
            collab_score += 1.0
        
        # Estimate collaboration rate
        followers = profile.get("followers", 0)
        if followers < 10000:
            rate_range = "$100-500"
        elif followers < 100000:
            rate_range = "$500-2000"
        elif followers < 500000:
            rate_range = "$2000-8000"
        else:
            rate_range = "$8000+"
        
        return {
            "collaboration_score": min(collab_score, 10.0),
            "estimated_rate": rate_range,
            "best_content_types": self._suggest_content_types(content_analysis),
            "collaboration_style": self._suggest_collaboration_style(profile, content_analysis),
            "response_likelihood": "high" if collab_score > 7 else "medium",
            "negotiation_points": self._suggest_negotiation_points(profile, metrics)
        }
    
    def _suggest_content_types(self, content_analysis: Dict) -> List[str]:
        """Suggest best content types for collaboration."""
        topics = content_analysis.get("primary_topics", [])
        
        suggestions = []
        if "lifestyle" in topics:
            suggestions.extend(["product_placement", "day_in_life"])
        if "education" in topics:
            suggestions.extend(["tutorial", "product_review"])
        if "entertainment" in topics:
            suggestions.extend(["creative_challenge", "brand_integration"])
        
        return suggestions if suggestions else ["product_review", "brand_mention"]
    
    def _suggest_collaboration_style(self, profile: Dict, content_analysis: Dict) -> str:
        """Suggest collaboration approach."""
        authenticity = content_analysis.get("authenticity_score", 5)
        
        if authenticity > 8:
            return "authentic_integration"
        elif authenticity > 6:
            return "natural_placement"
        else:
            return "clear_sponsorship"
    
    def _suggest_negotiation_points(self, profile: Dict, metrics: Dict) -> List[str]:
        """Suggest negotiation talking points."""
        points = []
        
        engagement_rate = metrics.get("engagement_rate", 0)
        if engagement_rate > 0.07:
            points.append("high_engagement_rate")
        
        if profile.get("verified"):
            points.append("verified_account")
        
        posting_freq = metrics.get("posting_frequency", "")
        if posting_freq in ["daily", "every_few_days"]:
            points.append("consistent_posting")
        
        return points if points else ["content_quality", "audience_fit"]
    
    async def analyze_competitors(self, competitors: List[str], 
                                timeframe: str = "last_30_days",
                                metrics: List[str] = None) -> List[Dict]:
        """
        Analyze competitor video strategies and performance.
        
        Args:
            competitors: List of competitor handles
            timeframe: Analysis timeframe
            metrics: Specific metrics to analyze
            
        Returns:
            Competitive intelligence report
        """
        if metrics is None:
            metrics = ["engagement", "content_themes", "posting_frequency"]
        
        competitor_analyses = []
        
        for competitor in competitors:
            try:
                analysis = await self.screen_creator(competitor)
                
                # Extract competitive insights
                competitive_insight = {
                    "handle": competitor,
                    "followers": analysis["profile"]["followers"],
                    "engagement_rate": analysis["metrics"]["engagement_rate"],
                    "posting_frequency": analysis["metrics"]["posting_frequency"],
                    "top_topics": analysis["content_analysis"]["primary_topics"],
                    "content_quality": analysis["content_analysis"]["content_quality_score"],
                    "brand_safety": analysis["brand_safety"]["rating"],
                    "collaboration_potential": analysis["collaboration_potential"]["collaboration_score"]
                }
                
                competitor_analyses.append(competitive_insight)
                
            except Exception as e:
                competitor_analyses.append({
                    "handle": competitor,
                    "error": str(e),
                    "status": "failed"
                })
        
        return competitor_analyses
    
    async def generate_content_ideas(self, industry: str, platform: str = "tiktok",
                                   count: int = 10, trend_alignment: bool = True) -> List[Dict]:
        """
        Generate content ideas based on industry trends and competitor analysis.
        
        Args:
            industry: Target industry (e.g., "fitness", "tech", "lifestyle")
            platform: Target platform
            count: Number of ideas to generate
            trend_alignment: Whether to align with current trends
            
        Returns:
            List of content ideas with optimization tips
        """
        # Industry-specific content templates
        industry_templates = {
            "fitness": [
                "morning routine for {target_audience}",
                "quick {exercise_type} workout",
                "healthy meal prep ideas",
                "fitness motivation tips",
                "workout equipment reviews"
            ],
            "tech": [
                "latest {tech_trend} explained",
                "productivity apps review", 
                "tech setup tour",
                "coding tutorial for beginners",
                "AI tools comparison"
            ],
            "lifestyle": [
                "day in my life as {profession}",
                "budget-friendly {category} tips",
                "morning/evening routines",
                "organization hacks",
                "self-care practices"
            ],
            "business": [
                "entrepreneur morning routine",
                "business growth strategies",
                "productivity tips for {role}",
                "success mindset content",
                "industry insights and trends"
            ]
        }
        
        templates = industry_templates.get(industry, industry_templates["lifestyle"])
        
        ideas = []
        for i in range(count):
            template = templates[i % len(templates)]
            
            idea = {
                "concept": template.format(
                    target_audience="young professionals",
                    exercise_type="HIIT",
                    tech_trend="AI automation",
                    profession="content creator",
                    category="home decor",
                    role="entrepreneurs"
                ),
                "platform": platform,
                "estimated_duration": self._estimate_content_duration(platform),
                "difficulty": "medium",
                "trend_score": 8.5 if trend_alignment else 6.0,
                "potential_views": self._estimate_potential_reach(platform),
                "hook_suggestions": self._generate_hook_suggestions(template, platform),
                "optimization_tips": self._generate_optimization_tips(platform),
                "best_posting_time": self._suggest_posting_time(platform),
                "hashtag_suggestions": self._generate_hashtags(industry, platform)
            }
            
            ideas.append(idea)
        
        return ideas
    
    def _estimate_content_duration(self, platform: str) -> str:
        """Estimate optimal content duration for platform."""
        durations = {
            "tiktok": "15-60 seconds",
            "instagram": "15-90 seconds", 
            "youtube": "60-300 seconds",
            "twitter": "30-60 seconds"
        }
        return durations.get(platform, "60 seconds")
    
    def _estimate_potential_reach(self, platform: str) -> str:
        """Estimate potential reach for content."""
        # Simplified reach estimation
        reach_estimates = {
            "tiktok": "10K-100K views",
            "instagram": "5K-50K views",
            "youtube": "1K-20K views", 
            "twitter": "500-10K views"
        }
        return reach_estimates.get(platform, "5K-25K views")
    
    def _generate_hook_suggestions(self, template: str, platform: str) -> List[str]:
        """Generate hook suggestions for content."""
        hooks = [
            "POV: You're trying to...",
            "This changed my life:",
            "Nobody talks about this:",
            "Here's what I wish I knew:",
            "The secret to..."
        ]
        
        if platform == "tiktok":
            hooks.extend([
                "Tell me you're a [profession] without telling me",
                "This trend but make it [industry]",
                "Rating [category] as a [profession]"
            ])
        
        return hooks[:3]
    
    def _generate_optimization_tips(self, platform: str) -> List[str]:
        """Generate platform-specific optimization tips."""
        general_tips = [
            "Use trending audio/music",
            "Include clear call-to-action", 
            "Post during peak hours",
            "Engage with comments quickly"
        ]
        
        platform_specific = {
            "tiktok": [
                "Use trending hashtags (but not too many)",
                "Hook viewers in first 3 seconds",
                "Keep text overlay readable",
                "End with engagement question"
            ],
            "instagram": [
                "Optimize for Reels algorithm",
                "Use relevant hashtags (5-10)",
                "Create shareable content",
                "Cross-post to Stories"
            ]
        }
        
        return general_tips + platform_specific.get(platform, [])
    
    def _suggest_posting_time(self, platform: str) -> str:
        """Suggest optimal posting times.""" 
        times = {
            "tiktok": "6-10 PM EST",
            "instagram": "11 AM-1 PM, 7-9 PM EST",
            "youtube": "2-4 PM EST", 
            "twitter": "12-3 PM EST"
        }
        return times.get(platform, "7-9 PM EST")
    
    def _generate_hashtags(self, industry: str, platform: str) -> List[str]:
        """Generate relevant hashtags for industry and platform."""
        industry_hashtags = {
            "fitness": ["#fitness", "#workout", "#health", "#motivation", "#fitlife"],
            "tech": ["#tech", "#innovation", "#productivity", "#AI", "#startup"],
            "lifestyle": ["#lifestyle", "#motivation", "#selfcare", "#mindset", "#growth"],
            "business": ["#entrepreneur", "#business", "#success", "#leadership", "#growth"]
        }
        
        platform_hashtags = {
            "tiktok": ["#fyp", "#foryou", "#viral", "#trending"],
            "instagram": ["#reels", "#explore", "#instagood", "#follow"],
            "youtube": ["#shorts", "#trending", "#subscribe"],
            "twitter": ["#thread", "#tips", "#share"]
        }
        
        hashtags = industry_hashtags.get(industry, industry_hashtags["lifestyle"])
        hashtags.extend(platform_hashtags.get(platform, []))
        
        return hashtags
    
    def _get_current_timestamp(self) -> str:
        """Get current timestamp for analysis records."""
        from datetime import datetime
        return datetime.now().isoformat()
    
    async def find_creators(self, niche: str, follower_range: str = "10k-100k",
                          engagement_min: float = 0.03, location: str = None,
                          limit: int = 20) -> List[Dict]:
        """
        Find creators in specific niche with given criteria.
        
        Args:
            niche: Content niche to search
            follower_range: Follower count range
            engagement_min: Minimum engagement rate  
            location: Geographic location filter
            limit: Maximum number of creators to return
            
        Returns:
            List of creator profiles matching criteria
        """
        # In a real implementation, this would search creator databases
        # For now, return simulated creator data
        
        creators = []
        for i in range(min(limit, 20)):
            creator = {
                "handle": f"{niche}_creator_{i+1}",
                "name": f"{niche.title()} Creator {i+1}",
                "platform": "tiktok",
                "followers": 50000 + (i * 10000),
                "engagement_rate": 0.05 + (i * 0.01),
                "niche": niche,
                "location": location or "United States",
                "verified": i < 3,  # First 3 are verified
                "bio": f"Content creator focused on {niche}",
                "recent_growth": "stable",
                "collaboration_openness": "open" if i < 10 else "selective"
            }
            creators.append(creator)
        
        return creators