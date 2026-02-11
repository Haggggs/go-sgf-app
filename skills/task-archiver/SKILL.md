---
name: task-archiver
description: Archive completed tasks and clean up context to avoid redundant information in repeated conversations. Stores task results and clears temporary context for better performance.
---

# Task Archiver

This skill automatically archives completed tasks, stores their results in long-term memory, and cleans up context to avoid redundant information in repeated conversations. It helps maintain a clean working environment while preserving important task outcomes.

## Overview

The Task Archiver provides:
- **Automatic task completion detection**
- **Result storage in long-term memory**
- **Context cleanup and optimization**
- **Task history management**
- **Memory deduplication**

## Features

### 1. Task Completion Detection
```python
# Automatically detect completed tasks
completed_tasks = archiver.detect_completed_tasks()
```

### 2. Result Archiving
```python
# Store task results for future reference
archiver.archive_task_results(task_id, results, metadata)
```

### 3. Context Cleanup
```python
# Clean up temporary files and context
archiver.cleanup_temporary_files()
archiver.optimize_context_size()
```

### 4. Memory Management
```python
# Archive to long-term memory
archiver.archive_to_memory(task_summary, file_references)
```

## Usage

### Manual Task Archiving
```python
from task_archiver import TaskArchiver

archiver = TaskArchiver()

# Archive a completed task
task_info = {
    "task_id": "embedding_model_research",
    "title": "Embedding Model Research and Implementation",
    "completed_at": "2026-02-09 01:00:00",
    "results": {
        "files_created": ["/path/to/file1.py", "/path/to/file2.py"],
        "key_achievements": ["Installed sentence-transformers", "Created demo scripts", "Built knowledge base"],
        "next_steps": ["Fine-tune model performance", "Integrate with news system"]
    },
    "context_size": "Large",
    "cleanup_priority": "High"
}

archiver.archive_task(task_info)
```

### Automatic Context Optimization
```python
# Automatically detect and archive completed tasks
archiver.auto_archive_completed_tasks()

# Clean up temporary files and optimize memory
archiver.optimize_memory_usage()

# Generate summary of recent activity
activity_summary = archiver.generate_activity_summary()
```

## Archiving Process

### Step 1: Task Detection
```python
def detect_completed_tasks(self):
    """Identify completed tasks based on various indicators"""
    indicators = [
        self.check_file_uploads(),           # Files created/modified
        self.check_conversation_patterns(),  # Conversation completion
        self.check_time_spent(),             # Duration-based completion
        self.check_user_signals()            # Explicit completion signals
    ]
    
    return self.classify_task_status(indicators)
```

### Step 2: Result Storage
```python
def archive_task_results(self, task_info):
    """Store task results in organized manner"""
    archive_entry = {
        "task_id": task_info["task_id"],
        "title": task_info["title"],
        "completed_at": task_info["completed_at"],
        "results": task_info["results"],
        "file_references": task_info.get("files_created", []),
        "summary": self.generate_task_summary(task_info),
        "keywords": self.extract_keywords(task_info),
        "context_size": task_info.get("context_size", "Unknown"),
        "cleanup_priority": task_info.get("cleanup_priority", "Medium")
    }
    
    # Store in daily memory
    self.store_in_daily_memory(archive_entry)
    
    # Update long-term memory index
    self.update_memory_index(archive_entry)
```

### Step 3: Context Cleanup
```python
def cleanup_context(self, task_info):
    """Clean up temporary files and reduce context"""
    cleanup_actions = {
        "temporary_files": self.remove_temp_files(),
        "duplicate_content": self.remove_duplicates(),
        "old_conversations": self.compact_conversations(),
        "unused_references": self.cleanup_unused_references()
    }
    
    # Execute cleanup based on priority
    for action, files in cleanup_actions.items():
        if task_info.get("cleanup_priority") == "High":
            self.execute_cleanup(action, files)
    
    return cleanup_actions
```

## File Management

### File Organization
```python
def organize_files(self, task_files):
    """Organize task files into archive structure"""
    archive_structure = {
        "completed_tasks/": {
            task_id: {
                "main_files": [],
                "documentation": [],
                "outputs": [],
                "metadata.json"
            }
        }
    }
    
    for file_path in task_files:
        category = self.categorize_file(file_path)
        archive_structure["completed_tasks"][task_id][category].append(file_path)
    
    return archive_structure
```

