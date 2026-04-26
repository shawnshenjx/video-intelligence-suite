#!/usr/bin/env python3
"""
Media Company Example - Video Intelligence Suite

This example demonstrates how media companies can use the Video Intelligence Suite
for video library management, content organization, and analytics.
"""

import asyncio
import os
from video_intelligence_suite import MediaIntelligence, VideoWorkflows

async def main():
    """Example media company workflow using Video Intelligence Suite."""
    
    # Initialize with both V1 and V2 API keys
    api_key = os.getenv("MEMORIES_API_KEY")  # V2 API key
    v1_api_key = os.getenv("MEMORIES_V1_API_KEY")  # V1 API key for uploads
    
    if not api_key:
        print("⚠️  Please set MEMORIES_API_KEY environment variable")
        return
    
    media = MediaIntelligence(api_key=api_key, v1_api_key=v1_api_key)
    workflows = VideoWorkflows(api_key=api_key, v1_api_key=v1_api_key)
    
    print("🎬 Media Company Example - Video Intelligence Suite")
    print("=" * 60)
    
    # 1. Upload and index a video (requires V1 API key)
    print("\n1. 📤 Uploading and indexing video...")
    if v1_api_key:
        try:
            # Example upload (you would replace with actual file path)
            upload_result = await media.upload_and_index_video(
                # file_path="/path/to/your/training_video.mp4",  # Local file
                url="https://youtube.com/watch?v=example123",  # Or URL
                metadata={
                    "title": "Q4 Training Session",
                    "description": "Quarterly training for sales team",
                    "tags": ["training", "sales", "q4"],
                    "category": "training"
                },
                auto_categorize=True,
                generate_summary=True
            )
            
            print(f"   Upload Status: {upload_result['upload_status']}")
            print(f"   Media ID: {upload_result['media_id']}")
            print(f"   Category: {upload_result['metadata']['category']}")
            if upload_result.get('summary'):
                print(f"   AI Summary: {upload_result['summary'][:100]}...")
        
        except Exception as e:
            print(f"   Upload demo (requires V1 API key): {e}")
    else:
        print("   Skipping upload demo (V1 API key not provided)")
    
    # 2. Search video library
    print("\n2. 🔍 Searching video library...")
    try:
        search_results = await media.search_video_library(
            query="training materials",
            filters={
                "category": "training",
                "date_range": "last_month",
                "duration": "5-30 minutes"
            },
            sort_by="relevance",
            limit=10
        )
        
        print(f"   Found {search_results['total_results']} videos")
        print(f"   Search query: '{search_results['query']}'")
        print(f"   Sort by: {search_results['sort_by']}")
        
        # Show top results
        results = search_results.get('results', [])
        if results:
            print(f"   Top Results:")
            for i, result in enumerate(results[:3], 1):
                title = result.get('title', 'Untitled')
                duration = result.get('duration', 'Unknown')
                category = result.get('category', 'Uncategorized')
                print(f"      {i}. {title}")
                print(f"         Duration: {duration} | Category: {category}")
        
        # Show search facets
        facets = search_results.get('facets', {})
        if facets.get('categories'):
            print(f"   Categories found: {list(facets['categories'].keys())}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 3. Create video collection
    print("\n3. 📚 Creating video collection...")
    try:
        collection = await media.create_video_collection(
            name="Sales Training Collection",
            description="Comprehensive sales training materials for new hires",
            search_criteria={
                "query": "sales training onboarding",
                "filters": {
                    "category": "training",
                    "tags": ["sales"]
                },
                "limit": 20
            }
        )
        
        print(f"   Collection ID: {collection['id']}")
        print(f"   Collection Name: {collection['name']}")
        print(f"   Video Count: {collection['video_count']}")
        print(f"   Auto-updating: {collection['auto_update']}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 4. Generate library analytics report
    print("\n4. 📊 Generating library analytics...")
    try:
        analytics_report = await media.generate_video_report(
            timeframe="last_30_days",
            include_analytics=True,
            include_recommendations=True
        )
        
        overview = analytics_report['library_overview']
        usage = analytics_report.get('usage_analytics', {})
        content = analytics_report['content_analytics']
        
        print(f"   Library Overview:")
        print(f"      Total videos: {overview['total_videos']}")
        print(f"      Total duration: {overview['total_duration']}")
        print(f"      Storage used: {overview['storage_used']}")
        print(f"      Recent uploads: {overview['recent_uploads']}")
        
        if usage:
            print(f"   Usage Analytics (last 30 days):")
            print(f"      Total views: {usage['total_views']:,}")
            print(f"      Unique viewers: {usage['unique_viewers']}")
            print(f"      Avg watch time: {usage['avg_watch_time']}")
        
        print(f"   Content Analytics:")
        print(f"      Top topics: {[topic['topic'] for topic in content['top_topics'][:3]]}")
        print(f"      Average duration: {content['content_quality']['average_duration']}")
        print(f"      Completion rate: {content['content_quality']['completion_rate']}")
        
        # Show recommendations
        recommendations = analytics_report.get('recommendations', [])
        if recommendations:
            print(f"   Optimization Recommendations:")
            for rec in recommendations[:2]:
                print(f"      - {rec['recommendation']}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 5. Set up automated workflows
    print("\n5. ⚙️ Setting up automated workflows...")
    try:
        workflow_setup = await media.setup_automated_workflows([
            {
                "type": "auto_categorization",
                "rules": [
                    {"keyword": "training", "category": "training"},
                    {"keyword": "meeting", "category": "meetings"},
                    {"keyword": "demo", "category": "product_demos"}
                ]
            },
            {
                "type": "content_monitoring",
                "frequency": "daily",
                "categories": ["training", "meetings"],
                "webhook_url": "https://your-company.com/webhook/content-updates"
            },
            {
                "type": "summary_generation",
                "min_duration": 600,  # 10 minutes
                "summary_length": "medium"
            }
        ])
        
        print(f"   Workflows configured: {workflow_setup['workflows_configured']}")
        print(f"   Successful: {workflow_setup['successful']}")
        print(f"   Failed: {workflow_setup['failed']}")
        
        active_workflows = workflow_setup.get('workflows', [])
        if active_workflows:
            print(f"   Active Workflows:")
            for workflow in active_workflows:
                if workflow.get('status') == 'active':
                    print(f"      - {workflow['type'].replace('_', ' ').title()}: {workflow['description']}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    # 6. Run complete library management workflow
    print("\n6. 🚀 Running complete library management workflow...")
    try:
        library_config = {
            "organization_strategy": "by_department_and_date",
            "categorization_rules": [
                {"patterns": ["training", "tutorial", "onboard"], "category": "training"},
                {"patterns": ["meeting", "standup", "sync"], "category": "meetings"},
                {"patterns": ["demo", "product", "feature"], "category": "product_demos"}
            ],
            "metadata_enhancement": True,
            "duplicate_detection": True,
            "quality_assessment": True
        }
        
        workflow_result = await workflows.video_library_management_workflow(library_config)
        
        print(f"   Workflow ID: {workflow_result['workflow_id']}")
        
        organization = workflow_result['organization_results']
        metadata = workflow_result['metadata_enhancement']
        
        print(f"   Organization Results:")
        print(f"      Videos processed: {organization['videos_processed']}")
        print(f"      Categories created: {organization['categories_created']}")
        print(f"      Videos recategorized: {organization['videos_recategorized']}")
        print(f"      Organization score: {organization['organization_score']}/10")
        
        print(f"   Metadata Enhancement:")
        print(f"      Videos analyzed: {metadata['videos_analyzed']}")
        print(f"      Summaries generated: {metadata['summaries_generated']}")
        print(f"      Tags suggested: {metadata['tags_suggested']}")
        
        # Show optimization recommendations
        opt_recs = workflow_result['optimization_recommendations']
        if opt_recs:
            print(f"   Optimization Recommendations:")
            for rec in opt_recs[:2]:
                priority = rec.get('priority', 'medium').upper()
                print(f"      [{priority}] {rec['recommendation']}")
                print(f"               {rec.get('details', '')}")
    
    except Exception as e:
        print(f"   Error: {e}")
    
    print(f"\n✅ Media company example completed!")
    print(f"\n💡 Tips for media companies:")
    print(f"   - Set up automated categorization rules for consistent organization")
    print(f"   - Use AI-generated summaries to improve content discoverability")
    print(f"   - Create collections for different departments and use cases")
    print(f"   - Monitor usage analytics to understand content effectiveness")
    print(f"   - Implement automated workflows to scale video management")
    print(f"   - Regular library audits help identify optimization opportunities")

if __name__ == "__main__":
    asyncio.run(main())