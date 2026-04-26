#!/usr/bin/env python3
"""
Marketer Example - Video Intelligence Suite

This example demonstrates how marketers can use the Video Intelligence Suite
for influencer discovery, creator screening, and campaign planning.
"""

import asyncio
import os
from video_intelligence_suite import MarketingIntelligence, VideoWorkflows

async def main():
    """Example marketer workflow using Video Intelligence Suite."""
    
    # Initialize with your API key
    api_key = os.getenv("MEMORIES_API_KEY")
    if not api_key:
        print("⚠️  Please set MEMORIES_API_KEY environment variable")
        return
    
    marketing = MarketingIntelligence(api_key=api_key)
    workflows = VideoWorkflows(api_key=api_key)
    
    print("🎯 Marketer Example - Video Intelligence Suite")
    print("=" * 50)
    
    # 1. Search for creators in a specific niche
    print("\n1. 🔍 Searching for beauty creators on TikTok...")
    try:
        creator_search = await marketing.search_creators_by_niche(
            niche="beauty",
            platform="tiktok",
            follower_range="100k-500k",
            location="US"
        )
        
        print(f"   Found {len(creator_search.get('creators', []))} creators")
        
        # Show top 3 creators
        for i, creator in enumerate(creator_search.get('creators', [])[:3], 1):
            print(f"   {i}. @{creator.get('handle')} - {creator.get('followers', 'N/A')} followers")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 2. Screen a specific influencer
    print("\n2. 📊 Screening influencer @beautyguru123...")
    try:
        screening_result = await marketing.screen_influencer(
            creator_handle="beautyguru123",
            platform="tiktok",
            analysis_depth="comprehensive"
        )
        
        brand_safety = screening_result.get("brand_safety", {})
        performance = screening_result.get("performance_analysis", {})
        
        print(f"   Brand Safety Score: {brand_safety.get('overall_score', 'N/A')}/10")
        print(f"   Engagement Rate: {performance.get('engagement_rate', 'N/A'):.2%}")
        print(f"   Content Quality: {screening_result.get('content_analysis', {}).get('quality_score', 'N/A')}/10")
        
    except Exception as e:
        print(f"   Error: {e}")
    
    # 3. Run complete influencer discovery workflow
    print("\n3. 🚀 Running complete influencer discovery workflow...")
    try:
        campaign_brief = {
            "niche": "sustainable fashion",
            "platform": "instagram",
            "goal": "awareness",
            "budget": 25000,
            "target_audience": {
                "age_range": "25-35",
                "interests": ["sustainability", "fashion", "lifestyle"],
                "location": "US"
            },
            "follower_range": "50k-300k"
        }
        
        workflow_result = await workflows.influencer_discovery_workflow(campaign_brief)
        
        print(f"   Workflow ID: {workflow_result['workflow_id']}")
        print(f"   Creators searched: {workflow_result['creators_searched']}")
        print(f"   Creators screened: {workflow_result['creators_screened']}")
        print(f"   Top candidates: {len(workflow_result['top_candidates'])}")
        print(f"   Total estimated budget: ${workflow_result['total_estimated_budget']:,}")
        
        # Show top candidate
        if workflow_result['top_candidates']:
            top_candidate = workflow_result['top_candidates'][0]
            creator_info = top_candidate['creator']
            fit_score = top_candidate['fit_score']
            
            print(f"\n   🏆 Top Candidate:")
            print(f"      @{creator_info.get('handle')} (Fit Score: {fit_score:.1f}/10)")
            print(f"      Followers: {creator_info.get('followers', 'N/A')}")
            print(f"      Engagement: {creator_info.get('engagement_rate', 0):.2%}")
        
        # Show collaboration suggestions
        if workflow_result['collaboration_suggestions']:
            collab = workflow_result['collaboration_suggestions'][0]
            print(f"\n   💡 Collaboration Ideas:")
            for suggestion in collab['suggestions'][:2]:
                print(f"      - {suggestion['type'].replace('_', ' ').title()}: {suggestion['description']}")
        
        print(f"\n   📋 Next Steps:")
        for i, step in enumerate(workflow_result['next_steps'][:3], 1):
            print(f"      {i}. {step}")
            
    except Exception as e:
        print(f"   Error: {e}")
    
    # 4. Competitive analysis example
    print("\n4. 🥊 Competitive Analysis...")
    try:
        competitor_analysis = await marketing.analyze_video_performance(
            video_urls=[
                "https://tiktok.com/@competitor1/video/123",
                "https://tiktok.com/@competitor2/video/456"
            ]
        )
        
        print(f"   Analyzed {len(competitor_analysis.get('results', []))} competitor videos")
        
        # Show insights
        insights = competitor_analysis.get('insights', [])
        if insights:
            print(f"   Key Insights:")
            for insight in insights[:3]:
                print(f"      - {insight}")
        
    except Exception as e:
        print(f"   Error: {e}")
    
    # 5. Trend analysis for campaign planning
    print("\n5. 📈 Beauty Trend Analysis...")
    try:
        # This would use the ContentCreatorTools for trend analysis
        from video_intelligence_suite import ContentCreatorTools
        content_tools = ContentCreatorTools(api_key=api_key)
        
        trend_analysis = await content_tools.analyze_niche_trends(
            niche="beauty",
            platform="tiktok",
            timeframe="last_7_days"
        )
        
        trending_elements = trend_analysis.get('trending_elements', [])
        hashtag_trends = trend_analysis.get('hashtag_trends', [])
        
        print(f"   Top Trending Elements:")
        for element in trending_elements[:3]:
            print(f"      - {element['element']} (growth: {element['usage_growth']}%)")
        
        print(f"   Top Hashtags:")
        for hashtag in hashtag_trends[:3]:
            print(f"      - {hashtag['hashtag']} (reach: {hashtag['reach']})")
        
    except Exception as e:
        print(f"   Error: {e}")
    
    print(f"\n✅ Marketer example completed!")
    print(f"\n💡 Tips for marketers:")
    print(f"   - Run influencer discovery workflows for each campaign")
    print(f"   - Screen all potential partners for brand safety")
    print(f"   - Monitor trends to time campaigns effectively")
    print(f"   - Analyze competitor content for inspiration")
    print(f"   - Use performance data to optimize future campaigns")

if __name__ == "__main__":
    asyncio.run(main())