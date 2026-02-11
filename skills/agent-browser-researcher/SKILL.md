---
name: agent-browser-researcher
description: Automated web research and data collection using OpenClaw's browser control capabilities. Perform intelligent searches, extract information from websites, and conduct comprehensive research with automation.
homepage: https://docs.openclaw.ai/tools/browser
metadata:
  {
    "openclaw": { 
      "emoji": "🔍", 
      "requires": { "bins": ["openclaw"], "env": ["OPENCLAW_GATEWAY_URL", "OPENCLAW_GATEWAY_TOKEN"] },
      "primaryEnv": "OPENCLAW_GATEWAY_URL"
    }
  }
---

# Agent Browser Researcher

This skill integrates OpenClaw's browser control capabilities to perform automated web research, data collection, and intelligent information extraction. It enables me to browse the web, interact with websites, and gather information autonomously.

## Overview

The browser researcher skill provides:
- **Automated web browsing** with intelligent navigation
- **Data extraction** from various websites and sources
- **Intelligent search** across multiple platforms
- **Content analysis** and summarization
- **Research workflows** for comprehensive information gathering

## Core Capabilities

### 1. Web Research Automation
```python
# Automated research workflow
researcher = BrowserResearcher()
researcher.search_and_collect("latest AI trends 2026")
researcher.extract_from_multiple_sources()
researcher.compile_comprehensive_report()
```

### 2. Intelligent Data Collection
```python
# Structured data extraction
data = researcher.extract_structured_data(
    target_url="https://example.com/data",
    fields=["title", "price", "availability", "reviews"]
)
```

### 3. Multi-source Research
```python
# Cross-platform research
sources = [
    "https://news.ycombinator.com",
    "https://reddit.com/r/technology",
    "https://arxiv.org",
    "https://techcrunch.com"
]
research_results = researcher.research_multiple_sources(sources)
```

## Setup and Configuration

### Prerequisites
1. **OpenClaw Gateway** must be running and accessible
2. **Browser control service** enabled in configuration
3. **Browser profiles** configured (openclaw or chrome)

### Configuration
```json
{
  "browser": {
    "enabled": true,
    "defaultProfile": "openclaw",
    "profiles": {
      "openclaw": { "cdpPort": 18800, "color": "#FF4500" }
    }
  }
}
```

### Basic Setup Commands
```bash
# Check browser status
openclaw browser status

# Start browser service
openclaw browser start

# Open a research session
openclaw browser open https://example.com
```

## Research Workflows

### 1. News and Current Events Research
```python
def research_current_events(self, topics=None, time_range="24h"):
    """Research current events from multiple sources"""
    if topics is None:
        topics = ["technology", "politics", "science"]
    
    sources = [
        "https://news.ycombinator.com",
        "https://reddit.com/r/worldnews",
        "https://apnews.com"
    ]
    
    results = {}
    for topic in topics:
        results[topic] = self.search_and_extract(topic, sources)
    
    return self.compile_news_summary(results)
```

### 2. Technical Research and Documentation
```python
def research_technical_topic(self, topic, depth="comprehensive"):
    """Research technical topics from documentation and forums"""
    sources = {
        "documentation": f"https://docs.python.org/3/{topic}",
        "stackoverflow": f"https://stackoverflow.com/search?q={topic}",
        "github": f"https://github.com/search?q={topic}",
        "research_papers": f"https://arxiv.org/search/?query={topic}"
    }
    
    technical_data = {}
    for source_type, url in sources.items():
        technical_data[source_type] = self.extract_technical_info(url, depth)
    
    return self.generate_technical_summary(technical_data)
```

### 3. Competitive Analysis
```python
def competitive_analysis(self, companies, industry):
    """Perform competitive analysis across companies"""
    analysis_data = {}
    
    for company in companies:
        search_queries = [
            f"{company} {industry} news",
            f"{company} financial performance",
            f"{company} products and services",
            f"{company} market position"
        ]
        
        company_data = {}
        for query in search_queries:
            company_data[query] = self.search_and_collect(query)
        
        analysis_data[company] = company_data
    
    return self.generate_competitive_report(analysis_data)
```

## Research Methods

### 1. Intelligent Search
```python
def intelligent_search(self, query, max_results=10, sources=None):
    """Perform intelligent search across specified sources"""
    if sources is None:
        sources = ["google", "github", "stackoverflow", "reddit"]
    
    search_results = []
    for source in sources:
        results = self.search_on_source(source, query, max_results)
        search_results.extend(results)
    
    return self.rank_and_filter_results(search_results)
```

### 2. Content Extraction and Analysis
```python
def extract_and_analyze(self, url, extraction_type="comprehensive"):
    """Extract and analyze content from websites"""
    # Open the page
    self.browser_navigate(url)
    
    # Take snapshot for AI analysis
    snapshot = self.browser_snapshot(format="ai")
    
    # Extract structured data
    structured_data = self.extract_structured_content(snapshot)
    
    # Analyze and summarize
    analysis = self.analyze_content(structured_data)
    
    return {
        "url": url,
        "snapshot": snapshot,
        "structured_data": structured_data,
        "analysis": analysis
    }
```

