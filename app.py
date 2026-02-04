from flask import Flask, render_template, request, jsonify
from news_fetcher import NewsFetcher
from story_clustering import StoryClustering
from ai_analyzer import AIAnalyzer
import traceback

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the main web interface."""
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze():
    """
    Main API endpoint for news analysis.
    
    Expected JSON payload:
    {
        "days": 7,
        "topic": "all"
    }
    
    Returns:
    {
        "success": true,
        "data": {
            "situation_overview": "...",
            "major_stories": [...],
            "days_covered": 7,
            "total_stories": 10
        }
    }
    """
    try:
        # Parse request
        data = request.get_json()
        days = int(data.get('days', 7))
        topic = data.get('topic', 'all').lower()
        
        # Validate inputs
        if days < 1 or days > 30:
            return jsonify({
                'success': False,
                'error': 'Days must be between 1 and 30'
            }), 400
        
        print(f"\n{'='*80}")
        print(f"NEW ANALYSIS REQUEST: {days} days, topic: {topic}")
        print(f"{'='*80}\n")
        
        # Step 1: Fetch news articles
        fetcher = NewsFetcher()
        articles = fetcher.fetch_articles(days=days, topic_filter=topic)
        
        if len(articles) == 0:
            return jsonify({
                'success': False,
                'error': 'No articles found for the specified criteria'
            }), 404
        
        # Step 2: Cluster into stories
        clustering = StoryClustering()
        stories = clustering.cluster_articles(articles)
        
        # Step 3: AI analysis
        analyzer = AIAnalyzer()
        results = analyzer.analyze_stories(stories, days=days)
        
        print(f"\n{'='*80}")
        print("ANALYSIS COMPLETE")
        print(f"{'='*80}\n")
        
        return jsonify({
            'success': True,
            'data': results
        })
        
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': f'Configuration error: {str(e)}'
        }), 500
    except Exception as e:
        print(f"Error: {str(e)}")
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        }), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'News Intelligence System'
    })

if __name__ == '__main__':
    print("\n" + "="*80)
    print("AI-POWERED NEWS AGGREGATION AND SITUATION ANALYSIS SYSTEM")
    print("="*80)
    print("\nStarting server...")
    print("Access the application at: http://localhost:5000")
    print("\nPress CTRL+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
