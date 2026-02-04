# AI-Powered News Aggregation and Situation Analysis System
## System Architecture Document

## Executive Summary

This system is a production-ready news intelligence platform designed for live demonstration at AI hackathons. It aggregates real-time news from multiple RSS sources, clusters related articles into major stories, and generates professional analyst-style situation briefings using OpenAI GPT-4.

**Key Principle**: Think like an analyst, not a scraper. Optimize for insight, coherence, and comprehension.

---

## System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Web Browser (User)                      │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTP
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Flask Web Application                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   index.html │  │   style.css  │  │  script.js   │      │
│  │  (Template)  │  │   (Modern    │  │  (Frontend   │      │
│  │              │  │    Design)   │  │    Logic)    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└───────────────────────────┬─────────────────────────────────┘
                            │ /api/analyze
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     Flask API Backend                        │
│                        (app.py)                              │
└───────────┬─────────────────┬─────────────────┬─────────────┘
            │                 │                 │
            ▼                 ▼                 ▼
┌───────────────────┐ ┌──────────────┐ ┌─────────────────┐
│  News Fetcher     │ │   Story      │ │  AI Analyzer    │
│                   │ │  Clustering  │ │                 │
│ - RSS parsing     │ │              │ │ - Per-story     │
│ - Date filtering  │ │ - TF-IDF     │ │   summarization │
│ - Multi-source    │ │ - DBSCAN     │ │ - Situation     │
│   aggregation     │ │ - Grouping   │ │   synthesis     │
└─────────┬─────────┘ └──────┬───────┘ └────────┬────────┘
          │                  │                  │
          ▼                  │                  ▼
┌───────────────────┐        │         ┌─────────────────┐
│  RSS Feeds        │        │         │  OpenAI GPT-4   │
│                   │        │         │                 │
│ - BBC News        │        │         │ - gpt-4o        │
│ - Reuters         │        │         │ - gpt-4-turbo   │
│ - TechCrunch      │        │         │ - gpt-4         │
│ - BBC Tech/Biz    │        │         └─────────────────┘
│ - BBC Politics    │        │
│ - BBC Health      │        │
└───────────────────┘        │
                             ▼
                    ┌─────────────────┐
                    │  Clustered      │
                    │  Stories        │
                    └─────────────────┘
```

---

## Module Breakdown

### 1. **app.py** - Flask Application & API

**Purpose**: Main web server and API endpoint handler

**Key Components**:
- `GET /` - Serves the web interface
- `POST /api/analyze` - Main analysis endpoint
- `GET /api/health` - Health check endpoint

**Request Flow**:
1. Receives JSON request with `days` and `topic` parameters
2. Validates inputs (days: 1-30, topic: valid category)
3. Orchestrates the pipeline: Fetch → Cluster → Analyze
4. Returns structured JSON response

**Response Format**:
```json
{
  "success": true,
  "data": {
    "situation_overview": "4-5 sentence executive briefing",
    "major_stories": [
      {
        "headline": "Story headline",
        "summary": "2-3 sentence summary",
        "article_count": 3,
        "articles": [...]
      }
    ],
    "days_covered": 7,
    "total_stories": 10
  }
}
```

---

### 2. **news_fetcher.py** - RSS Feed Aggregation

**Purpose**: Fetch and normalize news articles from multiple RSS sources

**Algorithm**:
1. Filter sources by topic category
2. For each source:
   - Fetch RSS feed with proper headers
   - Parse using `feedparser`
   - Extract: title, description, URL, published date, source
   - Filter by date range (cutoff_date)
3. Return normalized article list

**Key Features**:
- Graceful error handling (skip failed sources)
- Rate limiting (0.5s delay between sources)
- Date parsing with fallback
- User-agent spoofing to avoid blocking

**Data Structure**:
```python
{
  'title': str,
  'description': str,
  'url': str,
  'published': ISO datetime,
  'source': str,
  'category': str
}
```

---

### 3. **story_clustering.py** - Article Grouping

**Purpose**: Group related articles into major stories using ML clustering

**Algorithm**:
1. **Vectorization**: Combine title + description, apply TF-IDF
   - Max features: 1000
   - N-grams: (1, 2)
   - Stop words: English
   
2. **Similarity**: Compute cosine similarity matrix

3. **Clustering**: Apply DBSCAN
   - Distance metric: 1 - cosine_similarity
   - Epsilon: 1 - SIMILARITY_THRESHOLD (default 0.3)
   - Min samples: MIN_CLUSTER_SIZE (default 2)

4. **Grouping**:
   - Group articles by cluster label
   - Sort by publication date (most recent first)
   - Limit to MAX_ARTICLES_PER_STORY (5)
   - Use most recent article's title as headline

5. **Ranking**: Sort stories by article count (major stories first)

**Why DBSCAN?**
- Handles noise (outlier articles)
- No need to specify number of clusters
- Density-based (natural story grouping)

---

### 4. **ai_analyzer.py** - OpenAI GPT-4 Analysis

**Purpose**: Generate AI-powered summaries and situation briefings

**Two-Stage Prompting Strategy**:

#### Stage 1: Per-Story Summarization

**System Prompt**:
> "You are a professional news analyst. Given several related news articles about the same event, write a neutral 2–3 sentence summary that explains what happened, who is involved, and why it matters. Avoid opinions or speculation. Write in a concise executive briefing tone."

**User Prompt**:
```
Related news articles about the same story:

