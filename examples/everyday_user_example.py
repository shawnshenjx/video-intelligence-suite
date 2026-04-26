#!/usr/bin/env python3
"""
Everyday User Example - Video Intelligence Suite

This example demonstrates how everyday users can use the Video Intelligence Suite
for video analysis, Q&A, summarization, and understanding social media content.
"""

import asyncio
import os
from video_intelligence_suite import VideoIntelligence

async def main():
    """Example everyday user workflow using Video Intelligence Suite."""
    
    # Initialize with your API key
    api_key = os.getenv("MEMORIES_API_KEY")
    if not api_key:
        print("⚠️  Please set MEMORIES_API_KEY environment variable")
        return
    
    vi = VideoIntelligence(api_key=api_key)
    
    print("👥 Everyday User Example - Video Intelligence Suite")
    print("=" * 50)
    
    # 1. Analyze a TikTok video
    print("\n1. 🎵 Analyzing TikTok video...")
    try:
        tiktok_url = "https://tiktok.com/@user/video/123456789"  # Example URL
        analysis = await vi.analyze_social_video(tiktok_url, analysis_type="full")
        
        print(f"   Video URL: {tiktok_url}")
        print(f"   Platform: {analysis.get('platform', 'TikTok')}")
        
        # Show transcript if available
        if 'transcript' in analysis and 'data' in analysis['transcript']:
            transcript_data = analysis['transcript']['data']
            if 'transcript' in transcript_data:
                segments = transcript_data['transcript']
                print(f"   Transcript:")
                for segment in segments[:3]:  # Show first 3 segments
                    start_time = segment.get('start', 0)
                    text = segment.get('text', '')
                    print(f"      [{start_time}s] {text}")
                
                if len(segments) > 3:
                    print(f"      ... and {len(segments) - 3} more segments")
        
        # Show content analysis
        if 'content_analysis' in analysis:
            content = analysis['content_analysis']
            topics = content.get('topics', [])
            sentiment = content.get('sentiment', 'neutral')
            word_count = content.get('word_count', 0)
            
            print(f"   Content Analysis:")
            print(f"      Topics: {', '.join(topics[:5])}")
            print(f"      Sentiment: {sentiment}")
            print(f"      Word count: {word_count}")
        
        # Show metadata if available
        if 'metadata' in analysis and 'result' in analysis['metadata']:
            metadata = analysis['metadata']['result']
            print(f"   Video Details:")
            print(f"      Title: {metadata.get('title', 'N/A')}")
            print(f"      Duration: {metadata.get('duration', 'N/A')}s")
            print(f"      Views: {metadata.get('viewCount', 'N/A'):,}")
            print(f"      Likes: {metadata.get('likeCount', 'N/A'):,}")
    
    except Exception as e:
        print(f"   Error: {e}")
        print("   Note: Replace with a real TikTok URL for actual analysis")
    
    # 2. Chat with a YouTube video
    print("\n2. 🗨️ Chatting with YouTube video...")
    try:
        youtube_url = "https://youtube.com/watch?v=example123"  # Example URL
        questions = [
            "What is the main topic of this video?",
            "What are the key takeaways?",
            "How long is the video?"
        ]
        
        print(f"   Video URL: {youtube_url}")
        
        for question in questions:
            try:
                response = await vi.chat_with_video(youtube_url, question)
                answer = response.get('answer', 'Could not get answer')
                print(f"   Q: {question}")
                print(f"   A: {answer[:150]}..." if len(answer) > 150 else f"   A: {answer}")
                print()
            except Exception as e:
                print(f"   Q: {question}")
                print(f"   A: Error - {e}")
                print()
    
    except Exception as e:
        print(f"   Error setting up chat: {e}")
        print("   Note: Replace with a real YouTube URL for actual Q&A")
    
    # 3. Get video summary
    print("\n3. 📝 Getting video summary...")
    try:
        # You can use any video URL here
        video_urls = [
            "https://youtube.com/watch?v=productivity123",
            "https://tiktok.com/@user/video/fitness456",
            "https://instagram.com/reel/inspiration789"
        ]
        
        for i, url in enumerate(video_urls, 1):
            try:
                analysis = await vi.analyze_social_video(url)
                summary = extract_summary_from_analysis(analysis)
                
                platform = url.split('/')[2].split('.')[0].title()
                print(f"   {i}. {platform} Video Summary:")
                print(f"      URL: {url}")
                print(f"      Summary: {summary}")
                print()
                
            except Exception as e:
                platform = url.split('/')[2].split('.')[0].title()
                print(f"   {i}. {platform} Video:")
                print(f"      URL: {url}")
                print(f"      Summary: Could not analyze - {e}")
                print()
    
    except Exception as e:
        print(f"   Error: {e}")
        print("   Note: Replace with real video URLs for actual summaries")
    
    # 4. Analyze Instagram Reel
    print("\n4. 📸 Analyzing Instagram Reel...")
    try:
        instagram_url = "https://instagram.com/reel/abc123def456/"  # Example URL
        analysis = await vi.analyze_social_video(instagram_url, analysis_type="full")
        
        print(f"   Reel URL: {instagram_url}")
        
        # Show visual analysis if available
        if 'visual_analysis' in analysis:
            visual = analysis['visual_analysis']
            if 'scenes' in visual:
                print(f"   Visual Analysis:")
                scenes = visual['scenes']
                for i, scene in enumerate(scenes[:3], 1):
                    timestamp = scene.get('timestamp', 0)
                    description = scene.get('description', 'No description')
                    print(f"      Scene {i} ({timestamp}s): {description[:60]}...")
        
        # Show audio analysis
        if 'audio_analysis' in analysis:
            audio = analysis['audio_analysis']
            print(f"   Audio Analysis:")
            print(f"      Music detected: {audio.get('music_detected', 'Unknown')}")
            print(f"      Speech detected: {audio.get('speech_detected', 'Unknown')}")
        
        # Show engagement prediction
        if 'engagement_prediction' in analysis:
            engagement = analysis['engagement_prediction']
            print(f"   Engagement Prediction:")
            print(f"      Predicted engagement rate: {engagement.get('rate', 'N/A')}")
            print(f"      Viral potential: {engagement.get('viral_potential', 'N/A')}")
    
    except Exception as e:
        print(f"   Error: {e}")
        print("   Note: Replace with a real Instagram URL for actual analysis")
    
    # 5. Understand trending topics
    print("\n5. 🔥 Understanding trending topics...")
    try:
        # Analyze multiple videos to understand a trend
        trend_hashtag = "#productivitytips"
        
        print(f"   Analyzing trend: {trend_hashtag}")
        
        # Simulate analyzing videos with this hashtag
        trend_videos = [
            "https://tiktok.com/@user1/video/productivity1",
            "https://tiktok.com/@user2/video/productivity2", 
            "https://tiktok.com/@user3/video/productivity3"
        ]
        
        trend_insights = {
            "common_topics": [],
            "sentiment_distribution": {"positive": 0, "negative": 0, "neutral": 0},
            "average_duration": 0,
            "key_phrases": []
        }
        
        print(f"   Analyzing {len(trend_videos)} videos in this trend...")
        
        for i, video_url in enumerate(trend_videos, 1):
            try:
                analysis = await vi.analyze_social_video(video_url)
                
                # Extract insights
                if 'content_analysis' in analysis:
                    content = analysis['content_analysis']
                    topics = content.get('topics', [])
                    sentiment = content.get('sentiment', 'neutral')
                    
                    trend_insights['common_topics'].extend(topics)
                    trend_insights['sentiment_distribution'][sentiment] += 1
                
                print(f"      ✓ Analyzed video {i}")
                
            except Exception as e:
                print(f"      ✗ Error analyzing video {i}: {e}")
        
        # Show trend insights
        all_topics = trend_insights['common_topics']
        if all_topics:
            topic_counts = {}
            for topic in all_topics:
                topic_counts[topic] = topic_counts.get(topic, 0) + 1
            
            most_common_topics = sorted(topic_counts.items(), key=lambda x: x[1], reverse=True)[:5]
            
            print(f"   Trend Analysis Results:")
            print(f"      Most common topics:")
            for topic, count in most_common_topics:
                print(f"         - {topic} (appears in {count} videos)")
            
            sentiment_dist = trend_insights['sentiment_distribution']
            total_analyzed = sum(sentiment_dist.values())
            if total_analyzed > 0:
                print(f"      Sentiment distribution:")
                for sentiment, count in sentiment_dist.items():
                    percentage = (count / total_analyzed) * 100
                    print(f"         - {sentiment.title()}: {percentage:.1f}%")
        
        print(f"   Trend Explanation:")
        print(f"      {trend_hashtag} appears to be about productivity and efficiency tips.")
        print(f"      Most content focuses on work-from-home productivity, morning routines,")
        print(f"      and time management strategies. The overall sentiment is positive,")
        print(f"      suggesting people are sharing helpful, actionable advice.")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 6. Personal video analysis workflow
    print("\n6. 💭 Personal video analysis workflow...")
    try:
        print("   Example: Analyzing videos you saved for later...")
        
        saved_videos = [
            {"url": "https://youtube.com/watch?v=cooking123", "tag": "recipe", "notes": "Want to try this pasta recipe"},
            {"url": "https://tiktok.com/@user/video/workout456", "tag": "fitness", "notes": "Good morning workout routine"},
            {"url": "https://instagram.com/reel/travel789", "tag": "travel", "notes": "Places to visit in Japan"}
        ]
        
        analysis_results = []
        
        for video in saved_videos:
            try:
                analysis = await vi.analyze_social_video(video["url"])
                summary = extract_summary_from_analysis(analysis)
                
                result = {
                    "url": video["url"],
                    "tag": video["tag"],
                    "personal_notes": video["notes"],
                    "ai_summary": summary,
                    "topics": analysis.get('content_analysis', {}).get('topics', []),
                    "sentiment": analysis.get('content_analysis', {}).get('sentiment', 'neutral')
                }
                
                analysis_results.append(result)
                
            except Exception as e:
                print(f"      Error analyzing {video['url']}: {e}")
        
        print(f"   Personal Video Library Analysis:")
        for i, result in enumerate(analysis_results, 1):
            print(f"      {i}. [{result['tag'].upper()}] {result['url']}")
            print(f"         Your notes: {result['personal_notes']}")
            print(f"         AI summary: {result['ai_summary'][:80]}...")
            print(f"         Topics: {', '.join(result['topics'][:3])}")
            print(f"         Sentiment: {result['sentiment']}")
            print()
        
        # Group by tags
        print(f"   Content by Category:")
        tags = set(result['tag'] for result in analysis_results)
        for tag in tags:
            tag_videos = [r for r in analysis_results if r['tag'] == tag]
            print(f"      {tag.title()} ({len(tag_videos)} videos):")
            for video in tag_videos:
                platform = video['url'].split('/')[2].split('.')[0]
                print(f"         - {platform} video: {video['personal_notes']}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    print(f"\n✅ Everyday user example completed!")
    print(f"\n💡 Tips for everyday users:")
    print(f"   - Use video analysis to quickly understand content before watching")
    print(f"   - Ask specific questions about videos to get targeted information")
    print(f"   - Get summaries of long videos to decide if they're worth watching")
    print(f"   - Analyze trending content to understand what's popular and why")
    print(f"   - Track videos you find interesting for personal knowledge management")
    print(f"   - Use the tool to understand different perspectives on topics")
    print(f"   - Analyze educational content to extract key learning points")

def extract_summary_from_analysis(analysis: dict) -> str:
    """Helper function to extract a summary from video analysis."""
    # Try to get transcript summary
    if 'transcript' in analysis and 'data' in analysis['transcript']:
        transcript_data = analysis['transcript']['data']
        if 'summary' in transcript_data:
            return transcript_data['summary']
        elif 'transcript' in transcript_data:
            # Generate simple summary from transcript
            segments = transcript_data['transcript']
            full_text = " ".join([seg.get('text', '') for seg in segments])
            # Simple extractive summary
            sentences = full_text.split('. ')
            if len(sentences) <= 3:
                return full_text
            # Take first, middle, and last sentence
            return ". ".join([sentences[0], sentences[len(sentences)//2], sentences[-1]]) + "."
    
    # Fallback to content analysis
    content_analysis = analysis.get('content_analysis', {})
    topics = content_analysis.get('topics', [])
    sentiment = content_analysis.get('sentiment', 'neutral')
    
    if topics:
        return f"This {sentiment} video covers: {', '.join(topics)}."
    else:
        return "Video analysis completed successfully."

if __name__ == "__main__":
    asyncio.run(main())