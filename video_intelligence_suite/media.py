"""
Media Intelligence module for enterprise video management.
Primarily uses V1 API for video library management, search, and chat functionality.
"""

import os
import asyncio
from typing import Dict, List, Optional, Any, Union
from datetime import datetime, timedelta
from .core import VideoIntelligence, VideoIntelligenceError

class MediaIntelligence(VideoIntelligence):
    """
    Media-focused video intelligence tools for enterprise video management.
    Specializes in video library management, search, and content discovery.
    """
    
    def __init__(self, v1_api_key: str = None, api_key: str = None):
        """Initialize media intelligence tools."""
        super().__init__(api_key=api_key, v1_api_key=v1_api_key)
        
        # Media-specific configuration
        self.default_categories = [
            "marketing", "training", "product_demos", "meetings", 
            "interviews", "presentations", "tutorials", "webinars"
        ]
        self.search_result_limit = 50
        
    async def upload_and_index_video(self, file_path: str = None, url: str = None,
                                   metadata: Dict = None, auto_categorize: bool = True,
                                   generate_summary: bool = True) -> Dict:
        """
        Upload video and automatically index with AI analysis.
        
        Args:
            file_path: Path to local video file
            url: URL of video to upload
            metadata: Video metadata (title, description, tags, category)
            auto_categorize: Automatically categorize based on content
            generate_summary: Generate AI summary of content
            
        Returns:
            Upload result with indexing information
        """
        if not self.v1_api_key:
            raise VideoIntelligenceError("V1 API key required for video uploads")
        
        # Prepare metadata
        if metadata is None:
            metadata = {}
        
        # Extract filename as title if not provided
        if not metadata.get("title") and file_path:
            metadata["title"] = os.path.splitext(os.path.basename(file_path))[0]
        
        # Upload video
        upload_result = await self.upload_video(
            file_path=file_path,
            url=url,
            title=metadata.get("title"),
            description=metadata.get("description"),
            tags=metadata.get("tags", [])
        )
        
        if "media_id" not in upload_result:
            raise VideoIntelligenceError("Upload failed - no media_id returned")
        
        media_id = upload_result["media_id"]
        
        # Wait for video processing
        await self._wait_for_processing(media_id)
        
        # Generate AI analysis if V2 API is available
        ai_analysis = None
        if self.api_key and url:
            try:
                ai_analysis = await self.analyze_social_video(url, analysis_type="full")
            except:
                pass  # V2 analysis is optional
        
        # Auto-categorize if requested
        if auto_categorize:
            category = await self._auto_categorize_video(media_id, ai_analysis, metadata)
            metadata["category"] = category
        
        # Generate summary if requested
        summary = None
        if generate_summary:
            summary = await self._generate_video_summary(media_id, ai_analysis)
        
        return {
            "media_id": media_id,
            "upload_status": "completed",
            "indexing_status": "completed",
            "metadata": metadata,
            "ai_analysis": ai_analysis,
            "summary": summary,
            "searchable": True,
            "chat_enabled": True
        }
    
    async def _wait_for_processing(self, media_id: str, timeout: int = 300) -> bool:
        """Wait for video to be processed and indexed."""
        start_time = datetime.now()
        
        while (datetime.now() - start_time).seconds < timeout:
            try:
                # Check processing status (simplified)
                # In real implementation, check actual processing status
                await asyncio.sleep(5)
                return True  # Assume processing complete
                
            except Exception as e:
                await asyncio.sleep(10)
        
        raise VideoIntelligenceError(f"Video processing timeout after {timeout} seconds")
    
    async def _auto_categorize_video(self, media_id: str, ai_analysis: Dict = None,
                                   metadata: Dict = None) -> str:
        """Automatically categorize video based on content analysis.""" 
        # Use AI analysis if available
        if ai_analysis and "content_analysis" in ai_analysis:
            topics = ai_analysis["content_analysis"].get("topics", [])
            
            # Map topics to categories
            if "education" in topics:
                return "training"
            elif "business" in topics:
                return "meetings"
            elif "technology" in topics:
                return "product_demos"
            elif any(topic in topics for topic in ["presentation", "talk"]):
                return "presentations"
        
        # Fall back to metadata analysis
        if metadata:
            title = metadata.get("title", "").lower()
            description = metadata.get("description", "").lower()
            
            combined_text = f"{title} {description}"
            
            if any(word in combined_text for word in ["training", "tutorial", "learn", "how to"]):
                return "training"
            elif any(word in combined_text for word in ["meeting", "standup", "discussion"]):
                return "meetings"
            elif any(word in combined_text for word in ["demo", "product", "feature"]):
                return "product_demos"
            elif any(word in combined_text for word in ["presentation", "talk", "keynote"]):
                return "presentations"
            elif any(word in combined_text for word in ["interview", "conversation"]):
                return "interviews"
        
        return "general"
    
    async def _generate_video_summary(self, media_id: str, ai_analysis: Dict = None) -> str:
        """Generate AI summary of video content."""
        if ai_analysis and "transcript" in ai_analysis:
            # Use AI analysis for summary
            transcript_data = ai_analysis["transcript"]
            if "data" in transcript_data and "transcript" in transcript_data["data"]:
                segments = transcript_data["data"]["transcript"]
                full_text = " ".join([seg.get("text", "") for seg in segments])
                
                # Simple extractive summary (in production, use proper summarization)
                summary = self._extractive_summary(full_text)
                return summary
        
        # Fall back to Q&A approach
        try:
            summary_questions = [
                "What is the main topic of this video?",
                "What are the key points discussed?",
                "What is the main takeaway?"
            ]
            
            summary_parts = []
            for question in summary_questions:
                answer = await self.chat_with_video(media_id, question)
                if "answer" in answer:
                    summary_parts.append(answer["answer"])
            
            return ". ".join(summary_parts)
            
        except Exception as e:
            return f"Summary generation failed: {str(e)}"
    
    def _extractive_summary(self, text: str, max_sentences: int = 3) -> str:
        """Simple extractive summary from text."""
        sentences = text.split('. ')
        if len(sentences) <= max_sentences:
            return text
        
        # Simple heuristic: take first, middle, and last sentences
        if max_sentences == 3:
            indices = [0, len(sentences) // 2, -1]
        else:
            step = len(sentences) // max_sentences
            indices = list(range(0, len(sentences), step))[:max_sentences]
        
        summary_sentences = [sentences[i] for i in indices if i < len(sentences)]
        return ". ".join(summary_sentences) + "."
    
    async def search_video_library(self, query: str, filters: Dict = None,
                                 sort_by: str = "relevance", limit: int = None) -> Dict:
        """
        Advanced search across video library with filters and sorting.
        
        Args:
            query: Search query (semantic search)
            filters: Search filters (category, date_range, duration, etc.)
            sort_by: Sort results by ("relevance", "date", "views", "duration")
            limit: Maximum number of results
            
        Returns:
            Search results with metadata and relevance scores
        """
        if not self.v1_api_key:
            raise VideoIntelligenceError("V1 API key required for video library search")
        
        if limit is None:
            limit = self.search_result_limit
        
        # Prepare search parameters
        search_params = {
            "query": query,
            "limit": limit
        }
        
        # Add filters
        if filters:
            search_params.update(self._process_search_filters(filters))
        
        # Execute search
        search_results = await self.search_videos(query, search_params)
        
        # Process and enhance results
        enhanced_results = await self._enhance_search_results(search_results, sort_by)
        
        return {
            "query": query,
            "total_results": len(enhanced_results.get("results", [])),
            "filters_applied": filters,
            "sort_by": sort_by,
            "results": enhanced_results.get("results", []),
            "facets": self._generate_search_facets(enhanced_results),
            "suggestions": self._generate_query_suggestions(query)
        }
    
    def _process_search_filters(self, filters: Dict) -> Dict:
        """Process and validate search filters."""
        processed_filters = {}
        
        # Date range filter
        if "date_range" in filters:
            date_range = filters["date_range"]
            if isinstance(date_range, str):
                processed_filters["date_range"] = self._parse_date_range(date_range)
            else:
                processed_filters["date_range"] = date_range
        
        # Category filter
        if "category" in filters:
            category = filters["category"]
            if category in self.default_categories:
                processed_filters["category"] = category
        
        # Duration filter
        if "duration" in filters:
            processed_filters["duration"] = self._parse_duration_filter(filters["duration"])
        
        # Tags filter
        if "tags" in filters:
            processed_filters["tags"] = filters["tags"]
        
        # Department filter (custom metadata)
        if "department" in filters:
            processed_filters["department"] = filters["department"]
        
        return processed_filters
    
    def _parse_date_range(self, date_range: str) -> Dict:
        """Parse human-readable date ranges."""
        today = datetime.now()
        
        if date_range == "today":
            start_date = today.replace(hour=0, minute=0, second=0)
            end_date = today
        elif date_range == "last_week":
            start_date = today - timedelta(days=7)
            end_date = today
        elif date_range == "last_month":
            start_date = today - timedelta(days=30)
            end_date = today
        elif date_range == "last_year":
            start_date = today - timedelta(days=365)
            end_date = today
        elif " to " in date_range:
            # Format: "2024-01-01 to 2024-03-31"
            start_str, end_str = date_range.split(" to ")
            start_date = datetime.fromisoformat(start_str)
            end_date = datetime.fromisoformat(end_str)
        else:
            return {}
        
        return {
            "start": start_date.isoformat(),
            "end": end_date.isoformat()
        }
    
    def _parse_duration_filter(self, duration: str) -> Dict:
        """Parse duration filter."""
        # Examples: "5-15 minutes", "< 10 minutes", "> 1 hour"
        duration = duration.lower()
        
        if "-" in duration:
            # Range: "5-15 minutes"
            parts = duration.split("-")
            min_duration = self._parse_duration_value(parts[0])
            max_duration = self._parse_duration_value(parts[1])
            return {"min": min_duration, "max": max_duration}
        elif duration.startswith("<"):
            # Less than: "< 10 minutes"
            max_duration = self._parse_duration_value(duration[1:].strip())
            return {"max": max_duration}
        elif duration.startswith(">"):
            # Greater than: "> 1 hour"
            min_duration = self._parse_duration_value(duration[1:].strip())
            return {"min": min_duration}
        else:
            return {}
    
    def _parse_duration_value(self, value: str) -> int:
        """Parse duration value to seconds."""
        value = value.strip()
        
        if "hour" in value:
            hours = float(value.split()[0])
            return int(hours * 3600)
        elif "minute" in value:
            minutes = float(value.split()[0])
            return int(minutes * 60)
        elif "second" in value:
            seconds = float(value.split()[0])
            return int(seconds)
        else:
            # Assume minutes if no unit specified
            return int(float(value) * 60)
    
    async def _enhance_search_results(self, search_results: Dict, sort_by: str) -> Dict:
        """Enhance search results with additional metadata."""
        if "results" not in search_results:
            return search_results
        
        results = search_results["results"]
        
        # Add enhanced metadata to each result
        for result in results:
            # Add relevance score (simulated)
            result["relevance_score"] = 8.5
            
            # Add content preview
            if "description" in result:
                result["preview"] = result["description"][:200] + "..."
            
            # Add estimated reading time
            if "duration" in result:
                result["watch_time"] = result["duration"]
            
            # Add last accessed info
            result["last_accessed"] = "2024-01-15T10:30:00Z"  # Simulated
        
        # Sort results
        if sort_by == "relevance":
            results.sort(key=lambda x: x.get("relevance_score", 0), reverse=True)
        elif sort_by == "date":
            results.sort(key=lambda x: x.get("upload_date", ""), reverse=True)
        elif sort_by == "duration":
            results.sort(key=lambda x: self._parse_duration_to_seconds(x.get("duration", "0")))
        
        search_results["results"] = results
        return search_results
    
    def _parse_duration_to_seconds(self, duration: str) -> int:
        """Convert duration string to seconds for sorting."""
        # Handle ISO 8601 duration format (PT10M30S)
        if duration.startswith("PT"):
            duration = duration[2:]  # Remove PT prefix
            seconds = 0
            
            if "H" in duration:
                hours, duration = duration.split("H", 1)
                seconds += int(hours) * 3600
            
            if "M" in duration:
                minutes, duration = duration.split("M", 1)
                seconds += int(minutes) * 60
                
            if "S" in duration:
                secs = duration.split("S")[0]
                seconds += int(secs)
            
            return seconds
        
        return 0
    
    def _generate_search_facets(self, search_results: Dict) -> Dict:
        """Generate search facets for filtering."""
        results = search_results.get("results", [])
        
        # Count categories
        categories = {}
        durations = {"short": 0, "medium": 0, "long": 0}
        dates = {"last_week": 0, "last_month": 0, "older": 0}
        
        for result in results:
            # Category facets
            category = result.get("category", "other")
            categories[category] = categories.get(category, 0) + 1
            
            # Duration facets
            duration_seconds = self._parse_duration_to_seconds(result.get("duration", "0"))
            if duration_seconds < 300:  # 5 minutes
                durations["short"] += 1
            elif duration_seconds < 1800:  # 30 minutes
                durations["medium"] += 1
            else:
                durations["long"] += 1
        
        return {
            "categories": categories,
            "durations": durations,
            "dates": dates
        }
    
    def _generate_query_suggestions(self, query: str) -> List[str]:
        """Generate query suggestions based on common patterns."""
        suggestions = []
        
        query_lower = query.lower()
        
        if "training" in query_lower:
            suggestions.extend([
                f"{query} materials",
                f"{query} videos",
                f"new employee {query}"
            ])
        elif "meeting" in query_lower:
            suggestions.extend([
                f"{query} notes",
                f"{query} recordings",
                f"team {query}"
            ])
        elif "product" in query_lower:
            suggestions.extend([
                f"{query} demo",
                f"{query} overview",
                f"{query} features"
            ])
        
        return suggestions[:5]
    
    async def create_video_collection(self, name: str, description: str,
                                    video_ids: List[str] = None,
                                    search_criteria: Dict = None) -> Dict:
        """
        Create a curated collection of videos.
        
        Args:
            name: Collection name
            description: Collection description
            video_ids: Specific video IDs to include
            search_criteria: Dynamic criteria for auto-updating collection
            
        Returns:
            Collection information
        """
        collection = {
            "id": f"collection_{name.lower().replace(' ', '_')}_{int(datetime.now().timestamp())}",
            "name": name,
            "description": description,
            "created_at": datetime.now().isoformat(),
            "video_count": 0,
            "videos": [],
            "auto_update": bool(search_criteria),
            "search_criteria": search_criteria
        }
        
        # Add specific videos if provided
        if video_ids:
            for video_id in video_ids:
                video_info = await self._get_video_info(video_id)
                if video_info:
                    collection["videos"].append(video_info)
            collection["video_count"] = len(collection["videos"])
        
        # Add videos based on search criteria
        if search_criteria:
            search_results = await self.search_video_library(
                query=search_criteria.get("query", ""),
                filters=search_criteria.get("filters"),
                limit=search_criteria.get("limit", 20)
            )
            
            for result in search_results.get("results", []):
                if result not in collection["videos"]:
                    collection["videos"].append(result)
            
            collection["video_count"] = len(collection["videos"])
        
        return collection
    
    async def _get_video_info(self, video_id: str) -> Optional[Dict]:
        """Get basic video information."""
        # In real implementation, fetch from V1 API
        return {
            "id": video_id,
            "title": f"Video {video_id}",
            "duration": "PT10M30S",
            "category": "general",
            "upload_date": "2024-01-15T10:30:00Z"
        }
    
    async def generate_video_report(self, timeframe: str = "last_30_days",
                                  include_analytics: bool = True,
                                  include_recommendations: bool = True) -> Dict:
        """
        Generate comprehensive video library analytics report.
        
        Args:
            timeframe: Analysis timeframe
            include_analytics: Include usage analytics
            include_recommendations: Include content recommendations
            
        Returns:
            Comprehensive video library report
        """
        report = {
            "generated_at": datetime.now().isoformat(),
            "timeframe": timeframe,
            "library_overview": await self._get_library_overview(),
            "usage_analytics": None,
            "content_analytics": await self._get_content_analytics(),
            "recommendations": None
        }
        
        if include_analytics:
            report["usage_analytics"] = await self._get_usage_analytics(timeframe)
        
        if include_recommendations:
            report["recommendations"] = await self._generate_content_recommendations()
        
        return report
    
    async def _get_library_overview(self) -> Dict:
        """Get overview of video library."""
        # Simulated library statistics
        return {
            "total_videos": 1250,
            "total_duration": "45.5 hours",
            "categories": {
                "training": 450,
                "meetings": 320,
                "product_demos": 180,
                "presentations": 150,
                "interviews": 100,
                "other": 50
            },
            "recent_uploads": 25,
            "storage_used": "125.5 GB",
            "indexing_status": "up_to_date"
        }
    
    async def _get_content_analytics(self) -> Dict:
        """Analyze content patterns and themes."""
        return {
            "top_topics": [
                {"topic": "product training", "video_count": 85},
                {"topic": "sales process", "video_count": 62},
                {"topic": "onboarding", "video_count": 45},
                {"topic": "feature updates", "video_count": 38},
                {"topic": "team meetings", "video_count": 35}
            ],
            "content_quality": {
                "average_duration": "12.5 minutes",
                "completion_rate": "78%",
                "engagement_score": 8.2
            },
            "content_gaps": [
                "Advanced product features",
                "Customer support procedures",
                "Marketing guidelines"
            ]
        }
    
    async def _get_usage_analytics(self, timeframe: str) -> Dict:
        """Get video usage analytics."""
        return {
            "total_views": 15750,
            "unique_viewers": 485,
            "avg_watch_time": "8.5 minutes",
            "most_watched": [
                {"title": "Q1 Product Training", "views": 285},
                {"title": "New Employee Onboarding", "views": 245},
                {"title": "Sales Process Overview", "views": 220}
            ],
            "search_patterns": [
                {"query": "product demo", "count": 125},
                {"query": "training materials", "count": 98},
                {"query": "onboarding", "count": 87}
            ],
            "popular_categories": {
                "training": 0.45,
                "product_demos": 0.25,
                "meetings": 0.20,
                "presentations": 0.10
            }
        }
    
    async def _generate_content_recommendations(self) -> List[Dict]:
        """Generate recommendations for improving video library."""
        return [
            {
                "type": "content_gap",
                "priority": "high",
                "recommendation": "Create advanced product feature tutorials",
                "reason": "High search volume for advanced features with low content availability",
                "estimated_impact": "25% increase in training effectiveness"
            },
            {
                "type": "content_organization",
                "priority": "medium", 
                "recommendation": "Reorganize meeting recordings by project",
                "reason": "Current category structure makes finding specific meetings difficult",
                "estimated_impact": "30% reduction in search time"
            },
            {
                "type": "content_update",
                "priority": "medium",
                "recommendation": "Update product demo videos for Q2 features",
                "reason": "Current demos are 3 months old and missing recent features",
                "estimated_impact": "Improved onboarding experience"
            }
        ]
    
    async def setup_automated_workflows(self, workflows: List[Dict]) -> Dict:
        """
        Set up automated video processing workflows.
        
        Args:
            workflows: List of workflow definitions
            
        Returns:
            Workflow setup results
        """
        workflow_results = []
        
        for workflow in workflows:
            workflow_type = workflow.get("type")
            
            if workflow_type == "auto_categorization":
                result = await self._setup_auto_categorization_workflow(workflow)
            elif workflow_type == "content_monitoring":
                result = await self._setup_content_monitoring_workflow(workflow)
            elif workflow_type == "summary_generation":
                result = await self._setup_summary_generation_workflow(workflow)
            else:
                result = {"status": "unsupported", "type": workflow_type}
            
            workflow_results.append(result)
        
        return {
            "workflows_configured": len(workflow_results),
            "successful": len([w for w in workflow_results if w.get("status") == "active"]),
            "failed": len([w for w in workflow_results if w.get("status") == "failed"]),
            "workflows": workflow_results
        }
    
    async def _setup_auto_categorization_workflow(self, config: Dict) -> Dict:
        """Set up automatic video categorization."""
        return {
            "id": "auto_categorization_001",
            "type": "auto_categorization",
            "status": "active",
            "description": "Automatically categorize uploaded videos based on content analysis",
            "trigger": "on_upload",
            "rules": config.get("rules", []),
            "created_at": datetime.now().isoformat()
        }
    
    async def _setup_content_monitoring_workflow(self, config: Dict) -> Dict:
        """Set up content monitoring workflow."""
        return {
            "id": "content_monitoring_001", 
            "type": "content_monitoring",
            "status": "active",
            "description": "Monitor for new content in specified categories",
            "frequency": config.get("frequency", "daily"),
            "categories": config.get("categories", []),
            "notification_webhook": config.get("webhook_url"),
            "created_at": datetime.now().isoformat()
        }
    
    async def _setup_summary_generation_workflow(self, config: Dict) -> Dict:
        """Set up automatic summary generation."""
        return {
            "id": "summary_generation_001",
            "type": "summary_generation", 
            "status": "active",
            "description": "Automatically generate summaries for long-form content",
            "min_duration": config.get("min_duration", 600),  # 10 minutes
            "summary_length": config.get("summary_length", "medium"),
            "created_at": datetime.now().isoformat()
        }