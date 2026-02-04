# Quick Start Guide
## AI-Powered News Intelligence System

This guide will get you up and running in 5 minutes.

---

## ⚡ Quick Setup (5 Minutes)

### Step 1: Install Dependencies (2 min)

Open PowerShell in the project directory and run:

```powershell
pip install -r requirements.txt
```

### Step 2: Get OpenAI API Key (1 min)

1. Go to: https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key (starts with `sk-...`)

### Step 3: Configure Environment (1 min)

1. Copy the example file:
```powershell
copy .env.example .env
```

2. Edit `.env` and paste your API key:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

### Step 4: Run the Application (1 min)

```powershell
python app.py
```

You should see:
```
AI-POWERED NEWS AGGREGATION AND SITUATION ANALYSIS SYSTEM
Starting server...
Access the application at: http://localhost:5000
```

### Step 5: Open in Browser

Navigate to: **http://localhost:5000**

---

## 🎯 First Analysis

1. **Select Date Range**: Choose "Last 7 days" (default)
2. **Select Topic**: Choose "All Topics" (default)
3. **Click**: "Generate Briefing" button
4. **Wait**: 15-30 seconds for analysis
5. **Review**: Situation overview and major stories

---

## 🧪 Test Scenarios

### Scenario 1: Technology News (Last 3 Days)
- Date Range: Last 3 days
- Topic: Technology
- Expected: 3-8 tech stories from TechCrunch, BBC Tech

### Scenario 2: All News (Last 7 Days)
- Date Range: Last 7 days
- Topic: All Topics
- Expected: 8-15 major stories across all categories

### Scenario 3: Politics (Last 14 Days)
- Date Range: Last 14 days
- Topic: Politics
- Expected: 5-12 political stories from BBC Politics, Reuters

---

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
**Solution**: Make sure `.env` file exists and contains your API key

### "No articles found"
**Solution**: 
- Check internet connection
- Try a longer date range (7-14 days)
- Verify RSS feeds are accessible

### Server won't start
**Solution**:
- Make sure port 5000 is not in use
- Check all dependencies are installed: `pip list`

### Analysis takes too long
**Solution**:
- Normal for first run (15-30 seconds)
- Reduce date range to 3 days
- Check OpenAI API status: https://status.openai.com

---

## 📊 Understanding Results

### Situation Overview
- 4-5 sentence executive briefing
- Identifies key trends and connections
- Written in professional analyst tone

### Major Stories
- Each story groups 2-5 related articles
- 2-3 sentence AI-generated summary
- Links to original sources
- Sorted by importance (article count)

---

## 🎨 UI Features

### Loading Animation
- Shows progress: Fetching → Clustering → Analyzing
- Typical time: 15-30 seconds

### Story Cards
- Click article links to read full sources
- Hover for visual effects
- Expandable design

### Dark Mode
- Professional dark theme
- Reduced eye strain
- Premium aesthetics

---

## 🔧 Advanced Configuration

### Change AI Model

Edit `config.py`:
```python
OPENAI_MODEL = 'gpt-4o'  # Fast, recommended
# OPENAI_MODEL = 'gpt-4-turbo'  # More accurate
# OPENAI_MODEL = 'gpt-4'  # Most accurate, slower
```

### Add News Sources

Edit `config.py`:
```python
NEWS_SOURCES = [
    # ... existing sources ...
    {
        'name': 'Your Source',
        'url': 'https://example.com/rss',
        'category': 'general'
    }
]
```

### Adjust Clustering

Edit `config.py`:
```python
MIN_CLUSTER_SIZE = 2  # Increase for fewer, larger stories
SIMILARITY_THRESHOLD = 0.3  # Lower for stricter grouping
```

---

## 📝 Module Testing

### Test News Fetcher
```powershell
python news_fetcher.py
```
Expected: List of fetched articles with sources

### Test Story Clustering
```powershell
python story_clustering.py
```
Expected: Grouped stories with article counts

### Test AI Analyzer (Requires API Key)
```powershell
python ai_analyzer.py
```
Expected: AI-generated summaries and briefing

---

## 🚀 Demo Tips

### For Live Presentations

1. **Pre-warm the system**: Run one analysis before demo
2. **Use 3-7 day range**: Optimal balance of speed and content
3. **Start with "All Topics"**: Shows system versatility
4. **Have backup scenarios**: Technology, Politics ready to go
5. **Explain the AI prompts**: Show the two-stage approach

### What to Highlight

- ✅ Live data (not static dataset)
- ✅ Intelligent clustering (related articles grouped)
- ✅ AI-powered analysis (GPT-4 summaries)
- ✅ Professional UI (modern design)
- ✅ Source transparency (links to originals)

### Common Questions

**Q: How does it group articles?**
A: TF-IDF vectorization + DBSCAN clustering based on content similarity

**Q: What AI model do you use?**
A: OpenAI GPT-4o with custom prompts for news analysis

**Q: Can it handle breaking news?**
A: Yes, RSS feeds are fetched in real-time

**Q: How accurate are the summaries?**
A: GPT-4 provides high-quality, neutral summaries. Always verify with source links.

---

## 📦 Project Structure

```
project2/
├── app.py                  # Flask server & API
├── news_fetcher.py         # RSS aggregation
├── story_clustering.py     # ML clustering
├── ai_analyzer.py          # OpenAI integration
├── config.py               # Configuration
├── requirements.txt        # Dependencies
├── .env                    # API keys (create this)
├── templates/
│   └── index.html          # Web UI
├── static/
│   ├── style.css           # Premium styling
│   └── script.js           # Frontend logic
├── README.md               # Full documentation
├── ARCHITECTURE.md         # System design
└── QUICKSTART.md           # This file
```

---

## ✅ Pre-Demo Checklist

- [ ] Dependencies installed
- [ ] `.env` file created with valid API key
- [ ] Tested with `python ai_analyzer.py`
- [ ] Server starts without errors
- [ ] Completed at least one full analysis
- [ ] Reviewed situation overview quality
- [ ] Checked story summaries make sense
- [ ] Verified source links work
- [ ] Prepared backup scenarios

---

## 🎓 Learning Resources

### Understanding the System
- Read `ARCHITECTURE.md` for detailed design
- Read `README.md` for full documentation
- Review code comments in each module

### Improving the System
- Experiment with different AI models
- Adjust clustering parameters
- Add new RSS sources
- Customize prompts in `ai_analyzer.py`

---

**Ready to impress? Start the server and generate your first briefing!**

```powershell
python app.py
```

Then open: **http://localhost:5000**