Article 1 (BBC News):
Title: [title]
Content: [description]

Article 2 (Reuters):
...

Write a 2-3 sentence summary.
```

**Parameters**:
- Model: `gpt-4o` (or `gpt-4-turbo`, `gpt-4`)
- Temperature: 0.3 (low for consistency)
- Max tokens: 200

#### Stage 2: Situation Synthesis

**System Prompt**:
> "You are a senior intelligence analyst preparing a situation briefing for leadership. Given multiple major story summaries from the selected date range, write a 4–5 sentence situation overview that identifies key developments, emerging trends, connections between stories, and strategic context. Be concise, neutral, and insight-focused."

**User Prompt**:
```
Major story summaries from the last 7 days:

1. [Headline]
   Summary: [AI-generated summary]

2. [Headline]
   Summary: [AI-generated summary]

...

Write a 4-5 sentence situation overview.
```

**Parameters**:
- Model: `gpt-4o`
- Temperature: 0.4 (slightly higher for synthesis)
- Max tokens: 300

**Error Handling**:
- Retry logic for API failures
- Rate limiting (1s delay between calls)
- Fallback to article description if AI fails

---

### 5. **config.py** - Configuration Management

**Purpose**: Centralized configuration for all modules

**Key Settings**:
- `OPENAI_API_KEY`: From environment variable
- `OPENAI_MODEL`: Default `gpt-4o`
- `NEWS_SOURCES`: List of RSS feed URLs with categories
- `MIN_CLUSTER_SIZE`: Minimum articles per story (2)
- `SIMILARITY_THRESHOLD`: TF-IDF threshold (0.3)
- `MAX_ARTICLES_PER_STORY`: Limit per cluster (5)
- `RATE_LIMIT_DELAY`: Seconds between API calls (1)

---

## Frontend Architecture

### **index.html** - Web Interface

**Structure**:
1. **Header**: Logo, tagline
2. **Control Panel**: Date range picker, topic filter, submit button
3. **Loading State**: Animated spinner with progress steps
4. **Error State**: Error message with retry button
5. **Results**:
   - Situation overview (highlighted card)
   - Major stories (expandable cards)
   - Source attribution

### **style.css** - Premium Design System

**Design Principles**:
- Dark mode with vibrant accents
- Glassmorphism effects
- Smooth animations (fade-in, slide-up)
- Card-based layout
- Responsive design

**Color Palette**:
- Primary: `#6366f1` (Indigo)
- Secondary: `#8b5cf6` (Purple)
- Accent: `#ec4899` (Pink)
- Background: `#0f172a` (Dark slate)
- Text: `#f1f5f9` (Light)

**Typography**: Inter font family

### **script.js** - Frontend Logic

