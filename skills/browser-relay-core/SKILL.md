---
name: browser-relay-core
description: Core Browser Relay functionality for automated web browsing, data collection, and intelligent interaction. Essential skill for web automation, research, and data extraction tasks.
---

# Browser Relay Core Skills

This is the core Browser Relay skill that provides fundamental web automation capabilities. It enables intelligent browsing, data collection, and web interaction for research, monitoring, and automation tasks.

## Overview

The Browser Relay Core provides:
- **Web automation** with intelligent navigation
- **Data extraction** and content analysis
- **Multi-platform research** capabilities
- **Automated workflows** for repetitive tasks
- **Real-time monitoring** of web content

## Core Features

### 1. Web Navigation and Automation
```python
# Intelligent web navigation
browser = BrowserRelayCore()

# Navigate to websites
browser.navigate("https://example.com")

# Take snapshots for analysis
snapshot = browser.snapshot(format="ai")

# Execute JavaScript for dynamic content
browser.execute_script("document.querySelector('button').click()")
```

### 2. Data Collection and Extraction
```python
# Extract structured data
data = browser.extract_structured_data({
    "title": "h1",
    "description": "meta[name='description']", 
    "links": "a[href]"
})

# Search and collect information
results = browser.search_and_collect(
    query="latest AI trends",
    sources=["google", "github", "reddit"]
)
```

### 3. Intelligent Research
```python
# Multi-platform research
research = browser.research_technical_topic(
    topic="embedding models",
    depth="comprehensive"
)

# Competitor analysis
analysis = browser.competitive_analysis(
    companies=["OpenAI", "Google", "Microsoft"],
    industry="AI"
)
```

## Setup and Configuration

### Prerequisites
1. **OpenClaw Gateway** must be running
2. **Browser Relay** extension must be installed in Chrome
3. **Chrome browser** with open tab connected to relay

### Configuration
```json
{
  "browser_relay": {
    "enabled": true,
    "profile": "chrome",
    "timeout": 30,
    "retry_attempts": 3,
    "default_wait": 5
  }
}
```

### Basic Usage
```python
from browser_relay_core import BrowserRelayCore

# Initialize browser relay
browser = BrowserRelayCore()

# Check status
status = browser.check_status()

# Start a session
browser.start_session()
```

## Core Methods

### Navigation Methods
```python
def navigate(self, url, wait_for_load=True):
    """Navigate to a specific URL"""
    self.browser.navigate(url)
    if wait_for_load:
        self.wait_for_page_load()

def go_back(self):
    """Go back to previous page"""
    self.browser.execute_action("go_back")

def go_forward(self):
    """Go forward to next page"""
    self.browser.execute_action("go_forward")

def refresh(self, timeout=30):
    """Refresh the current page"""
    self.browser.execute_action("refresh")
    self.wait_for_page_load(timeout)
```

### Data Extraction Methods
```python
def extract_text(self, selector=None):
    """Extract text content from page"""
    if selector:
        return self.browser.execute_script(
            f"return document.querySelector('{selector}').textContent"
        )
    else:
        return self.browser.execute_script(
            "return document.body.innerText"
        )

def extract_links(self, base_domain=None):
    """Extract all links from page"""
    links = self.browser.execute_script("""
        return Array.from(document.querySelectorAll('a[href]'))
            .map(a => a.href)
            .filter(href => href.startsWith('http'))
    """)
    
    if base_domain:
        links = [link for link in links if base_domain in link]
    
    return links

def extract_images(self, with_alt_text=False):
    """Extract all images from page"""
    if with_alt_text:
        return self.browser.execute_script("""
            return Array.from(document.querySelectorAll('img[src]'))
                .map(img => ({
                    src: img.src,
                    alt: img.alt || '',
                    width: img.naturalWidth,
                    height: img.naturalHeight
                }))
        """)
    else:
        return self.browser.execute_script("""
            return Array.from(document.querySelectorAll('img[src]'))
                .map(img => img.src)
        """)
```

### Search and Research Methods
```python
def search_google(self, query, num_results=10):
    """Search Google and return results"""
    search_url = f"https://www.google.com/search?q={query}&num={num_results}"
    self.navigate(search_url)
    
    results = []
    for result in self.browser.wait_for_elements("div.g", timeout=10):
        title = result.find_element("h3").text
        link = result.find_element("a").get_attribute("href")
        description = result.find_element("div[style='-webkit-line-clamp:2']").text
        
        results.append({
            "title": title,
            "url": link,
            "description": description
        })
    
    return results

def search_github(self, query, num_results=10):
    """Search GitHub repositories"""
    search_url = f"https://github.com/search?q={query}&type=repositories"
    self.navigate(search_url)
    
    results = []
    for repo in self.browser.wait_for_elements("div.repo-list-item", timeout=10):
        name = repo.find_element("a.vcs-gitHubRepo").text
        url = repo.find_element("a.vcs-gitHubRepo").get_attribute("href")
        description = repo.find_element(".d-block.mb-1").text
        
        results.append({
            "name": name,
            "url": url,
            "description": description
        })
    
    return results

def search_reddit(self, query, num_results=10):
    """Search Reddit discussions"""
    search_url = f"https://www.reddit.com/search/?q={query}"
    self.navigate(search_url)
    
    results = []
    for post in self.browser.wait_for_elements("div.search-result", timeout=10):
        title = post.find_element("h3").text
        url = post.find_element("a").get_attribute("href")
        subreddit = post.find_element("span.subreddit").text
        
        results.append({
            "title": title,
            "url": url,
            "subreddit": subreddit
        })
    
    return results
```

