---
name: zai-image-gen
description: Image generation using Z.AI (智谱AI) models. Create images from text prompts with support for various styles, sizes, and optimization features. No external API keys required - uses integrated Z.AI capabilities.
---

# Z.AI Image Generator

This skill provides image generation capabilities using Z.AI models, integrated seamlessly with your current AI environment. It creates high-quality images from text prompts with various style options and optimizations.

## Overview

The Z.AI Image Generator skill enables:
- **Text-to-image generation** using advanced AI models
- **Multiple style options** (realistic, artistic, cartoon, etc.)
- **Flexible sizing** and aspect ratios
- **Batch generation** for multiple images
- **Prompt optimization** for better results
- **No external API keys** - fully integrated

## Quick Start

```bash
# Generate an image from a prompt
python3 scripts/gen.py --prompt "a beautiful landscape" --count 1

# Generate with specific style
python3 scripts/gen.py --prompt "futuristic city" --style realistic --size 1024x1024

# Batch generate multiple images
python3 scripts/gen.py --prompt "abstract art" --count 4
```

## Features

### 1. Text-to-Image Generation
```python
# Basic image generation
result = generate_image("a serene mountain lake at sunset")

# With style customization
result = generate_image(
    prompt="cyberpunk city street",
    style="realistic",
    size="1920x1080",
    quality="high"
)
```

### 2. Style Options
- **Realistic**: Photorealistic images
- **Artistic**: Paintings and artistic styles
- **Cartoon**: Animated and cartoon styles
- **Abstract**: Abstract and conceptual art
- **Vintage**: Retro and vintage aesthetics
- **Modern**: Contemporary and modern styles

### 3. Size and Quality Options
- **Square**: 1024x1024, 512x512
- **Landscape**: 1920x1080, 1280x720
- **Portrait**: 1080x1920, 720x1280
- **Custom**: Any width x height combination
- **Quality Levels**: Standard, High, Ultra

## Usage Examples

### Basic Image Generation
```python
from scripts.gen import ZAIImageGenerator

generator = ZAIImageGenerator()

# Single image
image_path = generator.generate(
    prompt="a cat sitting on a windowsill",
    style="realistic"
)

# Multiple images
images = generator.generate_batch(
    prompt="abstract patterns",
    count=4,
    style="artistic"
)
```

### Advanced Generation
```python
# With detailed prompt
detailed_prompt = """
A beautiful sunset over the ocean, 
with orange and purple colors reflecting on the water,
seagulls flying in the distance, 
palm trees silhouetted against the sky,
photorealistic style, high detail, 8k resolution
"""

result = generator.generate(
    prompt=detailed_prompt,
    style="realistic",
    size="1920x1080",
    quality="ultra"
)
```

### Batch Generation with Different Styles
```python
prompts_and_styles = [
    ("portrait of a woman", "realistic"),
    ("cartoon character", "cartoon"),
    ("abstract painting", "abstract"),
    ("vintage car", "vintage")
]

results = []
for prompt, style in prompts_and_styles:
    result = generator.generate(prompt, style=style)
    results.append(result)
```

## Configuration

### Environment Setup
No external API key required! The skill uses your integrated Z.AI environment.

### Available Models
- **ZAI-Vision**: General purpose image generation
- **ZAI-Style**: Specialized in artistic styles
- **ZAI-Realistic**: Optimized for photorealistic images
- **ZAI-Abstract**: For conceptual and abstract art

### Prompt Guidelines
For best results:
- Be descriptive and specific
- Include style keywords (realistic, artistic, etc.)
- Specify composition and lighting
- Mention color schemes when relevant
- Include quality descriptors (high detail, 8k, etc.)

Examples:
```
"Good: A futuristic cityscape at night, neon lights, cyberpunk style, highly detailed, 8k resolution"

"Bad: City"
```

## Command Line Interface

### Basic Usage
```bash
# Generate one image
python3 scripts/gen.py --prompt "landscape" --count 1

# Generate multiple images
python3 scripts/gen.py --prompt "portrait" --count 5

# With custom size
python3 scripts/gen.py --prompt "abstract" --size 1920x1080 --count 2
```

### Options
```bash
--prompt TEXT     The text prompt to generate images from (required)
--count INTEGER   Number of images to generate (default: 1)
--style TEXT      Image style: realistic, artistic, cartoon, abstract, vintage (default: realistic)
--size TEXT       Image size: 512x512, 1024x1024, 1920x1080, etc. (default: 1024x1024)
--quality TEXT    Quality level: standard, high, ultra (default: high)
--output-dir TEXT Output directory for generated images
--format TEXT     Output format: png, jpeg, webp (default: png)
```

