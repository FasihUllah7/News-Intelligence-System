import feedparser
import requests
from datetime import datetime, timedelta
from dateutil import parser as date_parser
import time
import config

class NewsFetcher:
    """Fetches news articles from multiple RSS sources."""
    
    def __init__(self):
        self.sources = config.NEWS_SOURCES
        
    def fetch_articles(self, days=7, topic_filter='all'):
        """
        Fetch articles from all sources within the specified date range.
        
        Args:
            days (int): Number of days to look back
            topic_filter (str): Topic category to filter by ('all', 'technology', etc.)
            
        Returns:
            list: List of article dictionaries
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        all_articles = []
        
        # Filter sources by topic
        sources_to_fetch = self.sources
        if topic_filter != 'all':
            sources_to_fetch = [s for s in self.sources if s['category'] == topic_filter or s['category'] == 'general']
        
        print(f"Fetching news from {len(sources_to_fetch)} sources...")
        
        for source in sources_to_fetch:
            try:
                articles = self._fetch_from_source(source, cutoff_date)
                all_articles.extend(articles)
                print(f"✓ {source['name']}: {len(articles)} articles")
                time.sleep(0.5)  # Be nice to servers
            except Exception as e:
                print(f"✗ {source['name']}: Error - {str(e)}")
                continue
        
        print(f"\nTotal articles fetched: {len(all_articles)}")
        return all_articles
    
    def _fetch_from_source(self, source, cutoff_date):
        """Fetch and parse articles from a single RSS source."""
        articles = []
        
        # Set user agent to avoid blocking
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        try:
            # Fetch RSS feed
            response = requests.get(source['url'], headers=headers, timeout=10)
            response.raise_for_status()
            
            # Parse feed
            feed = feedparser.parse(response.content)
            
            # Debug logging
            if not feed.entries:
                return articles  # No entries found
            
            for entry in feed.entries:
                try:
                    # Parse publication date
                    pub_date = self._parse_date(entry)
                    
                    # Skip if too old (lenient - allow up to 30 days)
                    # Make both datetimes timezone-naive for comparison
                    if pub_date:
                        # Remove timezone info for comparison
                        pub_date_naive = pub_date.replace(tzinfo=None) if pub_date.tzinfo else pub_date
                        now_naive = datetime.now()
                        days_old = (now_naive - pub_date_naive).days
                        if days_old > 30:
                            continue
                    
                    # Extract article data
                    article = {
                        'title': entry.get('title', 'No title'),
                        'description': entry.get('summary', entry.get('description', '')),
                        'url': entry.get('link', ''),
                        'published': pub_date.isoformat() if pub_date else datetime.now().isoformat(),
                        'source': source['name'],
                        'category': source['category']
                    }
                    
                    articles.append(article)
                    
                except Exception as e:
                    # Skip problematic entries
                    continue
                    
        except requests.RequestException as e:
            raise Exception(f"Network error: {str(e)}")
        
        return articles
    
    def _parse_date(self, entry):
        """Parse publication date from RSS entry."""
        date_fields = ['published', 'updated', 'created']
        
        for field in date_fields:
            if hasattr(entry, field):
                try:
                    date_str = getattr(entry, field)
                    return date_parser.parse(date_str)
                except:
                    continue
        
        # If no date found, use current time
        return datetime.now()

if __name__ == "__main__":
    # Test the fetcher
    fetcher = NewsFetcher()
    articles = fetcher.fetch_articles(days=3, topic_filter='all')
    
    print(f"\nSample articles:")
    for article in articles[:3]:
        print(f"\n{article['source']}: {article['title']}")
        print(f"Published: {article['published']}")