### Advanced Research Methods
```python
def research_technical_topic(self, topic, depth="comprehensive"):
    """Research a technical topic from multiple sources"""
    search_queries = [
        f"{topic} documentation",
        f"{topic} tutorial", 
        f"{topic} github",
        f"{topic} research papers"
    ]
    
    sources = {
        "documentation": self.search_docs(topic),
        "github": self.search_github(topic),
        "reddit": self.search_reddit(topic),
        "papers": self.search_papers(topic)
    }
    
    return {
        "topic": topic,
        "sources": sources,
        "summary": self.generate_research_summary(sources),
        "timestamp": datetime.now().isoformat()
    }

def competitive_analysis(self, companies, industry):
    """Perform competitive analysis across companies"""
    analysis_data = {}
    
    for company in companies:
        print(f"Analyzing {company}...")
        
        # Company information
        company_data = {
            "company": company,
            "news": self.search_company_news(company),
            "products": self.search_company_products(company, industry),
            "social_media": self.search_company_social(company),
            "financial": self.search_company_financial(company)
        }
        
        analysis_data[company] = company_data
    
    return {
        "industry": industry,
        "companies": companies,
        "analysis": analysis_data,
        "insights": self.generate_competitive_insights(analysis_data),
        "timestamp": datetime.now().isoformat()
    }

def monitor_website(self, url, check_interval=3600, notifications=True):
    """Monitor a website for changes"""
    baseline_data = self.analyze_website(url)
    
    while True:
        current_data = self.analyze_website(url)
        changes = self.detect_changes(baseline_data, current_data)
        
        if changes and notifications:
            self.send_notification(f"Changes detected on {url}: {changes}")
            baseline_data = current_data
        
        time.sleep(check_interval)
```

### Content Analysis Methods
```python
def analyze_content(self, url_or_html):
    """Analyze content from a URL or HTML"""
    if url_or_html.startswith("http"):
        self.navigate(url_or_html)
        content = self.extract_text()
    else:
        content = url_or_html
    
    analysis = {
        "word_count": len(content.split()),
        "reading_time": len(content.split()) / 200,  # Average reading speed
        "sentiment": self.analyze_sentiment(content),
        "keywords": self.extract_keywords(content),
        "summary": self.generate_summary(content),
        "timestamp": datetime.now().isoformat()
    }
    
    return analysis

def analyze_product_page(self, url):
    """Analyze a product page for key information"""
    self.navigate(url)
    
    analysis = {
        "title": self.extract_text("h1"),
        "price": self.extract_price(),
        "description": self.extract_text("meta[name='description']"),
        "images": self.extract_images(),
        "reviews": self.extract_reviews(),
        "specifications": self.extract_specifications()
    }
    
    return analysis

def analyze_news_article(self, url):
    """Analyze a news article"""
    self.navigate(url)
    
    analysis = {
        "headline": self.extract_text("h1"),
        "author": self.extract_author(),
        "publication_date": self.extract_date(),
        "category": self.extract_category(),
        "summary": self.generate_summary(self.extract_text()),
        "key_points": self.extract_key_points(),
        "sentiment": self.analyze_sentiment(self.extract_text())
    }
    
    return analysis
```

### Automation Workflows
```python
def automated_data_collection(self, config):
    """Run automated data collection based on configuration"""
    results = []
    
    for task in config["tasks"]:
        task_results = []
        
        for target in task["targets"]:
            if task["type"] == "extract":
                data = self.extract_structured_data(target)
            elif task["type"] == "analyze":
                data = self.analyze_content(target)
            elif task["type"] == "search":
                data = self.search_and_collect(target["query"], target["sources"])
            
            task_results.append({
                "target": target,
                "data": data,
                "timestamp": datetime.now().isoformat()
            })
        
        results.append({
            "task": task,
            "results": task_results,
            "timestamp": datetime.now().isoformat()
        })
    
    return results

def periodic_research(self, research_plan, interval_hours=6):
    """Run periodic research based on a plan"""
    scheduler = BackgroundScheduler()
    
    def run_research():
        research_results = []
        
        for project in research_plan["projects"]:
            if project["type"] == "technical":
                results = self.research_technical_topic(
                    project["topic"],
                    project.get("depth", "comprehensive")
                )
            elif project["type"] == "competitive":
                results = self.competitive_analysis(
                    project["companies"],
                    project["industry"]
                )
            
            research_results.append({
                "project": project,
                "results": results,
                "timestamp": datetime.now().isoformat()
            })
        
        self.save_research_results(research_results)
    
    scheduler.add_job(
        run_research,
        'interval',
        hours=interval_hours,
        start_date='now'
    )
    
    scheduler.start()
    return scheduler
```

