#!/usr/bin/env python3
"""
Content Creator Example - Video Intelligence Suite

This example demonstrates how content creators can use the Video Intelligence Suite
for performance analysis, content planning, script generation, and trend analysis.
"""

import asyncio
import os
from video_intelligence_suite import ContentCreatorTools, VideoWorkflows

async def main():
    """Example content creator workflow using Video Intelligence Suite."""
    
    # Initialize with your API key
    api_key = os.getenv("MEMORIES_API_KEY")
    if not api_key:
        print("⚠️  Please set MEMORIES_API_KEY environment variable")
        return
    
    content = ContentCreatorTools(api_key=api_key)
    workflows = VideoWorkflows(api_key=api_key)
    
    print("🎨 Content Creator Example - Video Intelligence Suite")
    print("=" * 55)
    
    # 1. Analyze your performance across platforms
    print("\n1. 📊 Analyzing creator performance...")
    try:
        performance_analysis = await content.analyze_creator_performance(
            platforms=["tiktok", "instagram", "youtube"],
            username="your_username",  # Replace with actual username
            analysis_period="last_30_days",
            include_competitors=True
        )
        
        overall = performance_analysis['overall_metrics']
        trends = performance_analysis['growth_trends']
        insights = performance_analysis['content_insights']
        
        print(f"   Overall Performance (last 30 days):")
        print(f"      Total views: {overall['total_views']:,}")
        print(f"      Total engagement: {overall['total_engagement']:,}")
        print(f"      Average engagement rate: {overall['average_engagement_rate']:.2%}")
        print(f"      Videos analyzed: {overall['total_videos']}")
        print(f"      Top platform: {overall['top_platform']}")
        
        print(f"   Growth Trends:")
        for platform, trend in trends.items():
            print(f"      {platform.title()}: Views {trend['views_trend']}, Engagement {trend['engagement_trend']}")
        
        # Show top performing themes
        top_themes = insights.get('top_performing_themes', [])
        if top_themes:
            print(f"   Top Performing Content Themes:")
            for theme in top_themes[:3]:
                print(f"      - {theme['theme']} (avg score: {theme['average_score']:.1f})")
        
        # Show optimization recommendations
        recommendations = performance_analysis.get('optimization_recommendations', [])
        if recommendations:
            print(f"   Optimization Recommendations:")
            for rec in recommendations[:2]:
                priority = rec.get('priority', 'medium').upper()
                print(f"      [{priority}] {rec['recommendation']}")
                print(f"               Expected impact: {rec.get('expected_impact', 'Significant improvement')}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 2. Analyze trends in your niche
    print("\n2. 📈 Analyzing fitness trends on TikTok...")
    try:
        trend_analysis = await content.analyze_niche_trends(
            niche="fitness",
            platform="tiktok",
            timeframe="last_7_days"
        )
        
        trending_elements = trend_analysis.get('trending_elements', [])
        viral_patterns = trend_analysis.get('viral_patterns', {})
        hashtag_trends = trend_analysis.get('hashtag_trends', [])
        
        print(f"   Trending Elements:")
        for element in trending_elements[:3]:
            print(f"      - {element['element']} (growth: +{element['usage_growth']}%)")
            print(f"        Engagement boost: +{element['engagement_boost']}%")
        
        print(f"   Viral Patterns:")
        print(f"      Optimal duration: {viral_patterns.get('optimal_duration', 'N/A')}")
        print(f"      Best posting times: {', '.join(viral_patterns.get('best_posting_times', []))}")
        
        print(f"   Trending Hashtags:")
        for hashtag in hashtag_trends[:3]:
            print(f"      {hashtag['hashtag']} (growth: +{hashtag['growth']}%, reach: {hashtag['reach']})")
        
        # Show optimization tips
        optimization_tips = trend_analysis.get('optimization_tips', [])
        if optimization_tips:
            print(f"   Optimization Tips:")
            for tip in optimization_tips[:3]:
                print(f"      • {tip}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 3. Generate AI-powered script
    print("\n3. ✍️ Generating AI script for productivity content...")
    try:
        script = await content.generate_video_script(
            topic="5 productivity tips for working from home",
            platform="tiktok",
            duration=60,
            style="educational",
            target_audience="young professionals working remotely"
        )
        
        print(f"   Script Details:")
        print(f"      Topic: {script['topic']}")
        print(f"      Platform: {script['platform']}")
        print(f"      Duration: {script['duration']} seconds")
        print(f"      Style: {script['style']}")
        
        print(f"   Script Sections:")
        sections = script['script_sections']
        for section_name, section_data in sections.items():
            print(f"      {section_name.title()} ({section_data['duration']}s):")
            print(f"         {section_data['content'][:80]}...")
        
        # Show optimization elements
        optimization = script['optimization_elements']
        print(f"   Optimization Elements:")
        print(f"      Hashtags: {', '.join(optimization['hashtags'][:5])}")
        print(f"      Best posting time: {optimization['posting_time']}")
        
        # Show production notes
        production_notes = script['production_notes']
        if production_notes:
            print(f"   Production Notes:")
            for note in production_notes[:3]:
                print(f"      • {note}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 4. Run content production workflow
    print("\n4. 🎬 Running content production workflow...")
    try:
        production_brief = {
            "niche": "productivity",
            "platform": "tiktok", 
            "target_audience": "young professionals",
            "content_count": 3,
            "duration_preference": 30,
            "style_preference": "educational",
            "budget": 500
        }
        
        production_result = await workflows.content_production_workflow(production_brief)
        
        print(f"   Production Workflow ID: {production_result['workflow_id']}")
        
        content_ideas = production_result['content_ideas']
        scripted_content = production_result['scripted_content']
        
        print(f"   Generated {len(content_ideas)} content ideas:")
        for i, idea in enumerate(content_ideas[:3], 1):
            print(f"      {i}. {idea['topic']}")
            print(f"         Trending score: {idea['trending_score']}")
            print(f"         Expected engagement boost: +{idea['expected_engagement_boost']}%")
        
        print(f"   Scripted {len(scripted_content)} pieces of content:")
        for i, content_item in enumerate(scripted_content, 1):
            complexity = content_item['production_complexity']
            print(f"      {i}. {content_item['idea']['topic']} (Complexity: {complexity})")
        
        # Show production recommendations
        prod_recs = production_result['production_recommendations']
        print(f"   Production Recommendations:")
        print(f"      Overall complexity: {prod_recs['overall_complexity']}")
        print(f"      Recommended crew size: {prod_recs['crew_requirements']['recommended']}")
        print(f"      Equipment needed: {len(prod_recs['equipment_checklist'])} items")
        
        # Show timeline and budget
        timeline = production_result['estimated_timeline']
        budget = production_result['budget_estimate']
        print(f"   Estimated Timeline:")
        print(f"      Total production days: {timeline['total_production_days']:.1f}")
        print(f"      Production schedule: {timeline['recommended_schedule']['production']}")
        print(f"   Estimated Budget: ${budget['total']:,.0f}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 5. Run social media monitoring workflow
    print("\n5. 👀 Running social media monitoring workflow...")
    try:
        monitoring_config = {
            "niche": "fitness",
            "platforms": ["tiktok", "instagram"],
            "username": "your_username",  # Replace with actual username
            "competitors": ["competitor1", "competitor2", "competitor3"],
            "monitoring_frequency": "daily"
        }
        
        monitoring_result = await workflows.social_media_monitoring_workflow(monitoring_config)
        
        print(f"   Monitoring Workflow ID: {monitoring_result['workflow_id']}")
        
        competitor_analysis = monitoring_result['competitor_analysis']
        content_opportunities = monitoring_result['content_opportunities']
        action_plan = monitoring_result['action_plan']
        
        print(f"   Competitor Analysis:")
        print(f"      Competitors analyzed: {competitor_analysis['competitors_analyzed']}")
        
        competitive_gaps = competitor_analysis.get('competitive_gaps', [])
        if competitive_gaps:
            print(f"      Competitive gaps found:")
            for gap in competitive_gaps[:2]:
                print(f"         - {gap}")
        
        print(f"   Content Opportunities ({len(content_opportunities)} found):")
        high_priority_opps = [opp for opp in content_opportunities if opp['priority'] == 'high']
        for opp in high_priority_opps[:2]:
            print(f"      [HIGH] {opp['opportunity']}")
            print(f"             Rationale: {opp['rationale']}")
        
        print(f"   Action Plan:")
        immediate_actions = action_plan['immediate_actions']
        this_week = action_plan['this_week']
        
        if immediate_actions:
            print(f"      Immediate Actions (next 3 days):")
            for action in immediate_actions:
                print(f"         • {action['action']}")
        
        if this_week:
            print(f"      This Week:")
            for action in this_week[:2]:
                print(f"         • {action['action']}")
        
        print(f"      Next monitoring: {monitoring_result['next_monitoring_date'][:10]}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    print(f"\n✅ Content creator example completed!")
    print(f"\n💡 Tips for content creators:")
    print(f"   - Regular performance analysis helps identify what works")
    print(f"   - Stay on top of trending topics and viral patterns")
    print(f"   - Use AI script generation to speed up content planning")
    print(f"   - Monitor competitors to find content gaps and opportunities")
    print(f"   - Plan content production workflows for consistent output")
    print(f"   - Track engagement patterns to optimize posting times")
    print(f"   - Experiment with different content styles based on trend data")

if __name__ == "__main__":
    asyncio.run(main())