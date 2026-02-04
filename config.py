import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
OPENAI_MODEL = 'gpt-4o'  # or 'gpt-4-turbo', 'gpt-4'

# News Sources Configuration
NEWS_SOURCES = [
    {
        'name': 'BBC News',
        'url': 'http://feeds.bbci.co.uk/news/world/rss.xml',
        'category': 'general'
    },
    {
        'name': 'TechCrunch',
        'url': 'https://techcrunch.com/feed/',
        'category': 'technology'
    },
    {
        'name': 'BBC Technology',
        'url': 'http://feeds.bbci.co.uk/news/technology/rss.xml',
        'category': 'technology'
    },
    {
        'name': 'BBC Business',
        'url': 'http://feeds.bbci.co.uk/news/business/rss.xml',
        'category': 'economy'
    },
    {
        'name': 'BBC Politics',
        'url': 'http://feeds.bbci.co.uk/news/politics/rss.xml',
        'category': 'politics'
    },
    {
        'name': 'BBC Health',
        'url': 'http://feeds.bbci.co.uk/news/health/rss.xml',
        'category': 'health'
    },
    {
        'name': 'Ars Technica',
        'url': 'https://feeds.arstechnica.com/arstechnica/index',
        'category': 'technology'
    },
    {
        'name': 'The Verge',
        'url': 'https://www.theverge.com/rss/index.xml',
        'category': 'technology'
    }
]

# Clustering Configuration
MIN_CLUSTER_SIZE = 2  # Minimum articles to form a story
SIMILARITY_THRESHOLD = 0.3  # TF-IDF similarity threshold

# AI Configuration
MAX_ARTICLES_PER_STORY = 5  # Maximum articles to include in story summary
RATE_LIMIT_DELAY = 1  # Seconds between API calls

# Topic Categories
TOPIC_CATEGORIES = [
    'all',
    'technology',
    'politics',
    'economy',
    'health',
    'general'
]