## Research Templates

### Technical Research Template
```python
technical_research_template = {
    "topic": "embedding models",
    "depth": "comprehensive",
    "sources": {
        "documentation": True,
        "github": True,
        "papers": True,
        "forums": True
    },
    "analysis": {
        "performance_comparison": True,
        "implementation_guide": True,
        "best_practices": True,
        "future_trends": True
    }
}
```

### Competitive Analysis Template
```python
competitive_analysis_template = {
    "companies": ["Company A", "Company B", "Company C"],
    "industry": "artificial intelligence",
    "focus_areas": [
        "products_and_services",
        "technology_stack", 
        "market_position",
        "financial_performance",
        "recent_developments"
    ],
    "analysis_depth": "comprehensive"
}
```

## Integration Examples

### Integration with News Skills
```python
class EnhancedNewsManager:
    def __init__(self):
        self.browser = BrowserRelayCore()
    
    def fetch_live_news(self, sources):
        live_news = []
        
        for source in sources:
            if source == "bbc":
                news = self.browser.extract_bbc_news()
            elif source == "cnn":
                news = self.browser.extract_cnn_news()
            elif source == "techcrunch":
                news = self.browser.extract_techcrunch_news()
            
            live_news.extend(news)
        
        return self.process_news(live_news)
```

### Integration with Research Skills
```python
class AdvancedResearcher:
    def __init__(self):
        self.browser = BrowserRelayCore()
    
    def comprehensive_research(self, topic):
        # Multi-platform research
        research_data = self.browser.research_technical_topic(topic)
        
        # Generate insights
        insights = self.generate_insights(research_data)
        
        # Create summary report
        report = self.create_research_report(topic, research_data, insights)
        
        return report
```

## Error Handling and Recovery

### Common Error Handling
```python
def safe_navigate(self, url, max_retries=3):
    """Safely navigate with retry logic"""
    for attempt in range(max_retries):
        try:
            self.navigate(url)
            return True
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            time.sleep(2 ** attempt)  # Exponential backoff
    
    return False

def handle_dynamic_content(self, url, wait_strategies):
    """Handle dynamic content with multiple wait strategies"""
    self.navigate(url)
    
    for strategy in wait_strategies:
        try:
            if strategy == "element_ready":
                self.wait_for_element("#content")
            elif strategy == "network_idle":
                self.wait_for_network_idle()
            elif strategy == "javascript_ready":
                self.wait_for_javascript_ready()
            
            return True
        except:
            continue
    
    return False
```

## Performance Optimization

### Caching and Optimization
```python
class OptimizedBrowserRelay:
    def __init__(self):
        self.browser = BrowserRelayCore()
        self.cache = {}
        self.session_cache = {}
    
    def cached_navigate(self, url):
        """Cache navigation results"""
        if url in self.cache:
            return self.cache[url]
        
        self.navigate(url)
        result = self.extract_text()
        self.cache[url] = result
        
        return result
    
    def batch_process(self, urls):
        """Process multiple URLs efficiently"""
        results = {}
        
        for url in urls:
            results[url] = self.cached_navigate(url)
        
        return results
```

## File Structure
```
browser-relay-core/
├── SKILL.md
├── scripts/
│   ├── __init__.py
│   ├── browser_core.py      # Core browser functionality
│   ├── data_extractor.py    # Data extraction methods
│   ├── researcher.py        # Research capabilities
│   ├── analyzer.py          # Content analysis
│   ├── automation.py        # Automation workflows
│   └── utils.py            # Helper functions
├── templates/
│   ├── research_templates.json
│   ├── analysis_configs.json
│   └── automation_workflows.json
└── config/
    ├── browser_settings.json
    └── research_settings.json
```

## Best Practices

### 1. Resource Management
- Close browser sessions when not in use
- Use proper error handling for network issues
- Implement timeouts for long-running operations
- Cache results to avoid repeated requests

### 2. Ethical Considerations
- Respect robots.txt files
- Avoid aggressive scraping that could impact servers
- Use appropriate delays between requests
- Only collect publicly available information

### 3. Performance Optimization
- Use connection pooling for multiple requests
- Implement proper caching strategies
- Batch similar operations together
- Monitor memory usage during long sessions

## Troubleshooting

### Common Issues
- **Browser not connected**: Check Chrome relay extension
- **Page load timeouts**: Increase timeout values
- **Element not found**: Use different selectors or wait strategies
- **Network errors**: Implement retry logic and fallback strategies

### Debug Mode
```python
browser = BrowserRelayCore()
browser.set_debug_mode(True)  # Enable detailed logging
browser.enable_screenshots()  # Save screenshots for debugging
```

This Browser Relay Core skill provides the foundation for advanced web automation and research capabilities. It can be extended and customized for specific use cases while maintaining the core functionality.