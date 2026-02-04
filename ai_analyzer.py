from openai import OpenAI
import time
import config

class AIAnalyzer:
    """Generates AI-powered summaries and situation briefings using OpenAI GPT-4."""
    
    def __init__(self):
        if not config.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not found. Please set it in .env file")
        
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.model = config.OPENAI_MODEL
    
    def analyze_stories(self, stories, days=7):
        """
        Generate summaries for each story and an overall situation briefing.
        
        Args:
            stories (list): List of story dictionaries
            days (int): Number of days covered
            
        Returns:
            dict: Analysis results with story summaries and overall briefing
        """
        print(f"\nAnalyzing {len(stories)} stories with OpenAI {self.model}...")
        
        # Generate summary for each story
        story_summaries = []
        for i, story in enumerate(stories, 1):
            print(f"Analyzing story {i}/{len(stories)}...", end=' ')
            try:
                summary = self._summarize_story(story)
                story_summaries.append({
                    'headline': story['headline'],
                    'summary': summary,
                    'article_count': story['article_count'],
                    'articles': story['articles']
                })
                print("✓")
                time.sleep(config.RATE_LIMIT_DELAY)  # Rate limiting
            except Exception as e:
                print(f"✗ Error: {str(e)}")
                # Fallback to simple concatenation
                story_summaries.append({
                    'headline': story['headline'],
                    'summary': story['articles'][0]['description'][:200] + "...",
                    'article_count': story['article_count'],
                    'articles': story['articles']
                })
        
        # Generate overall situation briefing
        print("Generating overall situation briefing...", end=' ')
        try:
            overall_briefing = self._generate_situation_briefing(story_summaries, days)
            print("✓")
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            overall_briefing = "Unable to generate overall briefing at this time."
        
        return {
            'situation_overview': overall_briefing,
            'major_stories': story_summaries,
            'days_covered': days,
            'total_stories': len(story_summaries)
        }
    
    def _summarize_story(self, story):
        """
        Generate a concise summary for a single story using OpenAI.
        
        Uses the per-story summarization prompt as specified.
        """
        # Prepare article list (limit to top 3-5 articles)
        article_texts = []
        for i, article in enumerate(story['articles'][:5], 1):
            article_texts.append(
                f"Article {i} ({article['source']}):\n"
                f"Title: {article['title']}\n"
                f"Content: {article['description'][:400]}"
            )
        
        articles_combined = "\n\n".join(article_texts)
        
        # Per-Story Summarization Prompt (as specified)
        system_prompt = """You are a professional news analyst. Given several related news articles about the same event, write a neutral 2–3 sentence summary that explains what happened, who is involved, and why it matters. Avoid opinions or speculation. Write in a concise executive briefing tone."""
        
        user_prompt = f"""Related news articles about the same story:

{articles_combined}

Write a 2-3 sentence summary."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3,
                max_tokens=200
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"\nOpenAI API Error: {str(e)}")
            raise
    
    def _generate_situation_briefing(self, story_summaries, days):
        """
        Generate an overall situation briefing from all stories using OpenAI.
        
        Uses the situation synthesis prompt as specified.
        """
        # Prepare story summaries (limit to top 10 stories)
        story_texts = []
        for i, story in enumerate(story_summaries[:10], 1):
            story_texts.append(
                f"{i}. {story['headline']}\n"
                f"   Summary: {story['summary']}"
            )
        
        stories_combined = "\n\n".join(story_texts)
        
        # Situation Synthesis Prompt (as specified)
        system_prompt = """You are a senior intelligence analyst preparing a situation briefing for leadership. Given multiple major story summaries from the selected date range, write a 4–5 sentence situation overview that identifies key developments, emerging trends, connections between stories, and strategic context. Be concise, neutral, and insight-focused."""
        
        user_prompt = f"""Major story summaries from the last {days} days:

{stories_combined}

Write a 4-5 sentence situation overview."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.4,
                max_tokens=300
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"\nOpenAI API Error: {str(e)}")
            raise

if __name__ == "__main__":
    # Test AI analyzer
    from news_fetcher import NewsFetcher
    from story_clustering import StoryClustering
    
    print("\n" + "="*80)
    print("TESTING AI ANALYZER WITH OPENAI GPT-4")
    print("="*80)
    
    fetcher = NewsFetcher()
    articles = fetcher.fetch_articles(days=3, topic_filter='all')
    
    clustering = StoryClustering()
    stories = clustering.cluster_articles(articles)
    
    analyzer = AIAnalyzer()
    results = analyzer.analyze_stories(stories[:5], days=3)  # Test with top 5 stories
    
    print("\n" + "="*80)
    print("SITUATION BRIEFING")
    print("="*80)
    print(f"\n{results['situation_overview']}\n")
    
    print("\nMAJOR STORIES:")
    for i, story in enumerate(results['major_stories'], 1):
        print(f"\n{i}. {story['headline']}")
        print(f"   {story['summary']}")
