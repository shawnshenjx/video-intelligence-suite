#!/usr/bin/env python3
"""
Command Line Interface for Video Intelligence Suite

Provides command-line access to video intelligence functionality.
"""

import argparse
import asyncio
import json
import os
import sys
from typing import Dict, Any

from .core import VideoIntelligence, VideoIntelligenceError
from .marketing import MarketingIntelligence
from .media import MediaIntelligence
from .content import ContentCreatorTools
from .workflows import VideoWorkflows


def _save_or_print(result: Dict[str, Any], output: str, formatter=None) -> None:
    """Write result to file or print to stdout."""
    if output:
        with open(output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Saved to {output}")
    elif formatter:
        formatter(result)
    else:
        print(json.dumps(result, indent=2))


def get_api_keys():
    """Get API keys from environment variables."""
    api_key = os.getenv("MEMORIES_API_KEY")
    v1_api_key = os.getenv("MEMORIES_V1_API_KEY")
    
    if not api_key:
        print("Error: MEMORIES_API_KEY environment variable not set")
        print("Please set your Memories.ai V2 API key:")
        print("export MEMORIES_API_KEY='sk-mavi-your-key-here'")
        sys.exit(1)
    
    return api_key, v1_api_key

async def analyze_video(args):
    api_key, _ = get_api_keys()
    vi = VideoIntelligence(api_key=api_key)
    result = await vi.analyze_social_video(args.url, args.analysis_type)
    _save_or_print(result, args.output)

async def chat_video(args):
    api_key, _ = get_api_keys()
    vi = VideoIntelligence(api_key=api_key)
    result = await vi.chat_with_video(args.url, args.question)

    def fmt(r):
        print(f"Q: {args.question}")
        print(f"A: {r.get('answer', 'No answer available')}")

    _save_or_print(result, args.output, fmt)

async def search_creators(args):
    api_key, _ = get_api_keys()
    marketing = MarketingIntelligence(api_key=api_key)
    result = await marketing.search_creators_by_niche(
        niche=args.niche,
        platform=args.platform,
        follower_range=args.follower_range,
        location=args.location,
    )

    def fmt(r):
        creators = r.get('creators', [])
        print(f"Found {len(creators)} creators in {args.niche}:")
        for i, creator in enumerate(creators[:10], 1):
            print(f"{i:2d}. @{creator.get('handle', 'unknown')}")
            print(f"     Followers: {creator.get('followers', 'N/A')}")
            print(f"     Engagement: {creator.get('engagement_rate', 0):.2%}")
            print()

    _save_or_print(result, args.output, fmt)

async def screen_influencer(args):
    api_key, _ = get_api_keys()
    marketing = MarketingIntelligence(api_key=api_key)
    result = await marketing.screen_influencer(
        creator_handle=args.username,
        platform=args.platform,
        analysis_depth=args.depth,
    )

    def fmt(r):
        brand_safety = r.get('brand_safety', {})
        performance = r.get('performance_analysis', {})
        content = r.get('content_analysis', {})
        print(f"Influencer Screening Report: @{args.username}")
        print("=" * 50)
        print(f"Brand Safety Score: {brand_safety.get('overall_score', 'N/A')}/10")
        print(f"Engagement Rate: {performance.get('engagement_rate', 0):.2%}")
        print(f"Content Quality: {content.get('quality_score', 'N/A')}/10")
        print(f"Follower Count: {performance.get('follower_count', 'N/A'):,}")
        issues = brand_safety.get('issues', [])
        if issues:
            print("\nBrand Safety Issues:")
            for issue in issues:
                print(f"  - {issue}")
        else:
            print("\nNo significant brand safety issues found.")

    _save_or_print(result, args.output, fmt)

async def generate_script(args):
    api_key, _ = get_api_keys()
    content = ContentCreatorTools(api_key=api_key)
    result = await content.generate_video_script(
        topic=args.topic,
        platform=args.platform,
        duration=args.duration,
        style=args.style,
        target_audience=args.audience,
    )

    def fmt(r):
        print(f"Video Script: {r['topic']}")
        print("=" * 50)
        print(f"Platform: {r['platform']}")
        print(f"Duration: {r['duration']} seconds")
        print(f"Style: {r['style']}")
        print()
        print("Full Script:")
        print(r['full_script'])
        print()
        optimization = r.get('optimization_elements', {})
        hashtags = optimization.get('hashtags', [])
        if hashtags:
            print(f"Recommended Hashtags: {' '.join(hashtags[:10])}")
        posting_time = optimization.get('posting_time', '')
        if posting_time:
            print(f"Best Posting Time: {posting_time}")

    _save_or_print(result, args.output, fmt)

async def trend_analysis(args):
    api_key, _ = get_api_keys()
    content = ContentCreatorTools(api_key=api_key)
    result = await content.analyze_niche_trends(
        niche=args.niche,
        platform=args.platform,
        timeframe=args.timeframe,
    )

    def fmt(r):
        print(f"Trend Analysis: {args.niche} on {args.platform}")
        print("=" * 50)
        print("Trending Elements:")
        for element in r.get('trending_elements', [])[:5]:
            print(f"  - {element['element']} (growth: +{element['usage_growth']}%)")
        print("\nTrending Hashtags:")
        for hashtag in r.get('hashtag_trends', [])[:5]:
            print(f"  - {hashtag['hashtag']} (growth: +{hashtag['growth']}%)")
        viral_patterns = r.get('viral_patterns', {})
        if viral_patterns.get('optimal_duration'):
            print(f"\nOptimal Duration: {viral_patterns['optimal_duration']}")
        best_times = viral_patterns.get('best_posting_times', [])
        if best_times:
            print(f"Best Posting Times: {', '.join(best_times)}")

    _save_or_print(result, args.output, fmt)

def health_check(args):
    """Check API connection and configuration."""
    api_key, v1_api_key = get_api_keys()
    
    print("Video Intelligence Suite - Health Check")
    print("=" * 40)
    
    # Check API key format
    if api_key.startswith('sk-mavi-'):
        print("✅ V2 API Key format: Valid")
    else:
        print("❌ V2 API Key format: Invalid (should start with 'sk-mavi-')")
    
    if v1_api_key:
        print("✅ V1 API Key: Provided")
    else:
        print("⚠️  V1 API Key: Not provided (upload features unavailable)")
    
    # Check configuration
    try:
        from . import VideoIntelligence
        print("✅ Module Import: Success")
    except ImportError as e:
        print(f"❌ Module Import: Failed - {e}")
    
    print("\nAPI Endpoints:")
    print("  V2 API: https://mavi-backend.memories.ai/serve/api/v2")
    print("  V1 API: https://api.memories.ai/serve/api/v1")
    
    print("\nExample Commands:")
    print("  vi analyze https://tiktok.com/@user/video/123")
    print("  vi chat-video https://youtube.com/watch?v=abc 'What is this about?'")
    print("  vi search-creators fitness --platform tiktok")
    print("  vi generate-script 'productivity tips' --platform tiktok --duration 30")

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Video Intelligence Suite CLI",
        prog="vi"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Analyze a video')
    analyze_parser.add_argument('url', help='Video URL')
    analyze_parser.add_argument('--analysis-type', default='standard', 
                               choices=['quick', 'standard', 'comprehensive'],
                               help='Analysis depth')
    analyze_parser.add_argument('--output', '-o', help='Output file (JSON)')
    
    # Chat command
    chat_parser = subparsers.add_parser('chat-video', help='Chat with a video')
    chat_parser.add_argument('url', help='Video URL')
    chat_parser.add_argument('question', help='Question to ask')
    chat_parser.add_argument('--output', '-o', help='Output file (JSON)')
    
    # Creator search command
    search_parser = subparsers.add_parser('search-creators', help='Search for creators')
    search_parser.add_argument('niche', help='Content niche')
    search_parser.add_argument('--platform', default='tiktok', help='Platform')
    search_parser.add_argument('--follower-range', help='Follower range (e.g., "100k-500k")')
    search_parser.add_argument('--location', help='Geographic location')
    search_parser.add_argument('--output', '-o', help='Output file (JSON)')
    
    # Screen influencer command
    screen_parser = subparsers.add_parser('screen-influencer', help='Screen an influencer')
    screen_parser.add_argument('username', help='Creator username')
    screen_parser.add_argument('--platform', default='tiktok', help='Platform')
    screen_parser.add_argument('--depth', default='standard',
                              choices=['quick', 'standard', 'comprehensive'],
                              help='Analysis depth')
    screen_parser.add_argument('--output', '-o', help='Output file (JSON)')
    
    # Generate script command
    script_parser = subparsers.add_parser('generate-script', help='Generate video script')
    script_parser.add_argument('topic', help='Video topic')
    script_parser.add_argument('--platform', default='tiktok', help='Target platform')
    script_parser.add_argument('--duration', type=int, default=60, help='Duration in seconds')
    script_parser.add_argument('--style', default='educational',
                              choices=['educational', 'entertainment', 'promotional', 'storytelling'],
                              help='Content style')
    script_parser.add_argument('--audience', help='Target audience description')
    script_parser.add_argument('--output', '-o', help='Output file (JSON)')
    
    # Trend analysis command
    trend_parser = subparsers.add_parser('trend-analysis', help='Analyze trends')
    trend_parser.add_argument('niche', help='Content niche')
    trend_parser.add_argument('--platform', default='tiktok', help='Platform')
    trend_parser.add_argument('--timeframe', default='last_7_days', help='Analysis timeframe')
    trend_parser.add_argument('--output', '-o', help='Output file (JSON)')
    
    # Health check command
    health_parser = subparsers.add_parser('health-check', help='Check system health')
    
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    async_commands = {
        'analyze': analyze_video,
        'chat-video': chat_video,
        'search-creators': search_creators,
        'screen-influencer': screen_influencer,
        'generate-script': generate_script,
        'trend-analysis': trend_analysis,
    }
    sync_commands = {
        'health-check': health_check,
    }

    try:
        if args.command in async_commands:
            asyncio.run(async_commands[args.command](args))
        elif args.command in sync_commands:
            sync_commands[args.command](args)
        else:
            parser.print_help()
    except VideoIntelligenceError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()