### File Deduplication
```python
def deduplicate_files(self):
    """Remove duplicate or redundant files"""
    duplicate_groups = self.find_duplicate_files()
    
    for group in duplicate_groups:
        # Keep the most recent/important version
        primary_file = self.select_primary_version(group)
        secondary_files = [f for f in group if f != primary_file]
        
        # Move secondary files to archive
        for file_path in secondary_files:
            self.move_to_archive(file_path)
```

## Memory Management

### Daily Memory Storage
```python
def store_in_daily_memory(self, task_entry):
    """Store task entry in daily memory file"""
    daily_file = f"/Users/galthran2027/.openclaw/workspace/memory/{datetime.now().strftime('%Y-%m-%d')}.md"
    
    with open(daily_file, 'a', encoding='utf-8') as f:
        f.write(f"\n## Archived Task: {task_entry['title']}\n")
        f.write(f"- **Task ID**: {task_entry['task_id']}\n")
        f.write(f"- **Completed**: {task_entry['completed_at']}\n")
        f.md.write(f"- **Key Results**: {', '.join(task_entry['results']['key_achievements'])}\n")
        f.write(f"- **Files Created**: {len(task_entry['file_references'])}\n")
        f.write(f"- **Context Cleanup**: {task_entry['context_size']}\n")
        f.write("---\n")
```

### Long-term Memory Updates
```python
def update_memory_index(self, task_entry):
    """Update long-term memory index with task information"""
    memory_index = self.load_memory_index()
    
    # Add task to memory index
    memory_index["archived_tasks"].append({
        "task_id": task_entry["task_id"],
        "title": task_entry["title"],
        "completed_at": task_entry["completed_at"],
        "keywords": task_entry["keywords"],
        "file_count": len(task_entry["file_references"]),
        "summary": task_entry["summary"]
    })
    
    # Update keyword index
    for keyword in task_entry["keywords"]:
        if keyword not in memory_index["keyword_index"]:
            memory_index["keyword_index"][keyword] = []
        memory_index["keyword_index"][keyword].append(task_entry["task_id"])
    
    self.save_memory_index(memory_index)
```

## Context Optimization

### Size Reduction
```python
def optimize_context_size(self):
    """Reduce context size by archiving old content"""
    context_analysis = self.analyze_context_usage()
    
    optimization_actions = {
        "old_conversations": self.archive_old_conversations(context_analysis["old_conversations"]),
        "repeated_content": self.remove_repeated_content(context_analysis["repeated_phrases"]),
        "temporary_files": self.cleanup_temp_files(context_analysis["temp_files"]),
        "large_files": self.compress_large_files(context_analysis["large_files"])
    }
    
    return optimization_actions
```

### Memory Efficiency
```python
def improve_memory_efficiency(self):
    """Improve memory usage efficiency"""
    efficiency_metrics = {
        "before": self.calculate_memory_usage(),
        "after_cleanup": self.calculate_memory_usage()
    }
    
    # Apply memory optimizations
    self.apply_compression()
    self.apply_deduplication()
    self.apply_archiving()
    
    efficiency_metrics["after_optimization"] = self.calculate_memory_usage()
    
    return efficiency_metrics
```

## Automatic Archiving

### Task Completion Detection
```python
def auto_archive_completed_tasks(self):
    """Automatically detect and archive completed tasks"""
    completed_tasks = []
    
    # Check various completion indicators
    indicators = {
        "file_upload_complete": self.check_file_uploads(),
        "conversation_complete": self.check_conversation_patterns(),
        "time_based_complete": self.check_time_spent(),
        "user_signal_complete": self.check_user_signals()
    }
    
    for task_id, indicators in indicators.items():
        if self.is_task_complete(indicators):
            task_info = self.load_task_info(task_id)
            self.archive_task(task_info)
            completed_tasks.append(task_id)
    
    return completed_tasks
```

### Scheduled Archiving
```python
def schedule_periodic_archiving(self):
    """Schedule periodic task archiving"""
    from apscheduler.schedulers.background import BackgroundScheduler
    
    scheduler = BackgroundScheduler()
    
    # Archive every 6 hours during active periods
    scheduler.add_job(
        self.auto_archive_completed_tasks,
        'interval',
        hours=6,
        start_date='2026-02-09 09:00:00'
    )
    
    # Deep cleanup every 24 hours
    scheduler.add_job(
        self.deep_cleanup_and_archive,
        'interval',
        hours=24,
        start_date='2026-02-09 02:00:00'
    )
    
    scheduler.start()
    return scheduler
```

