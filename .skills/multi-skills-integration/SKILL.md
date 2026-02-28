---
name: multi-skills-integration
description: Multi-skills integration combining embedding models, news management, OpenAI image generation, and other OpenClaw skills for enhanced content creation and workflow automation.
---

# Multi-Skills Integration

This skill integrates multiple OpenClaw skills to create a comprehensive content creation and workflow automation system.

## Overview

This integration combines:
- **Embedding Models**: Semantic search and knowledge management
- **News Management**: Automated news summarization with international sources
- **OpenAI Image Generation**: Creative image generation
- **Canvas**: Display and presentation capabilities
- **Weather**: Real-time weather information
- **Notion**: Knowledge base integration
- **Slack**: Team collaboration (optional)

## Core Capabilities

### 1. Content Creation Suite
```python
# 文字 + 图片 = 完整内容创作
creator = ContentCreator()
creator.generate_news_summary()
creator.generate_related_images()
creator.create_report_with_visuals()
```

### 2. Knowledge Management System
```python
# 本地语义搜索 + 云端Notion = 强大知识管理
knowledge = KnowledgeManager()
knowledge.build_local_embeddings()
knowledge.sync_with_notion()
knowledge.semantic_search()
```

### 3. Workflow Automation
```python
# 自动化工作流
workflow = WorkflowManager()
workflow.schedule_daily_tasks()
workflow.monitor_system_health()
workflow.team_notifications()
```

## Usage Examples

### Enhanced News Generation
```bash
# 生成新闻 + 配图
python3 scripts/enhanced_news_with_images.py
```
- Creates daily news summary with international sources
- Generates relevant images for each category
- Outputs complete multimedia package

### Creative Content Pipeline
```bash
# 创意内容生成
python3 scripts/creative_content_pipeline.py
```
- Generates topic ideas using embeddings
- Creates articles with relevant images
- Formats for multiple platforms

### Knowledge Base Enhancement
```bash
# 知识库扩展
python3 scripts/knowledge_enhancement.py
```
- Builds personal knowledge base
- Syncs with Notion
- Provides semantic search capabilities
```

## File Structure
```
multi-skills-integration/
├── SKILL.md
├── scripts/
│   ├── enhanced_news_with_images.py
│   ├── creative_content_pipeline.py
│   ├── knowledge_enhancement.py
│   └── workflow_automation.py
├── skills/
│   ├── embedding-news-manager/
│   ├── openai-image-gen/
│   └── other-skills/
└── references/
    └── integration_guide.md
```

## Dependencies

- OpenAI API Key for image generation
- Notion API key for knowledge sync (optional)
- Slack configuration for team features (optional)

## Integration Benefits

### 1. Seamless Workflow
- Local processing for sensitive data
- Cloud services for scalable tasks
- Consistent interfaces across tools

### 2. Enhanced Capabilities
- Text-to-image generation
- Semantic search understanding
- Automated content creation
- Multi-platform publishing

### 3. User Experience
- One-command setup
- Comprehensive error handling
- Progress tracking
- Result organization

## Best Practices

### API Key Management
- Store keys securely in environment variables
- Use separate keys for different services
- Monitor usage and costs

### Content Quality
- Use semantic search for relevant image generation
- Maintain consistent branding across outputs
- Validate content before publishing

### Performance Optimization
- Cache embedding vectors for reuse
- Batch process image generations
- Use local processing for sensitive data

## Troubleshooting

### Common Issues
- **API Key errors**: Check environment variable setup
- **Image generation failures**: Verify API quota and permissions
- **Search accuracy**: Adjust embedding similarity thresholds
- **Sync errors**: Check network connectivity and API status

### Performance Tips
- Use appropriate image sizes for your needs
- Cache frequently used embeddings
- Monitor system resources during batch processing

## Future Enhancements

- Additional OpenClaw skills integration
- Custom prompt engineering for image generation
- Advanced knowledge graph construction
- Multi-language support
- Real-time collaboration features