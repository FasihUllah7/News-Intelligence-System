// ============================================
// State Management
// ============================================
let currentAnalysis = null;

// ============================================
// Form Submission Handler
// ============================================
document.getElementById('analysisForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const days = parseInt(document.getElementById('days').value);
    const topic = document.getElementById('topic').value;

    await performAnalysis(days, topic);
});

// ============================================
// Main Analysis Function
// ============================================
async function performAnalysis(days, topic) {
    // Show loading state
    showLoading();

    // Animate loading steps
    animateLoadingSteps();

    try {
        const response = await fetch('/api/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ days, topic })
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.error || 'Analysis failed');
        }

        currentAnalysis = result.data;
        displayResults(result.data);

    } catch (error) {
        showError(error.message);
    }
}

// ============================================
// UI State Functions
// ============================================
function showLoading() {
    document.getElementById('loadingState').style.display = 'block';
    document.getElementById('errorState').style.display = 'none';
    document.getElementById('resultsContainer').style.display = 'none';
    document.getElementById('analyzeBtn').disabled = true;

    // Scroll to loading state
    document.getElementById('loadingState').scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function showError(message) {
    document.getElementById('loadingState').style.display = 'none';
    document.getElementById('errorState').style.display = 'block';
    document.getElementById('resultsContainer').style.display = 'none';
    document.getElementById('analyzeBtn').disabled = false;
    document.getElementById('errorMessage').textContent = message;

    // Scroll to error
    document.getElementById('errorState').scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function showResults() {
    document.getElementById('loadingState').style.display = 'none';
    document.getElementById('errorState').style.display = 'none';
    document.getElementById('resultsContainer').style.display = 'block';
    document.getElementById('analyzeBtn').disabled = false;

    // Scroll to results
    setTimeout(() => {
        document.getElementById('resultsContainer').scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 100);
}

// ============================================
// Loading Animation
// ============================================
function animateLoadingSteps() {
    const steps = ['step1', 'step2', 'step3'];
    const messages = [
        'Fetching articles from multiple sources...',
        'Clustering related stories...',
        'AI analysis in progress...'
    ];

    steps.forEach((stepId, index) => {
        setTimeout(() => {
            // Remove active from all steps
            steps.forEach(s => document.getElementById(s).classList.remove('active'));
            // Add active to current step
            document.getElementById(stepId).classList.add('active');
            // Update status message
            document.getElementById('loadingStatus').textContent = messages[index];
        }, index * 2000);
    });
}

// ============================================
// Results Display
// ============================================
function displayResults(data) {
    // Update date range badge
    const daysText = data.days_covered === 1 ? '24 hours' : `${data.days_covered} days`;
    document.getElementById('dateRange').textContent = `Last ${daysText}`;

    // Display overall briefing (using situation_overview)
    document.getElementById('overallBriefing').textContent = data.situation_overview;

    // Update story count
    document.getElementById('storyCount').textContent = `${data.total_stories} major ${data.total_stories === 1 ? 'story' : 'stories'}`;

    // Display stories (using major_stories)
    displayStories(data.major_stories);

    // Show results
    showResults();
}

function displayStories(stories) {
    const container = document.getElementById('storiesContainer');
    container.innerHTML = '';

    stories.forEach((story, index) => {
        const storyCard = createStoryCard(story, index);
        container.appendChild(storyCard);
    });
}

function createStoryCard(story, index) {
    const card = document.createElement('div');
    card.className = 'story-card';
    card.style.animationDelay = `${index * 0.1}s`;

    // Story header (clickable)
    const header = document.createElement('div');
    header.className = 'story-header clickable';

    const headerContent = document.createElement('div');
    headerContent.style.display = 'flex';
    headerContent.style.justifyContent = 'space-between';
    headerContent.style.alignItems = 'flex-start';
    headerContent.style.width = '100%';
    headerContent.style.gap = '1rem';

    const headlineContainer = document.createElement('div');
    headlineContainer.style.flex = '1';

    const headline = document.createElement('h3');
    headline.className = 'story-headline';
    headline.textContent = story.headline;

    const meta = document.createElement('div');
    meta.className = 'story-meta';
    meta.style.marginTop = '0.5rem';

    const articleBadge = document.createElement('span');
    articleBadge.className = 'meta-badge';
    articleBadge.textContent = `${story.article_count} ${story.article_count === 1 ? 'article' : 'articles'}`;

    meta.appendChild(articleBadge);
    headlineContainer.appendChild(headline);
    headlineContainer.appendChild(meta);

    const expandIcon = document.createElement('span');
    expandIcon.className = 'expand-icon';
    expandIcon.textContent = '▼';
    expandIcon.style.fontSize = '1.2rem';
    expandIcon.style.transition = 'transform 0.3s ease';
    expandIcon.style.flexShrink = '0';

    headerContent.appendChild(headlineContainer);
    headerContent.appendChild(expandIcon);
    header.appendChild(headerContent);

    // Story details (collapsible)
    const details = document.createElement('div');
    details.className = 'story-details';
    details.style.maxHeight = '0';
    details.style.overflow = 'hidden';
    details.style.transition = 'max-height 0.4s ease, padding 0.4s ease';
    details.style.paddingTop = '0';

    // Story summary
    const summary = document.createElement('p');
    summary.className = 'story-summary';
    summary.textContent = story.summary;

    // Articles section
    const articlesSection = document.createElement('div');
    articlesSection.className = 'story-articles';

    const articlesHeader = document.createElement('div');
    articlesHeader.className = 'articles-header';
    articlesHeader.textContent = 'Source Articles';

    const articleList = document.createElement('div');
    articleList.className = 'article-list';

    story.articles.forEach(article => {
        const articleItem = document.createElement('div');
        articleItem.className = 'article-item';

        const link = document.createElement('a');
        link.className = 'article-link';
        link.href = article.url;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        link.textContent = article.title;

        const source = document.createElement('span');
        source.className = 'article-source';
        source.textContent = article.source;

        articleItem.appendChild(link);
        articleItem.appendChild(source);
        articleList.appendChild(articleItem);
    });

    articlesSection.appendChild(articlesHeader);
    articlesSection.appendChild(articleList);

    details.appendChild(summary);
    details.appendChild(articlesSection);

    // Add click handler to toggle expansion
    let isExpanded = false;
    header.addEventListener('click', () => {
        if (isExpanded) {
            // Collapse
            details.style.maxHeight = '0';
            details.style.paddingTop = '0';
            expandIcon.style.transform = 'rotate(0deg)';
            isExpanded = false;
        } else {
            // Expand
            details.style.maxHeight = details.scrollHeight + 'px';
            details.style.paddingTop = 'var(--spacing-md)';
            expandIcon.style.transform = 'rotate(180deg)';
            isExpanded = true;
        }
    });

    // Assemble card
    card.appendChild(header);
    card.appendChild(details);

    return card;
}

// ============================================
// Initialize
// ============================================
document.addEventListener('DOMContentLoaded', () => {
    console.log('News Intelligence System initialized');

    // Check API health
    fetch('/api/health')
        .then(response => response.json())
        .then(data => console.log('API Status:', data))
        .catch(error => console.error('API health check failed:', error));
});