## Usage Examples

### Example 1: Manual Task Archiving
```python
# After completing a major task
task_info = {
    "task_id": "embedding_model_research",
    "title": "Embedding Model Research and Implementation",
    "completed_at": datetime.now().isoformat(),
    "results": {
        "key_achievements": [
            "Installed sentence-transformers package",
            "Created embedding demonstration scripts",
            "Built personal knowledge base system",
            "Integrated with news management"
        ],
        "files_created": [
            "/Users/galthran2027/.openclaw/workspace/embedding_demo_simple.py",
            "/Users/galthran2027/.openclaw/workspace/personal_knowledge_base.py",
            "/Users/galthran2027/.openclaw/workspace/skills/embedding-news-manager/SKILL.md"
        ],
        "next_steps": [
            "Fine-tune model performance",
            "Optimize search speed",
            "Add more data sources"
        ]
    },
    "context_size": "Large",
    "cleanup_priority": "High"
}

archiver = TaskArchiver()
archiver.archive_task(task_info)
```

### Example 2: Automatic Context Optimization
```python
# Run automatic optimization after busy periods
archiver = TaskArchiver()

# Detect and archive completed tasks
completed = archiver.auto_archive_completed_tasks()
print(f"Archived {len(completed)} completed tasks")

# Clean up temporary files
temp_files_cleaned = archiver.cleanup_temporary_files()
print(f"Cleaned {len(temp_files_cleaned)} temporary files")

# Optimize memory usage
memory_stats = archiver.optimize_memory_usage()
print(f"Reduced context size by {memory_stats['reduction_percent']}%")
```

### Example 3: Task Review and Analysis
```python
# Review recent archived tasks
archiver = TaskArchiver()

# Get recent activity
recent_activity = archiver.get_recent_activity(days=7)

# Generate summary report
summary = archiver.generate_activity_summary()
print(f"Completed {summary['tasks_completed']} tasks in the last 7 days")
print(f"Archived {summary['files_archived']} files")
print(f"Reduced context by {summary['context_reduction']}%")
```

## Configuration

### Archive Settings
```python
archive_config = {
    "auto_archive": True,
    "archive_threshold_hours": 6,
    "deep_cleanup_hours": 24,
    "max_daily_tasks": 10,
    "max_context_size_mb": 100,
    "compression_level": "medium",
    "keep_recent_days": 7
}
```

### Memory Management
```python
memory_config = {
    "daily_memory": True,
    "long_term_index": True,
    "keyword_indexing": True,
    "deduplication": True,
    "compression": True,
    "backup_retention_days": 30
}
```

## File Structure
```
task-archiver/
├── SKILL.md
├── scripts/
│   ├── __init__.py
│   ├── archiver.py          # Main archiving logic
│   ├── detector.py          # Task completion detection
│   ├── memory_manager.py    # Memory management
│   └── cleanup.py          # Context cleanup
├── templates/
│   ├── task_archive.json
│   ├── memory_index.json
│   └── activity_report.md
└── config/
    ├── archive_settings.json
    └── memory_settings.json
```

## Benefits

### Performance Improvements
- **Reduced context size** for faster processing
- **Eliminated duplicates** for cleaner conversations
- **Organized file structure** for better accessibility
- **Optimized memory usage** for better performance

### Memory Management
- **Long-term storage** of important task results
- **Daily memory organization** for easy retrieval
- **Automatic cleanup** of temporary content
- **Deduplication** to save space

### User Experience
- **Cleaner conversations** without repetitive content
- **Faster response times** due to reduced context
- **Better task tracking** and history management
- **Improved organization** of workspace files

## Troubleshooting

### Common Issues
- **Archive files missing**: Check file permissions and paths
- **Memory index corruption**: Rebuild index from archive files
- **Context not reducing**: Check archive settings and thresholds
- **Task detection not working**: Verify completion indicators

### Best Practices
- **Archive regularly** to maintain performance
- **Monitor context size** after archiving
- **Backup important files** before cleanup
- **Review archived tasks** periodically for accuracy