### 3. Multi-source Data Aggregation
```python
def aggregate_data_sources(self, data_sources, aggregation_method="merge"):
    """Aggregate data from multiple sources"""
    aggregated_data = {}
    
    for source in data_sources:
        source_data = self.extract_from_source(source)
        aggregated_data[source] = source_data
    
    if aggregation_method == "merge":
        return self.merge_datasets(aggregated_data)
    elif aggregation_method == "compare":
        return self.compare_datasets(aggregated_data)
    else:
        return self.aggregate_custom(aggregated_data, method=aggregation_method)
```

## Advanced Research Features

### 1. Real-time Monitoring
```python
def monitor_changes(self, urls, interval=3600, alerts=True):
    """Monitor websites for changes"""
    monitoring_results = {}
    
    for url in urls:
        baseline = self.extract_and_analyze(url)
        monitoring_results[url] = {
            "baseline": baseline,
            "last_check": datetime.now(),
            "changes": []
        }
    
    # Set up periodic monitoring
    while True:
        for url in urls:
            current_data = self.extract_and_analyze(url)
            changes = self.detect_changes(monitoring_results[url]["baseline"], current_data)
            
            if changes and alerts:
                self.send_alert(f"Changes detected on {url}: {changes}")
            
            monitoring_results[url]["changes"].append(changes)
            monitoring_results[url]["last_check"] = datetime.now()
        
        time.sleep(interval)
```

### 2. Research Automation
```python
def automated_research_pipeline(self, research_plan):
    """Execute automated research based on a research plan"""
    results = {}
    
    for phase in research_plan["phases"]:
        phase_results = {}
        for task in phase["tasks"]:
            if task["type"] == "search":
                phase_results[task["id"]] = self.intelligent_search(
                    task["query"], 
                    task.get("max_results", 10)
                )
            elif task["type"] == "extract":
                phase_results[task["id"]] = self.extract_and_analyze(
                    task["url"]
                )
            elif task["type"] == "analyze":
                phase_results[task["id"]] = self.analyze_data(
                    phase_results[task["input"]]
                )
        
        results[phase["name"]] = phase_results
    
    return self.compile_research_report(results)
```

## Usage Examples

### Example 1: Technology Trends Research
```python
researcher = BrowserResearcher()

# Research latest AI trends
trends_data = researcher.research_technical_topic(
    topic="artificial intelligence trends 2026",
    depth="comprehensive"
)

# Generate comprehensive report
report = researcher.generate_trends_report(trends_data)
```

### Example 2: Market Research
```python
researcher = BrowserResearcher()

# Perform competitive analysis
analysis = researcher.competitive_analysis(
    companies=["OpenAI", "Google", "Microsoft"],
    industry="artificial intelligence"
)

# Generate insights
insights = researcher.generate_market_insights(analysis)
```

### Example 3: Academic Research
```python
researcher = BrowserResearcher()

# Research academic papers
papers = researcher.search_academic_papers(
    query="machine learning applications",
    max_papers=20,
    min_year=2024
)

# Extract key findings
findings = researcher.extract_key_findings(papers)
```

## Best Practices

### 1. Research Strategy
- **Define clear research objectives** before starting
- **Use multiple sources** for comprehensive coverage
- **Cross-reference information** for accuracy
- **Document research methodology** for reproducibility

### 2. Data Quality
- **Verify information** from multiple sources
- **Check publication dates** for relevance
- **Evaluate source credibility** and bias
- **Update research regularly** for current information

### 3. Efficiency Optimization
- **Batch similar queries** to reduce time
- **Use selective extraction** for relevant data only
- **Cache frequently accessed** pages
- **Monitor performance** and optimize workflows

## Troubleshooting

### Common Issues
- **Browser not starting**: Check OpenClaw gateway status
- **Navigation failures**: Verify URL accessibility and network
- **Extraction errors**: Check page structure and element availability
- **Authentication issues**: Configure browser credentials and sessions

### Performance Tips
- **Use efficient snapshot modes** for faster processing
- **Limit concurrent operations** to avoid overload
- **Monitor system resources** during intensive research
- **Cache results** for repeated queries

## Integration with Other Skills

This browser researcher skill integrates seamlessly with other OpenClaw skills:

- **With embedding models**: For semantic search and knowledge management
- **With image generation**: For creating visual content based on research
- **With news management**: For automated news gathering and analysis
- **With canvas**: For displaying research visualizations

## File Structure
```
agent-browser-researcher/
├── SKILL.md
├── scripts/
│   ├── researcher.py
│   ├── data_extractor.py
│   ├── search_engine.py
│   └── report_generator.py
├── workflows/
│   ├── technical_research.py
│   ├── competitive_analysis.py
│   └── market_research.py
└── templates/
    ├── research_report.md
    ├── data_analysis.py
    └── findings_summary.md
```