**Key Functions**:
- `performAnalysis()`: API call handler
- `showLoading()`: Display loading state
- `animateLoadingSteps()`: Animate progress
- `displayResults()`: Render analysis results
- `createStoryCard()`: Build story card HTML

---

## Data Flow

### End-to-End Request Flow

```
1. User Input
   ↓
   [Date Range: 7 days, Topic: Technology]
   
2. Frontend (script.js)
   ↓
   POST /api/analyze
   { "days": 7, "topic": "technology" }
   
3. Flask Backend (app.py)
   ↓
   Validate inputs
   
4. News Fetcher (news_fetcher.py)
   ↓
   Fetch from BBC Tech, TechCrunch, etc.
   Filter by date (last 7 days)
   ↓
   [50 articles]
   
5. Story Clustering (story_clustering.py)
   ↓
   TF-IDF vectorization
   DBSCAN clustering
   ↓
   [8 major stories]
   
6. AI Analyzer (ai_analyzer.py)
   ↓
   For each story:
     - Call OpenAI GPT-4 (per-story prompt)
     - Generate 2-3 sentence summary
   ↓
   Call OpenAI GPT-4 (situation synthesis prompt)
   Generate 4-5 sentence overview
   ↓
   {
     "situation_overview": "...",
     "major_stories": [...]
   }
   
7. Flask Backend (app.py)
   ↓
   Return JSON response
   
8. Frontend (script.js)
   ↓
   Display results with animations
   
9. User sees:
   - Executive briefing
   - 8 major stories with summaries
   - Source links
```

---

## Optimization Strategies

### 1. **Live Demo Stability**
- Graceful error handling at every stage
- Fallback summaries if AI fails
- Rate limiting to avoid API throttling
- Timeout handling for RSS feeds

### 2. **Performance**
- Parallel RSS fetching (with delays)
- Limit articles per story (5 max)
- Limit stories analyzed (10 max)
- Efficient TF-IDF with max_features=1000

### 3. **Quality**
- Low temperature for consistency (0.3-0.4)
- Specific prompts with clear instructions
- Neutral tone enforcement
- Source attribution for transparency

### 4. **User Experience**
- Loading animations with progress steps
- Clear error messages
- Responsive design
- Premium aesthetics

---

## Deployment Checklist

### Pre-Demo Setup
1. ✅ Install dependencies: `pip install -r requirements.txt`
2. ✅ Create `.env` file with `OPENAI_API_KEY`
3. ✅ Test RSS feeds are accessible
4. ✅ Test OpenAI API key is valid
5. ✅ Run end-to-end test: `python ai_analyzer.py`

### Live Demo
1. ✅ Start server: `python app.py`
2. ✅ Open browser: `http://localhost:5000`
3. ✅ Test scenarios:
   - Last 7 days, All topics
   - Last 3 days, Technology
   - Last 14 days, Politics

### Evaluation Criteria
- ✅ **Reliability**: Works with live data, no crashes
- ✅ **Intelligence**: Summaries are coherent and insightful
- ✅ **Clarity**: UI is professional and easy to understand
- ✅ **Speed**: Analysis completes in <30 seconds
- ✅ **Transparency**: Source attribution visible

---

## Technical Decisions & Rationale

### Why OpenAI GPT-4?
- Superior summarization quality
- Reliable API with good uptime
- Flexible prompting capabilities
- Industry-standard for production AI

### Why DBSCAN over K-Means?
- No need to specify cluster count
- Handles outlier articles naturally
- Density-based grouping matches story logic

### Why TF-IDF over Embeddings?
- Faster computation
- No external model dependencies
- Sufficient for news similarity
- Explainable results

### Why Flask over FastAPI?
- Simpler for demo purposes
- Built-in template rendering
- Easier to understand for evaluators
- Sufficient performance for demo scale

---

## Future Enhancements (Out of Scope)

- Real-time streaming updates
- Multi-language support
- Sentiment analysis
- Entity extraction (people, places, organizations)
- Historical trend analysis
- Email/Slack briefing delivery
- Custom RSS source addition via UI

---

**Built for excellence. Optimized for live evaluation.**
