from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import DBSCAN
import numpy as np
import config

class StoryClustering:
    """Groups related articles into major stories using TF-IDF and clustering."""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=1
        )
    
    def cluster_articles(self, articles):
        """
        Cluster articles into major stories.
        
        Args:
            articles (list): List of article dictionaries
            
        Returns:
            list: List of story dictionaries, each containing grouped articles
        """
        if len(articles) < 2:
            # If too few articles, treat each as its own story
            return [{'articles': [article], 'headline': article['title']} for article in articles]
        
        # Combine title and description for better matching
        texts = [f"{article['title']} {article['description']}" for article in articles]
        
        # Vectorize articles
        try:
            tfidf_matrix = self.vectorizer.fit_transform(texts)
        except Exception as e:
            print(f"Vectorization error: {e}")
            # Fallback: treat each article as separate story
            return [{'articles': [article], 'headline': article['title']} for article in articles]
        
        # Compute similarity matrix
        similarity_matrix = cosine_similarity(tfidf_matrix)
        
        # Convert similarity to distance for clustering
        # Clip to [0, 1] to avoid negative values due to floating point errors
        distance_matrix = np.clip(1 - similarity_matrix, 0, 1)
        
        # Apply DBSCAN clustering
        clustering = DBSCAN(
            eps=1 - config.SIMILARITY_THRESHOLD,
            min_samples=config.MIN_CLUSTER_SIZE,
            metric='precomputed'
        )
        
        labels = clustering.fit_predict(distance_matrix)
        
        # Group articles by cluster
        stories = self._group_by_cluster(articles, labels)
        
        print(f"Clustered {len(articles)} articles into {len(stories)} major stories")
        
        return stories
    
    def _group_by_cluster(self, articles, labels):
        """Group articles by their cluster labels."""
        clusters = {}
        
        for idx, label in enumerate(labels):
            if label not in clusters:
                clusters[label] = []
            clusters[label].append(articles[idx])
        
        # Convert to story format
        stories = []
        for label, cluster_articles in clusters.items():
            # Sort by publication date (most recent first)
            cluster_articles.sort(
                key=lambda x: x['published'],
                reverse=True
            )
            
            # Limit articles per story
            cluster_articles = cluster_articles[:config.MAX_ARTICLES_PER_STORY]
            
            # Use the most recent article's title as headline
            headline = cluster_articles[0]['title']
            
            stories.append({
                'headline': headline,
                'articles': cluster_articles,
                'article_count': len(cluster_articles)
            })
        
        # Sort stories by number of articles (major stories first)
        stories.sort(key=lambda x: x['article_count'], reverse=True)
        
        return stories

if __name__ == "__main__":
    # Test clustering
    from news_fetcher import NewsFetcher
    
    fetcher = NewsFetcher()
    articles = fetcher.fetch_articles(days=2, topic_filter='all')
    
    clustering = StoryClustering()
    stories = clustering.cluster_articles(articles)
    
    print(f"\nMajor Stories:")
    for i, story in enumerate(stories[:5], 1):
        print(f"\n{i}. {story['headline']}")
        print(f"   Articles: {story['article_count']}")
        for article in story['articles']:
            print(f"   - {article['source']}")
