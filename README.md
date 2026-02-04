# AI-Powered News Aggregation and Situation Analysis System

An intelligent news analysis platform that aggregates live news from multiple global sources, clusters related articles into major stories, and generates professional analyst-style situation briefings using AI.

![System Status](https://img.shields.io/badge/status-production%20ready-brightgreen)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## 🎯 Features

- **Live News Aggregation**: Fetches real-time news from BBC, Reuters, TechCrunch, and other RSS sources
- **Intelligent Clustering**: Groups related articles into major stories using TF-IDF and DBSCAN
- **AI-Powered Analysis**: Generates concise summaries and executive briefings using OpenAI GPT-4
- **Professional UI**: Modern, responsive web interface with dark mode and premium aesthetics
- **Flexible Filtering**: Filter by date range (1-30 days) and topic (Technology, Politics, Economy, Health)
- **Source Attribution**: Full transparency with links to original articles

## 🏗️ System Architecture

```
┌─────────────────┐
│   Web UI        │
│  (Flask + JS)   │
└────────┬────────┘
         │
    ┌────▼────┐
    │  Flask  │
    │   API   │
    └────┬────┘
         │
    ┌────┴────────────────────┐
    │                         │
┌───▼──────┐         ┌───────▼────────┐
│  News    │         │  Story         │
│ Fetcher  │────────▶│  Clustering    │
└──────────┘         └───────┬────────┘
                             │
                     ┌───────▼────────┐
                     │  AI Analyzer   │
                     │  (OpenAI API)  │
                     └────────────────┘
```

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key (GPT-4 access required)
- Internet connection for RSS feeds

## 🚀 Quick Start

### 1. Clone or Navigate to Project

```bash
cd e:\project2
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

1. Get your OpenAI API key from: https://platform.openai.com/api-keys
2. Create a `.env` file in the project root:

```bash
copy .env.example .env
```

3. Edit `.env` and add your API key:

```
OPENAI_API_KEY=your_actual_api_key_here
```

### 4. Run the Application

```bash
python app.py
```

The application will start at: **http://localhost:5000**

## 📖 Usage

1. **Open the Web Interface**: Navigate to `http://localhost:5000` in your browser
2. **Configure Analysis**:
   - Select time range (1-30 days)
   - Choose topic filter (All, Technology, Politics, Economy, Health)
3. **Generate Briefing**: Click "Generate Briefing" button
4. **Review Results**:
   - Read the executive situation briefing
   - Explore major stories with AI-generated summaries
   - Click article links to read full sources

## 🗂️ Project Structure

```
project2/
├── app.py                  # Flask application & API endpoints
├── news_fetcher.py         # RSS feed aggregation module
├── story_clustering.py     # Article clustering logic
├── ai_analyzer.py          # AI summarization & briefing
├── config.py               # Configuration & settings
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── templates/
│   └── index.html          # Web interface
├── static/
│   ├── style.css           # Premium styling
│   └── script.js           # Frontend logic
└── README.md               # This file
```

## 🔧 Configuration

### News Sources

Edit `config.py` to add/remove news sources:

```python
NEWS_SOURCES = [
    {
        'name': 'BBC News',
        'url': 'http://feeds.bbci.co.uk/news/rss.xml',
        'category': 'general'
    },
    # Add more sources...
]
```

### Clustering Parameters

Adjust clustering sensitivity in `config.py`:

```python
MIN_CLUSTER_SIZE = 2           # Minimum articles per story
SIMILARITY_THRESHOLD = 0.3     # TF-IDF similarity threshold
```

## 🤖 AI Prompt Design

### Per-Story Summarization

Prompt: *"You are a professional news analyst. Given several related news articles about the same event, write a neutral 2–3 sentence summary that explains what happened, who is involved, and why it matters. Avoid opinions or speculation. Write in a concise executive briefing tone."*

### Situation Synthesis

Prompt: *"You are a senior intelligence analyst preparing a situation briefing for leadership. Given multiple major story summaries from the selected date range, write a 4–5 sentence situation overview that identifies key developments, emerging trends, connections between stories, and strategic context. Be concise, neutral, and insight-focused."*


## 🧪 Testing

### Test Individual Modules

```bash
# Test news fetcher
python news_fetcher.py

# Test clustering
python story_clustering.py

# Test AI analyzer (requires API key)
python ai_analyzer.py
```

### API Health Check

```bash
curl http://localhost:5000/api/health
```

## 📊 API Endpoints

### `POST /api/analyze`

Generate news analysis and briefing.

**Request:**
```json
{
  "days": 7,
  "topic": "all"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "situation_overview": "...",
    "major_stories": [...],
    "days_covered": 7,
    "total_stories": 10
  }
}
```

### `GET /api/health`

Check API status.

**Response:**
```json
{
  "status": "healthy",
  "service": "News Intelligence System"
}
```

## 🎨 Design Philosophy

- **Analyst-First**: Optimized for insight and comprehension, not just data display
- **Premium Aesthetics**: Modern design with gradients, glassmorphism, and smooth animations
- **Professional Tone**: Executive-level briefings suitable for decision-makers
- **Source Transparency**: Full attribution and links to original articles

## 🔒 Privacy & Ethics

- No user data collection
- No article storage (live fetching only)
- Transparent source attribution
- Neutral AI analysis without bias injection

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
- Ensure `.env` file exists in project root
- Verify API key is correctly set in `.env`
- Restart the application after adding the key

### "No articles found"
- Check internet connection
- Try a different date range
- Verify RSS feeds are accessible

### Clustering produces too many/few stories
- Adjust `SIMILARITY_THRESHOLD` in `config.py`
- Lower value = more stories (stricter grouping)
- Higher value = fewer stories (looser grouping)

## 📝 License

MIT License - feel free to use and modify for your needs.

## 🙏 Acknowledgments

- **News Sources**: BBC, Reuters, TechCrunch
- **AI Provider**: OpenAI GPT-4
- **Design Inspiration**: Modern news intelligence platforms

## 📧 Support

For issues or questions, please check the troubleshooting section or review the code comments.

---

**Built with ❤️ for news intelligence professionals**
