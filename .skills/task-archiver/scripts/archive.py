#!/usr/bin/env python3
"""
任务归档器和上下文清理工具
一次性任务完成后运行，存储结果并清理上下文
"""

import os
import json
import shutil
import gzip
import hashlib
from datetime import datetime, timedelta
from pathlib import Path
import argparse
import glob
import re

class TaskArchiver:
    """任务归档器"""
    
    def __init__(self, config_path=None):
        self.date = datetime.now().strftime("%Y年%m月%d日")
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 默认配置
        self.config = {
            "archive": {
                "auto_archive": True,
                "max_tasks_per_day": 10,
                "compression": True,
                "retention_days": 30
            },
            "cleanup": {
                "clear_temp": True,
                "remove_duplicates": True,
                "keep_recent": 5,
                "compress_output": False
            },
            "storage": {
                "path": str(Path.home() / "openclaw_archive"),
                "format": "json",
                "include_metadata": True
            }
        }
        
        # 加载配置文件（如果存在）
        if config_path:
            self.load_config(config_path)
        
        # 创建必要的目录
        self.setup_directories()
    
    def setup_directories(self):
        """设置归档目录结构"""
        self.archive_root = Path(self.config["storage"]["path"])
        self.tasks_dir = self.archive_root / "tasks" / datetime.now().strftime("%Y-%m")
        self.temp_dir = self.archive_root / "temp"
        self.logs_dir = self.archive_root / "logs"
        
        # 创建目录
        for directory in [self.tasks_dir, self.temp_dir, self.logs_dir]:
            directory.mkdir(parents=True, exist_ok=True)
        
        # 设置日志文件
        self.log_file = self.logs_dir / f"archive_log_{self.timestamp}.txt"
    
    def log(self, message, level="INFO"):
        """记录日志"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {level}: {message}"
        
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry + '\n')
        
        print(f"{log_entry}")
    
    def detect_completed_tasks(self):
        """检测已完成的任务"""
        self.log("开始检测已完成的任务...")
        
        tasks = []
        workspace = Path("/Users/galthran2027/.openclaw/workspace")
        
        # 检测新闻生成任务
        news_tasks = self.detect_news_tasks(workspace)
        tasks.extend(news_tasks)
        
        # 检测图像生成任务
        image_tasks = self.detect_image_tasks(workspace)
        tasks.extend(image_tasks)
        
        # 检测研究任务
        research_tasks = self.detect_research_tasks(workspace)
        tasks.extend(research_tasks)
        
        # 检测通用任务
        general_tasks = self.detect_general_tasks(workspace)
        tasks.extend(general_tasks)
        
        self.log(f"检测到 {len(tasks)} 个待归档任务")
        return tasks
    
    def detect_news_tasks(self, workspace):
        """检测新闻生成任务"""
        tasks = []
        reports_dir = workspace / "reports"
        
        if reports_dir.exists():
            # 查找新闻汇总文件
            news_files = list(reports_dir.glob("todays_news_summary_*.json")) + \
                        list(reports_dir.glob("enhanced_news_summary_*.json"))
            
            for file in news_files:
                if file.stat().st_size > 0:  # 确保文件非空
                    tasks.append({
                        "type": "news_generation",
                        "id": f"news_{file.stem}",
                        "path": str(file),
                        "size": file.stat().st_size,
                        "created": datetime.fromtimestamp(file.stat().st_ctime).isoformat(),
                        "metadata": {
                            "file": file.name,
                            "category": "news"
                        }
                    })
        
        return tasks
    
    def detect_image_tasks(self, workspace):
        """检测图像生成任务"""
        tasks = []
        tmp_dirs = Path("/Users/galthran2027/Projects/tmp")
        
        if tmp_dirs.exists():
            # 查找Z.AI图像生成目录
            zai_dirs = list(tmp_dirs.glob("zai-image-gen-*"))
            
            for directory in zai_dirs:
                if directory.is_dir():
                    # 查找生成记录和图像文件
                    record_files = list(directory.glob("generation_record.json"))
                    image_files = list(directory.glob("*.png")) + \
                                 list(directory.glob("*.jpg")) + \
                                 list(directory.glob("*.jpeg"))
                    
                    if record_files:
                        tasks.append({
                            "type": "image_generation",
                            "id": f"image_{directory.name}",
                            "path": str(directory),
                            "size": sum(f.stat().st_size for f in directory.glob("*")),
                            "created": directory.name.split("_")[-1],
                            "metadata": {
                                "directory": directory.name,
                                "images": len(image_files),
                                "records": len(record_files)
                            }
                        })
        
        return tasks
    
    def detect_research_tasks(self, workspace):
        """检测研究任务"""
        tasks = []
        research_dirs = workspace.glob("*/reports/*")
        
        for directory in research_dirs:
            if "browser_research" in directory.name:
                # 查找研究报告
                report_files = list(directory.glob("*report.json"))
                if report_files:
                    tasks.append({
                        "type": "research",
                        "id": f"research_{directory.name}",
                        "path": str(directory),
                        "size": sum(f.stat().st_size for f in directory.glob("*")),
                        "created": directory.name,
                        "metadata": {
                            "directory": directory.name,
                            "reports": len(report_files)
                        }
                    })
        
        return tasks
    
    def detect_general_tasks(self, workspace):
        """检测通用任务"""
        tasks = []
        
        # 查找其他任务类型的文件
        patterns = [
            ("embedding_demo", "embedding_*.py"),
            ("knowledge_base", "knowledge_*.py"),
            ("skills", "*/scripts/*.py")
        ]
        
        for task_type, pattern in patterns:
            files = list(workspace.glob(pattern))
            if files:
                # 取最新修改的文件
                latest_file = max(files, key=lambda x: x.stat().st_mtime)
                
                tasks.append({
                    "type": "general",
                    "id": f"{task_type}_{latest_file.stem}",
                    "path": str(latest_file),
                    "size": latest_file.stat().st_size,
                    "created": datetime.fromtimestamp(latest_file.stat().st_ctime).isoformat(),
                    "metadata": {
                        "file": latest_file.name,
                        "task_type": task_type
                    }
                })
        
        return tasks
    
    def archive_tasks(self, tasks):
        """归档任务"""
        self.log(f"开始归档 {len(tasks)} 个任务...")
        
        archived_count = 0
        total_size = 0
        
        for task in tasks:
            try:
                task_archive = self.archive_single_task(task)
                if task_archive:
                    archived_count += 1
                    total_size += task_archive["size"]
                    self.log(f"✅ 归档成功: {task['id']} ({task_archive['size']:,} 字节)")
                
                # 清理原始文件（可选）
                if self.config["cleanup"]["clear_temp"]:
                    self.cleanup_task_files(task)
                
            except Exception as e:
                self.log(f"❌ 归档失败: {task['id']} - {e}", "ERROR")
        
        # 创建归档索引
        index = self.create_archive_index(tasks, archived_count, total_size)
        
        summary = {
            "timestamp": self.timestamp,
            "total_tasks": len(tasks),
            "archived_tasks": archived_count,
            "total_size": total_size,
            "index_file": str(self.tasks_dir / "index.json"),
            "cleanup_results": self.cleanup_context()
        }
        
        # 保存归档摘要
        summary_file = self.tasks_dir / f"archive_summary_{self.timestamp}.json"
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        
        self.log(f"归档完成: {archived_count}/{len(tasks)} 任务成功归档")
        self.log(f"归档大小: {total_size:,} 字节")
        
        return summary
    
    def archive_single_task(self, task):
        """归档单个任务"""
        archive_data = {
            "task_info": {
                "id": task["id"],
                "type": task["type"],
                "original_path": task["path"],
                "created": task["created"],
                "archived_at": datetime.now().isoformat()
            },
            "metadata": task["metadata"],
            "files": []
        }
        
        # 处理不同类型的任务
        if task["type"] == "news_generation":
            archive_data = self.archive_news_task(task, archive_data)
        elif task["type"] == "image_generation":
            archive_data = self.archive_image_task(task, archive_data)
        elif task["type"] == "research":
            archive_data = self.archive_research_task(task, archive_data)
        else:
            archive_data = self.archive_general_task(task, archive_data)
        
        # 计算总大小
        total_size = sum(f["size"] for f in archive_data["files"])
        
        # 如果有文件，创建归档文件
        if archive_data["files"]:
            archive_file = self.tasks_dir / f"{task['id']}.json"
            
            with open(archive_file, 'w', encoding='utf-8') as f:
                json.dump(archive_data, f, ensure_ascii=False, indent=2)
            
            # 如果需要压缩
            if self.config["archive"]["compression"]:
                self.compress_file(archive_file)
            
            return {
                "size": total_size,
                "files": len(archive_data["files"]),
                "archive_file": str(archive_file)
            }
        
        return None
    
    def archive_news_task(self, task, archive_data):
        """归档新闻任务"""
        # 读取新闻数据
        with open(task["path"], 'r', encoding='utf-8') as f:
            news_data = json.load(f)
        
        archive_data["news_data"] = news_data
        
        # 添加相关文件
        reports_dir = Path(task["path"]).parent
        for pattern in ["*.txt", "usage_guide.txt"]:
            files = list(reports_dir.glob(pattern))
            for file in files:
                archive_data["files"].append({
                    "name": file.name,
                    "path": str(file),
                    "size": file.stat().st_size,
                    "type": "text"
                })
        
        return archive_data
    
    def archive_image_task(self, task, archive_data):
        """归档图像任务"""
        directory = Path(task["path"])
        
        # 添加目录中的所有文件
        for file in directory.glob("*"):
            if file.is_file():
                archive_data["files"].append({
                    "name": file.name,
                    "path": str(file),
                    "size": file.stat().st_size,
                    "type": self.get_file_type(file)
                })
        
        return archive_data
    
    def archive_research_task(self, task, archive_data):
        """归档研究任务"""
        directory = Path(task["path"])
        
        # 添加报告文件
        for file in directory.glob("*"):
            if file.is_file():
                archive_data["files"].append({
                    "name": file.name,
                    "path": str(file),
                    "size": file.stat().st_size,
                    "type": self.get_file_type(file)
                })
        
        return archive_data
    
    def archive_general_task(self, task, archive_data):
        """归档通用任务"""
        file_path = Path(task["path"])
        
        archive_data["files"].append({
            "name": file_path.name,
            "path": str(file_path),
            "size": file_path.stat().st_size,
            "type": "script"
        })
        
        return archive_data
    
    def get_file_type(self, file_path):
        """获取文件类型"""
        suffix = file_path.suffix.lower()
        
        type_map = {
            ".json": "data",
            ".txt": "text",
            ".png": "image",
            ".jpg": "image",
            ".jpeg": "image",
            ".py": "script",
            ".html": "web"
        }
        
        return type_map.get(suffix, "unknown")
    
    def compress_file(self, file_path):
        """压缩文件"""
        compressed_path = file_path.with_suffix(file_path.suffix + ".gz")
        
        with open(file_path, 'rb') as f_in:
            with gzip.open(compressed_path, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
        
        # 删除原文件
        os.remove(file_path)
        
        return compressed_path
    
    def cleanup_task_files(self, task):
        """清理任务文件"""
        try:
            if task["type"] == "image_generation":
                # 删除图像生成目录
                directory = Path(task["path"])
                if directory.exists():
                    shutil.rmtree(directory)
                    self.log(f"🧹 清理目录: {directory}")
            
            elif task["type"] == "news_generation":
                # 删除临时新闻文件
                file_path = Path(task["path"])
                if file_path.exists():
                    file_path.unlink()
                    self.log(f"🧹 清理文件: {file_path}")
            
        except Exception as e:
            self.log(f"⚠️ 清理失败: {e}", "WARNING")
    
    def create_archive_index(self, tasks, archived_count, total_size):
        """创建归档索引"""
        index = {
            "created_at": self.timestamp,
            "total_tasks": len(tasks),
            "archived_tasks": archived_count,
            "total_size": total_size,
            "tasks": []
        }
        
        for task in tasks:
            index["tasks"].append({
                "id": task["id"],
                "type": task["type"],
                "archived": True if task in [t for t in tasks if self.get_task_archive(t)] else False,
                "size": task["size"]
            })
        
        # 保存索引
        index_file = self.tasks_dir / "index.json"
        with open(index_file, 'w', encoding='utf-8') as f:
            json.dump(index, f, ensure_ascii=False, indent=2)
        
        return index
    
    def get_task_archive(self, task):
        """检查任务是否已归档"""
        archive_file = self.tasks_dir / f"{task['id']}.json"
        compressed_file = archive_file.with_suffix(archive_file.suffix + ".gz")
        
        return archive_file.exists() or compressed_file.exists()
    
    def cleanup_context(self):
        """清理上下文"""
        self.log("开始清理上下文...")
        
        cleanup_results = {
            "temp_files_cleaned": 0,
            "cache_cleared": False,
            "duplicates_removed": 0,
            "space_freed": 0
        }
        
        # 清理临时文件
        if self.config["cleanup"]["clear_temp"]:
            cleanup_results["temp_files_cleaned"] = self.cleanup_temp_files()
        
        # 清理缓存
        cleanup_results["cache_cleared"] = self.clear_cache()
        
        # 移除重复文件
        if self.config["cleanup"]["remove_duplicates"]:
            cleanup_results["duplicates_removed"] = self.remove_duplicates()
        
        # 保持最近的任务
        cleanup_results["space_freed"] = self.cleanup_old_archives()
        
        self.log("上下文清理完成")
        return cleanup_results
    
    def cleanup_temp_files(self):
        """清理临时文件"""
        cleaned_count = 0
        temp_patterns = [
            "/tmp/*.tmp",
            "/tmp/zai-image-gen-*",
            "/Users/galthran2027/.openclaw/workspace/temp/*",
            "/Users/galthran2027/.openclaw/workspace/reports/tmp/*"
        ]
        
        for pattern in temp_patterns:
            for file_path in glob.glob(pattern):
                try:
                    if os.path.isfile(file_path):
                        os.remove(file_path)
                        cleaned_count += 1
                    elif os.path.isdir(file_path):
                        shutil.rmtree(file_path)
                        cleaned_count += 1
                except Exception as e:
                    self.log(f"⚠️ 清理临时文件失败: {file_path} - {e}", "WARNING")
        
        return cleaned_count
    
    def clear_cache(self):
        """清理缓存"""
        try:
            # 这里可以添加具体的缓存清理逻辑
            # 清理Python缓存
            cache_dirs = [
                "/Users/galthran2027/.openclaw/workspace/__pycache__",
                "/Users/galthran2027/.openclaw/workspace/*/__pycache__"
            ]
            
            for pattern in cache_dirs:
                for cache_dir in glob.glob(pattern):
                    if os.path.isdir(cache_dir):
                        shutil.rmtree(cache_dir)
            
            return True
        except Exception as e:
            self.log(f"⚠️ 清理缓存失败: {e}", "WARNING")
            return False
    
    def remove_duplicates(self):
        """移除重复文件"""
        removed_count = 0
        # 这里可以添加重复文件检测和清理逻辑
        return removed_count
    
    def cleanup_old_archives(self):
        """清理旧归档文件"""
        freed_space = 0
        retention_days = self.config["archive"]["retention_days"]
        
        cutoff_date = datetime.now() - timedelta(days=retention_days)
        
        # 清理旧的归档文件
        for archive_file in self.tasks_dir.glob("*.json*"):
            file_date = datetime.fromtimestamp(archive_file.stat().st_ctime)
            if file_date < cutoff_date:
                try:
                    file_size = archive_file.stat().st_size
                    os.remove(archive_file)
                    freed_space += file_size
                except Exception as e:
                    self.log(f"⚠️ 清理旧归档失败: {archive_file} - {e}", "WARNING")
        
        return freed_space
    
    def generate_archive_report(self):
        """生成归档报告"""
        self.log("生成归档报告...")
        
        report = {
            "report_generated_at": datetime.now().isoformat(),
            "archive_summary": self.get_archive_summary(),
            "recent_activities": self.get_recent_activities(),
            "storage_stats": self.get_storage_stats(),
            "recommendations": self.get_recommendations()
        }
        
        report_file = self.archive_root / f"archive_report_{self.timestamp}.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        self.log(f"归档报告已生成: {report_file}")
        return report
    
    def get_archive_summary(self):
        """获取归档摘要"""
        summary = {
            "total_archived_tasks": 0,
            "total_size": 0,
            "by_type": {},
            "by_date": {}
        }
        
        index_file = self.tasks_dir / "index.json"
        if index_file.exists():
            with open(index_file, 'r', encoding='utf-8') as f:
                index = json.load(f)
            
            summary["total_archived_tasks"] = index["archived_tasks"]
            summary["total_size"] = index["total_size"]
            
            # 按类型统计
            for task in index["tasks"]:
                task_type = task["type"]
                if task_type not in summary["by_type"]:
                    summary["by_type"][task_type] = {"count": 0, "size": 0}
                
                summary["by_type"][task_type]["count"] += 1
                summary["by_type"][task_type]["size"] += task["size"]
        
        return summary
    
    def get_recent_activities(self):
        """获取最近活动"""
        activities = []
        
        # 读取最近的日志
        log_files = sorted(self.logs_dir.glob("*.txt"), key=lambda x: x.stat().st_mtime, reverse=True)
        
        for log_file in log_files[:5]:  # 取最近5个日志文件
            with open(log_file, 'r', encoding='utf-8') as f:
                activities.append({
                    "file": log_file.name,
                    "content": f.read()[:500]  # 只取前500字符
                })
        
        return activities
    
    def get_storage_stats(self):
        """获取存储统计"""
        stats = {
            "archive_size": 0,
            "file_count": 0,
            "largest_files": []
        }
        
        # 计算归档大小
        for file_path in self.tasks_dir.glob("*"):
            if file_path.is_file():
                file_size = file_path.stat().st_size
                stats["archive_size"] += file_size
                stats["file_count"] += 1
                
                # 记录最大的文件
                if len(stats["largest_files"]) < 5:
                    stats["largest_files"].append({
                        "name": file_path.name,
                        "size": file_size
                    })
                else:
                    # 替换最小的文件
                    min_file = min(stats["largest_files"], key=lambda x: x["size"])
                    if file_size > min_file["size"]:
                        min_file["name"] = file_path.name
                        min_file["size"] = file_size
        
        return stats
    
    def get_recommendations(self):
        """获取建议"""
        recommendations = []
        summary = self.get_archive_summary()
        
        if summary["total_size"] > 100 * 1024 * 1024:  # 100MB
            recommendations.append("建议启用压缩以节省存储空间")
        
        if summary["by_type"]:
            most_common_type = max(summary["by_type"].items(), key=lambda x: x[1]["count"])
            recommendations.append(f"最常见的任务类型: {most_common_type[0]}")
        
        if not os.access(self.archive_root, os.W_OK):
            recommendations.append("警告：归档目录写入权限不足")
        
        return recommendations
    
    def store_results(self, task_id, results, metadata=None, cleanup_after=True):
        """存储任务结果"""
        self.log(f"存储任务结果: {task_id}")
        
        archive_data = {
            "task_id": task_id,
            "stored_at": datetime.now().isoformat(),
            "results": results,
            "metadata": metadata or {}
        }
        
        # 存储文件
        archive_file = self.tasks_dir / f"{task_id}.json"
        with open(archive_file, 'w', encoding='utf-8') as f:
            json.dump(archive_data, f, ensure_ascii=False, indent=2)
        
        self.log(f"✅ 任务结果已存储: {archive_file}")
        
        # 清理
        if cleanup_after:
            self.cleanup_context()
        
        return archive_file
    
    def load_config(self, config_path):
        """加载配置文件"""
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                user_config = json.load(f)
                self.config.update(user_config)
        except Exception as e:
            self.log(f"⚠️ 配置文件加载失败: {e}", "WARNING")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='任务归档器和上下文清理工具')
    parser.add_argument('--task-id', type=str, help='要归档的特定任务ID')
    parser.add_argument('--task-type', type=str, help='要归档的任务类型')
    parser.add_argument('--output', type=str, help='自定义输出目录')
    parser.add_argument('--clean-context', action='store_true', help='同时清理上下文')
    parser.add_argument('--keep-last', type=int, help='保留最近的N个任务')
    parser.add_argument('--compress', action='store_true', help='压缩归档文件')
    parser.add_argument('--report', action='store_true', help='生成归档报告')
    parser.add_argument('--config', type=str, help='配置文件路径')
    
    args = parser.parse_args()
    
    # 创建归档器
    archiver = TaskArchiver(args.config)
    
    # 设置输出目录
    if args.output:
        archiver.config["storage"]["path"] = args.output
        archiver.setup_directories()
    
    # 设置压缩
    if args.compress:
        archiver.config["archive"]["compression"] = True
    
    # 执行归档
    if args.task_id:
        # 归档特定任务
        # 这里需要实现根据ID查找任务的逻辑
        print("归档特定任务功能待实现")
    else:
        # 自动检测并归档所有任务
        tasks = archiver.detect_completed_tasks()
        if tasks:
            archived = archiver.archive_tasks(tasks)
            
            # 清理上下文
            if args.clean_context or archiver.config["cleanup"]["clear_temp"]:
                cleanup_results = archiver.cleanup_context()
            
            # 生成报告
            if args.report:
                report = archiver.generate_archive_report()
            
            print("\n🎉 归档完成！")
            print(f"✅ 归档了 {len(tasks)} 个任务")
            print(f"📁 归档目录: {archiver.tasks_dir}")
            print(f"📄 日志文件: {archiver.log_file}")
        else:
            print("未找到待归档的任务")

if __name__ == "__main__":
    main()