### Examples
```bash
# Artistic landscape
python3 scripts/gen.py --prompt "mountain landscape" --style artistic --count 3

# Realistic portrait
python3 scripts/gen.py --prompt "business portrait" --style realistic --size 1024x1536

# Abstract art
python3 scripts/gen.py --prompt "colorful abstract" --style abstract --quality ultra --count 4
```

## Integration with Other Skills

### Enhanced News with Images
```python
# Generate images for news categories
image_prompts = {
    "international": "global news scene, modern studio",
    "domestic": "Chinese city landscape, modern architecture",
    "tech": "technology laboratory, AI equipment"
}

from embedding_news_manager.scripts.daily_news_summary import TodaysNewsSummary

news = TodaysNewsSummary()
news_data = news.generate_summary_report()

# Generate images for each category
from scripts.gen import ZAIImageGenerator
image_gen = ZAIImageGenerator()

for category, prompt in image_prompts.items():
    if category in news_data:
        image_path = image_gen.generate(prompt, style="realistic")
        # Add to news package
        news_data[category]['image'] = image_path
```

### Knowledge Base Visualization
```python
# Create images for knowledge base entries
from knowledge_base_manager import EmbeddingManager

kb = EmbeddingManager()
search_results = kb.search("machine learning", top_k=5)

for result in search_results:
    # Generate relevant image
    prompt = f"Visualization of {result['metadata']['title']}"
    image_path = image_gen.generate(prompt, style="artistic")
    result['image'] = image_path
```

## File Structure
```
zai-image-gen/
├── SKILL.md
├── scripts/
│   ├── __init__.py
│   ├── gen.py              # Main generation script
│   ├── generator.py        # Core generation logic
│   ├── prompts.py          # Prompt utilities
│   └── utils.py           # Helper functions
├── styles/                # Style templates
│   ├── realistic.json
│   ├── artistic.json
│   ├── cartoon.json
│   └── abstract.json
└── templates/            # Generation templates
    └── prompt_templates.json
```

## Best Practices

### Prompt Engineering
1. **Be specific**: Include details about composition, lighting, colors
2. **Use style keywords**: "realistic", "photorealistic", "cinematic", etc.
3. **Specify quality**: "high detail", "8k", "ultra HD"
4. **Include mood/atmosphere**: "serene", "dramatic", "mysterious"

### Batch Generation
- **Group similar prompts** for consistency
- **Vary styles** for diverse results
- **Use appropriate sizes** for different use cases
- **Monitor generation time** for large batches

### Quality Optimization
- **Use high quality** for important images
- **Standard quality** for quick previews
- **Ultra quality** for final outputs
- **Consider file size** vs. quality trade-offs

## Troubleshooting

### Common Issues
- **Generation fails**: Check prompt clarity and model availability
- **Poor quality results**: Try more detailed prompts or higher quality settings
- **Slow generation**: Reduce count or quality level
- **Style not matching**: Adjust style keywords or use more descriptive prompts

### Performance Tips
- **Batch similar requests** together
- **Use appropriate image sizes** for your needs
- **Cache frequently generated prompts**
- **Monitor generation queue** for large requests

## Examples

### Example 1: News Enhancement
```python
# Generate images for news summary
news_images = {
    "international": "world map with news graphics, global communication",
    "domestic": "Chinese city skyline, modern architecture",
    "tech": "technology laboratory, computers and AI equipment",
    "sports": "athletic stadium, sports equipment",
    "finance": "stock market charts, financial graphs"
}

from scripts.gen import ZAIImageGenerator
generator = ZAIImageGenerator()

for category, prompt in news_images.items():
    image_path = generator.generate(
        prompt=prompt,
        style="realistic",
        size="1024x1024",
        quality="high"
    )
    print(f"Generated {category} image: {image_path}")
```

### Example 2: Content Creation
```python
# Create images for blog post
content_images = [
    ("Introduction to AI", "artistic brain with circuits"),
    ("Machine Learning", "robot learning from data"),
    ("Deep Learning", "neural network visualization"),
    ("Future Applications", "futuristic AI city")
]

for title, prompt in content_images:
    image_path = generator.generate(
        prompt=prompt,
        style="artistic",
        size="1920x1080"
    )
    print(f"Image for '{title}': {image_path}")
```

## Dependencies

- Python 3.8+
- Z.AI integration (already in your environment)
- Standard libraries: json, os, pathlib, datetime

## Future Enhancements

- **Style transfer** from reference images
- **Image editing** and enhancement capabilities
- **Custom model training** for specific styles
- **Advanced prompt engineering** assistance
- **Batch management** for large projects