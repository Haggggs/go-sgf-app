#!/usr/bin/env python3
"""
任务归档器演示脚本
展示如何使用Task Archiver技能进行任务归档和上下文清理
"""

import os
import json
from datetime import datetime
from pathlib import Path

def create_demo_files():
    """创建演示用的文件"""
    print("🔧 创建演示文件...")
    
    # 创建临时目录和文件
    demo_dir = Path("/Users/galthran2027/.openclaw/workspace/demo_archive")
    demo_dir.mkdir(exist_ok=True)
    
    # 创建模拟新闻文件
    news_data = {
        "date": "2026-02-09",
        "international": [
            {"title": "国际新闻1", "content": "内容1"},
            {"title": "国际新闻2", "content": "内容2"}
        ],
        "domestic": [
            {"title": "国内新闻1", "content": "内容1"}
        ]
    }
    
    with open(demo_dir / "demo_news.json", 'w', encoding='utf-8') as f:
        json.dump(news_data, f, ensure_ascii=False, indent=2)
    
    # 创建模拟图像生成目录
    image_dir = demo_dir / "zai-image-demo"
    image_dir.mkdir(exist_ok=True)
    
    # 创建模拟图像文件
    for i in range(3):
        with open(image_dir / f"image_{i}.json", 'w') as f:
            json.dump({"prompt": f"演示提示{i}"}, f)
    
    # 创建研究报告
    with open(demo_dir / "research_report.json", 'w') as f:
        json.dump({
            "topic": "AI研究",
            "findings": ["发现1", "发现2"]
        }, f)
    
    print("✅ 演示文件创建完成")
    return demo_dir

def run_archiver_demo():
    """运行归档器演示"""
    print("🚀 Task Archiver 演示")
    print("=" * 80)
    
    # 创建演示文件
    demo_dir = create_demo_files()
    
    # 导入归档器
    try:
        from archive import TaskArchiver
    except ImportError:
        print("❌ 无法导入TaskArchiver，请确保在正确目录运行")
        return
    
    # 创建归档器实例
    archiver = TaskArchiver()
    archiver.config["storage"]["path"] = str(demo_dir.parent / "demo_archive_output")
    
    # 检测已完成任务
    print("\n🔍 检测已完成任务...")
    tasks = archiver.detect_completed_tasks()
    
    if not tasks:
        print("未检测到任务，将使用演示任务")
        # 创建演示任务列表
        tasks = [
            {
                "type": "news_generation",
                "id": "demo_news_20260209",
                "path": str(demo_dir / "demo_news.json"),
                "size": 1024,
                "created": datetime.now().isoformat(),
                "metadata": {"category": "news"}
            },
            {
                "type": "image_generation",
                "id": "demo_images_zai",
                "path": str(demo_dir / "zai-image-demo"),
                "size": 2048,
                "created": datetime.now().isoformat(),
                "metadata": {"images": 3, "records": 3}
            },
            {
                "type": "research",
                "id": "demo_research_ai",
                "path": str(demo_dir),
                "size": 512,
                "created": datetime.now().isoformat(),
                "metadata": {"reports": 1}
            }
        ]
    
    print(f"📋 检测到 {len(tasks)} 个待归档任务:")
    for task in tasks:
        print(f"   • {task['id']} ({task['type']}, {task['size']} 字节)")
    
    # 归档任务
    print("\n📦 开始归档任务...")
    try:
        archived = archiver.archive_tasks(tasks)
        
        # 清理上下文
        print("\n🧹 清理上下文...")
        cleanup_results = archiver.cleanup_context()
        
        # 生成报告
        print("\n📊 生成归档报告...")
        report = archiver.generate_archive_report()
        
        print("\n🎊 归档演示完成!")
        
    except Exception as e:
        print(f"❌ 归档过程中出现错误: {e}")
        return
    
    # 显示结果
    print("\n📈 归档结果统计:")
    print(f"   📦 归档任务: {archived['archived_tasks']}/{archived['total_tasks']}")
    print(f"   💾 归档大小: {archived['total_size']:,} 字节")
    
    print("\n🧹 清理结果:")
    print(f"   🗑️ 清理临时文件: {cleanup_results['temp_files_cleaned']} 个")
    print(f"   🔄 缓存清理: {'✅' if cleanup_results['cache_cleared'] else '❌'}")
    print(f"   📊 释放空间: {cleanup_results['space_freed']:,} 字节")
    
    # 显示归档结构
    output_dir = Path(archiver.config["storage"]["path"])
    print(f"\n📁 归档目录结构:")
    print(f"   🗂️  输出目录: {output_dir}")
    
    if output_dir.exists():
        for item in output_dir.rglob("*"):
            if item.is_file():
                relative = item.relative_to(output_dir)
                size = item.stat().st_size
                print(f"   📄 {relative} ({size:,} 字节)")
            elif item.is_dir() and any(item.iterdir()):
                relative = item.relative_to(output_dir)
                print(f"   📁 {relative}/")

def demonstrate_single_task_storage():
    """演示单个任务存储"""
    print("\n🎯 单个任务存储演示")
    print("=" * 50)
    
    # 创建演示结果
    demo_results = {
        "task_id": "daily-news-20260209",
        "generated_at": datetime.now().isoformat(),
        "news_count": 40,
        "sources": ["xinhua", "bbc", "cnn"],
        "summary": "今日新闻汇总完成"
    }
    
    # 导入归档器
    try:
        from archive import TaskArchiver
    except ImportError:
        print("❌ 无法导入TaskArchiver")
        return
    
    # 创建归档器
    archiver = TaskArchiver()
    
    # 存储结果
    archive_file = archiver.store_results(
        task_id=demo_results["task_id"],
        results=demo_results,
        metadata={
            "type": "daily-news",
            "date": "2026-02-09",
            "sources_count": len(demo_results["sources"])
        },
        cleanup_after=False  # 演示中不自动清理
    )
    
    print(f"✅ 任务结果已存储: {archive_file}")
    
    # 验证存储
    if archive_file.exists():
        with open(archive_file, 'r', encoding='utf-8') as f:
            stored_data = json.load(f)
        
        print(f"📋 存储验证:")
        print(f"   🆔 任务ID: {stored_data['task_id']}")
        print(f"   📅 存储时间: {stored_data['stored_at']}")
        print(f"   📊 数据大小: {len(json.dumps(stored_data)):,} 字符")

def main():
    """主演示函数"""
    print("🎭 Task Archiver 技能综合演示")
    print("=" * 80)
    print("这个技能演示了如何自动归档完成的任务并清理上下文")
    print("避免重复信息，提高性能，并保持工作区整洁")
    print("=" * 80)
    
    try:
        # 运行归档器演示
        run_archiver_demo()
        
        # 演示单个任务存储
        demonstrate_single_task_storage()
        
        print("\n🎊 所有演示完成!")
        print("✨ Task Archiver 技能已成功展示!")
        print("\n🎯 您现在可以:")
        print("   • 自动检测和归档完成的任务")
        print("   • 清理临时文件和缓存")
        print("   • 生成归档报告")
        print("   • 管理存储空间")
        print("   • 保持工作区整洁")
        
    except Exception as e:
        print(f"❌ 演示过程中出现错误: {e}")
        print("请检查Task Archiver技能的配置和依赖项")

if __name__ == "__main__":
    main()