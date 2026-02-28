#!/usr/bin/env python3
"""
任务归档器 - 主要的归档和清理脚本
自动处理已完成任务的归档和上下文清理
"""

import os
import json
import shutil
import time
from datetime import datetime, timedelta
from pathlib import Path
import hashlib

class TaskArchiver:
    """任务归档器类"""
    
    def __init__(self):
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        self.memory_dir = self.workspace / "memory"
        self.archive_dir = self.workspace / "archive"
        self.temp_dir = Path("/tmp")
        self.date = datetime.now().strftime("%Y年%m月%d日")
        
        # 创建必要的目录
        self.archive_dir.mkdir(parents=True, exist_ok=True)
        
    def check_environment(self):
        """检查环境配置"""
        print("🔍 检查任务归档环境...")
        
        checks = {
            "工作空间": self.check_workspace(),
            "内存目录": self.check_memory_dir(),
            "归档目录": self.check_archive_dir(),
            "临时目录": self.check_temp_dir()
        }
        
        all_ready = True
        for check_name, result in checks.items():
            status = "✅" if result["ready"] else "❌"
            print(f"   {status} {check_name}: {result['message']}")
            if not result["ready"]:
                all_ready = False
        
        return all_ready
    
    def check_workspace(self):
        """检查工作空间"""
        try:
            if self.workspace.exists() and self.workspace.is_dir():
                return {
                    "ready": True,
                    "message": f"工作空间就绪: {self.workspace}"
                }
            else:
                return {
                    "ready": False,
                    "message": "工作空间不存在或不是目录"
                }
        except Exception as e:
            return {
                "ready": False,
                "message": f"工作空间检查失败: {e}"
            }
    
    def check_memory_dir(self):
        """检查内存目录"""
        try:
            self.memory_dir.mkdir(parents=True, exist_ok=True)
            return {
                "ready": True,
                "message": f"内存目录就绪: {self.memory_dir}"
            }
        except Exception as e:
            return {
                "ready": False,
                "message": f"内存目录检查失败: {e}"
            }
    
    def check_archive_dir(self):
        """检查归档目录"""
        try:
            self.archive_dir.mkdir(parents=True, exist_ok=True)
            return {
                "ready": True,
                "message": f"归档目录就绪: {self.archive_dir}"
            }
        except Exception as e:
            return {
                "ready": False,
                "message": f"归档目录检查失败: {e}"
            }
    
    def check_temp_dir(self):
        """检查临时目录"""
        try:
            if self.temp_dir.exists() and self.temp_dir.is_dir():
                return {
                    "ready": True,
                    "message": f"临时目录就绪: {self.temp_dir}"
                }
            else:
                return {
                    "ready": False,
                    "message": "临时目录不存在"
                }
        except Exception as e:
            return {
                "ready": False,
                "message": f"临时目录检查失败: {e}"
            }
    
    def detect_completed_tasks(self):
        """检测已完成的任务"""
        print("🔍 检测已完成的任务...")
        
        completed_tasks = []
        
        # 检测完成的任务指标
        task_indicators = [
            self.check_recent_file_creation(),
            self.check_conversation_patterns(),
            self.check_time_based_completion(),
            self.check_user_signals()
        ]
        
        # 分析任务完成状态
        for indicator in task_indicators:
            if indicator["likely_complete"]:
                completed_tasks.append(indicator)
                print(f"   ✅ 检测到已完成的任务: {indicator['task_id']}")
        
        print(f"📋 共检测到 {len(completed_tasks)} 个可能已完成的任务")
        return completed_tasks
    
    def check_recent_file_creation(self):
        """检查最近的文件创建"""
        try:
            # 查找最近创建的文件
            recent_files = []
            search_dirs = [
                self.workspace,
                Path("/Users/galthran2027/Projects")
            ]
            
            for search_dir in search_dirs:
                if search_dir.exists():
                    for file_path in search_dir.rglob("*.py"):
                        if file_path.stat().st_mtime > (time.time() - 86400):  # 24小时内
                            recent_files.append(file_path)
            
            return {
                "task_id": "file_creation",
                "task_type": "文件创建",
                "likely_complete": len(recent_files) > 3,  # 创建了多个文件
                "evidence": f"最近24小时内创建了 {len(recent_files)} 个Python文件",
                "files": recent_files
            }
        except Exception as e:
            return {
                "task_id": "file_creation",
                "task_type": "文件创建",
                "likely_complete": False,
                "evidence": f"文件创建检查失败: {e}",
                "files": []
            }
    
    def check_conversation_patterns(self):
        """检查对话模式"""
        try:
            # 检查内存文件中的对话模式
            daily_memory = self.memory_dir / f"{datetime.now().strftime('%Y-%m-%d')}.md"
            
            if daily_memory.exists():
                content = daily_memory.read_text(encoding='utf-8')
                
                # 检查是否包含完成标志
                completion_indicators = [
                    "完成", "完成", "✅", "🎉", "结束", "finished", "completed"
                ]
                
                has_completion = any(indicator in content for indicator in completion_indicators)
                
                return {
                    "task_id": "conversation_pattern",
                    "task_type": "对话模式",
                    "likely_complete": has_completion,
                    "evidence": "检测到对话完成指标",
                    "memory_file": str(daily_memory)
                }
            
            return {
                "task_id": "conversation_pattern",
                "task_type": "对话模式",
                "likely_complete": False,
                "evidence": "未找到每日内存文件",
                "memory_file": None
            }
        except Exception as e:
            return {
                "task_id": "conversation_pattern",
                "task_type": "对话模式",
                "likely_complete": False,
                "evidence": f"对话模式检查失败: {e}",
                "memory_file": None
            }
    
    def check_time_based_completion(self):
        """基于时间的完成检查"""
        try:
            # 检查任务持续时间
            current_hour = datetime.now().hour
            
            # 如果时间较晚（晚上10点后），可能表明某些任务已完成
            if current_hour >= 22:
                return {
                    "task_id": "time_based",
                    "task_type": "时间指标",
                    "likely_complete": True,
                    "evidence": f"当前时间 {current_hour}:00，可能为任务完成时间",
                    "current_hour": current_hour
                }
            
            return {
                "task_id": "time_based",
                "task_type": "时间指标",
                "likely_complete": False,
                "evidence": f"当前时间 {current_hour}:00，不足以判断任务完成",
                "current_hour": current_hour
            }
        except Exception as e:
            return {
                "task_id": "time_based",
                "task_type": "时间指标",
                "likely_complete": False,
                "evidence": f"时间检查失败: {e}",
                "current_hour": None
            }
    
    def check_user_signals(self):
        """检查用户信号"""
        try:
            # 检查最近的对话中是否有用户完成信号
            daily_memory = self.memory_dir / f"{datetime.now().strftime('%Y-%m-%d')}.md"
            
            if daily_memory.exists():
                content = daily_memory.read_text(encoding='utf-8')
                
                # 检查用户完成信号
                completion_signals = [
                    "我已经完成了", "任务完成", "好了", "可以了", 
                    "结束了", "完成了", "没问题"
                ]
                
                for signal in completion_signals:
                    if signal in content:
                        return {
                            "task_id": "user_signal",
                            "task_type": "用户信号",
                            "likely_complete": True,
                            "evidence": f"检测到用户完成信号: '{signal}'",
                            "memory_file": str(daily_memory)
                        }
            
            return {
                "task_id": "user_signal",
                "task_type": "用户信号",
                "likely_complete": False,
                "evidence": "未检测到用户完成信号",
                "memory_file": str(daily_memory) if daily_memory.exists() else None
            }
        except Exception as e:
            return {
                "task_id": "user_signal",
                "task_type": "用户信号",
                "likely_complete": False,
                "evidence": f"用户信号检查失败: {e}",
                "memory_file": None
            }
    
    def archive_task(self, task_info):
        """归档单个任务"""
        print(f"📦 归档任务: {task_info.get('title', '未知任务')}")
        
        # 创建任务归档目录
        task_id = task_info.get('task_id', f"task_{int(time.time())}")
        task_archive_dir = self.archive_dir / "completed_tasks" / task_id
        task_archive_dir.mkdir(parents=True, exist_ok=True)
        
        # 归档任务信息
        archive_data = {
            "archived_at": datetime.now().isoformat(),
            "task_info": task_info,
            "workspace_stats": self.get_workspace_stats(),
            "context_info": {
                "context_size": task_info.get("context_size", "Unknown"),
                "cleanup_priority": task_info.get("cleanup_priority", "Medium"),
                "related_files": task_info.get("files_created", [])
            }
        }
        
        # 保存归档信息
        archive_file = task_archive_dir / "task_archive.json"
        with open(archive_file, 'w', encoding='utf-8') as f:
            json.dump(archive_data, f, ensure_ascii=False, indent=2)
        
        # 复制相关文件到归档目录
        files_copied = self.copy_task_files(task_info, task_archive_dir)
        
        # 存储到每日内存
        self.store_in_daily_memory(task_info, archive_file)
        
        print(f"   ✅ 任务已归档到: {task_archive_dir}")
        print(f"   📄 归档文件: {archive_file}")
        print(f"   📁 复制文件: {files_copied} 个")
        
        return task_archive_dir
    
    def copy_task_files(self, task_info, task_archive_dir):
        """复制任务相关文件到归档目录"""
        files_copied = 0
        
        if "files_created" in task_info:
            files_dir = task_archive_dir / "files"
            files_dir.mkdir(exist_ok=True)
            
            for file_path in task_info["files_created"]:
                source_path = Path(file_path)
                if source_path.exists():
                    dest_path = files_dir / source_path.name
                    
                    # 如果目标文件已存在，添加时间戳
                    if dest_path.exists():
                        dest_path = files_dir / f"{source_path.stem}_{int(time.time())}{source_path.suffix}"
                    
                    try:
                        shutil.copy2(source_path, dest_path)
                        files_copied += 1
                    except Exception as e:
                        print(f"   ⚠️ 复制文件失败: {source_path} -> {e}")
        
        return files_copied
    
    def store_in_daily_memory(self, task_info, archive_file):
        """存储到每日内存"""
        daily_memory = self.memory_dir / f"{datetime.now().strftime('%Y-%m-%d')}.md"
        
        with open(daily_memory, 'a', encoding='utf-8') as f:
            f.write(f"\n## 📦 归档任务: {task_info.get('title', '未知任务')}\n")
            f.write(f"- **任务ID**: {task_info.get('task_id', '未知')}\n")
            f.write(f"- **归档时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"- **关键成果**: {', '.join(task_info.get('results', {}).get('key_achievements', []))}\n")
            f.write(f"- **文件数量**: {len(task_info.get('files_created', []))}\n")
            f.write(f"- **归档位置**: {archive_file}\n")
            f.write(f"- **上下文清理**: {task_info.get('context_size', 'Unknown')}\n")
            f.write("---\n")
    
    def cleanup_temporary_files(self):
        """清理临时文件"""
        print("🧹 清理临时文件...")
        
        temp_files = []
        cleanup_count = 0
        
        # 查找临时文件
        temp_patterns = [
            "tmp/*",
            "temp_*",
            ".*tmp*",
            "cache*",
            "*.tmp",
            "temp/*"
        ]
        
        for pattern in temp_patterns:
            search_dirs = [self.temp_dir, Path("/tmp")]
            
            for search_dir in search_dirs:
                if search_dir.exists():
                    # 简单的文件匹配（实际中可以使用更复杂的模式）
                    for file_path in search_dir.rglob("*"):
                        if any(temp_str in str(file_path).lower() for temp_str in pattern.split("*")):
                            if file_path.exists() and file_path.is_file():
                                temp_files.append(file_path)
        
        # 清理临时文件
        for temp_file in temp_files:
            try:
                # 只删除最近的临时文件
                if temp_file.stat().st_mtime > (time.time() - 86400 * 7):  # 7天内
                    temp_file.unlink()
                    cleanup_count += 1
                    print(f"   🗑️ 删除临时文件: {temp_file}")
            except Exception as e:
                print(f"   ⚠️ 删除临时文件失败: {temp_file} -> {e}")
        
        print(f"   📊 清理完成: 删除了 {cleanup_count} 个临时文件")
        return cleanup_count
    
    def optimize_context_size(self):
        """优化上下文大小"""
        print("📊 优化上下文大小...")
        
        context_stats = {
            "before": self.analyze_context_usage(),
            "cleanup_actions": {},
            "after": None
        }
        
        # 执行各种清理操作
        cleanup_actions = {
            "remove_duplicates": self.remove_duplicate_content(),
            "compress_large_files": self.compress_large_files(),
            "archive_old_content": self.archive_old_content()
        }
        
        context_stats["cleanup_actions"] = cleanup_actions
        
        # 计算清理后的上下文大小
        context_stats["after"] = self.analyze_context_usage()
        
        # 计算优化效果
        before_size = context_stats["before"].get("total_size_mb", 0)
        after_size = context_stats["after"].get("total_size_mb", 0)
        
        if before_size > 0:
            reduction_percent = ((before_size - after_size) / before_size) * 100
            context_stats["reduction_percent"] = reduction_percent
            
            print(f"   📈 优化效果: 减少了 {reduction_percent:.1f}% ({before_size:.1f}MB -> {after_size:.1f}MB)")
        
        return context_stats
    
    def analyze_context_usage(self):
        """分析上下文使用情况"""
        try:
            total_files = 0
            total_size = 0
            large_files = []
            
            # 分析工作空间
            for file_path in self.workspace.rglob("*"):
                if file_path.is_file():
                    try:
                        file_size = file_path.stat().st_size
                        total_files += 1
                        total_size += file_size
                        
                        if file_size > 1024 * 1024:  # 大于1MB
                            large_files.append(str(file_path))
                    except Exception:
                        pass
            
            return {
                "total_files": total_files,
                "total_size_mb": total_size / (1024 * 1024),
                "large_files": large_files,
                "analysis_timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "error": f"上下文分析失败: {e}",
                "analysis_timestamp": datetime.now().isoformat()
            }
    
    def remove_duplicate_content(self):
        """删除重复内容"""
        print("   🔄 检测并删除重复内容...")
        
        removed_duplicates = 0
        
        try:
            # 简单的重复文件检测（基于文件内容哈希）
            file_hashes = {}
            duplicates = []
            
            for file_path in self.workspace.rglob("*.py"):
                try:
                    file_hash = self.calculate_file_hash(file_path)
                    if file_hash in file_hashes:
                        duplicates.append((file_path, file_hashes[file_hash]))
                    else:
                        file_hashes[file_hash] = file_path
                except Exception:
                    pass
            
            # 删除重复文件（保留第一个）
            for duplicate_file, original_file in duplicates[1:]:  # 跳过第一个保留
                try:
                    duplicate_file.unlink()
                    removed_duplicates += 1
                    print(f"      🗑️ 删除重复文件: {duplicate_file} (保留: {original_file})")
                except Exception as e:
                    print(f"      ⚠️ 删除重复文件失败: {duplicate_file} -> {e}")
            
            return {
                "duplicates_found": len(duplicates),
                "duplicates_removed": removed_duplicates
            }
        except Exception as e:
            return {
                "error": f"重复内容删除失败: {e}"
            }
    
    def calculate_file_hash(self, file_path):
        """计算文件哈希"""
        try:
            hasher = hashlib.md5()
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except Exception:
            return str(file_path.stat().st_mtime)
    
    def compress_large_files(self):
        """压缩大文件"""
        print("   🗜️ 压缩大文件...")
        
        compressed_files = 0
        
        try:
            for file_path in self.workspace.rglob("*.py"):
                try:
                    file_size = file_path.stat().st_size
                    if file_size > 50 * 1024:  # 大于50KB
                        # 简单压缩：创建压缩版本
                        compressed_path = file_path.with_suffix(file_path.suffix + '.compressed')
                        
                        with open(file_path, 'r', encoding='utf-8') as src:
                            content = src.read()
                        
                        # 简单的文本压缩（移除空白和注释）
                        compressed_content = self.compress_text(content)
                        
                        with open(compressed_path, 'w', encoding='utf-8') as dest:
                            dest.write(compressed_content)
                        
                        compressed_files += 1
                        print(f"      📦 压缩文件: {file_path} -> {compressed_path}")
                except Exception as e:
                    print(f"      ⚠️ 压缩文件失败: {file_path} -> {e}")
            
            return {
                "large_files_found": compressed_files,
                "files_compressed": compressed_files
            }
        except Exception as e:
            return {
                "error": f"大文件压缩失败: {e}"
            }
    
    def compress_text(self, text):
        """简单文本压缩"""
        # 移除多余空白
        lines = text.split('\n')
        compressed_lines = []
        
        for line in lines:
            line = line.strip()
            if line and not line.startswith('#'):  # 保留非空行和非注释
                compressed_lines.append(line)
        
        return '\n'.join(compressed_lines)
    
    def archive_old_content(self):
        """归档旧内容"""
        print("   📦 归档旧内容...")
        
        archived_count = 0
        
        try:
            # 查找旧的Python文件
            cutoff_time = time.time() - (30 * 24 * 3600)  # 30天前
            
            for file_path in self.workspace.rglob("*.py"):
                try:
                    if file_path.stat().st_mtime < cutoff_time:
                        # 移动到归档目录
                        archive_dir = self.archive_dir / "old_files"
                        archive_dir.mkdir(exist_ok=True)
                        
                        dest_path = archive_dir / file_path.name
                        if dest_path.exists():
                            dest_path = archive_dir / f"{file_path.stem}_{int(file_path.stat().st_mtime)}{file_path.suffix}"
                        
                        shutil.move(str(file_path), str(dest_path))
                        archived_count += 1
                        print(f"      📁 归档旧文件: {file_path} -> {dest_path}")
                except Exception as e:
                    print(f"      ⚠️ 归档旧文件失败: {file_path} -> {e}")
            
            return {
                "old_files_found": archived_count,
                "files_archived": archived_count
            }
        except Exception as e:
            return {
                "error": f"旧内容归档失败: {e}"
            }
    
    def generate_activity_summary(self):
        """生成活动摘要"""
        print("📋 生成活动摘要...")
        
        summary = {
            "date": self.date,
            "timestamp": datetime.now().isoformat(),
            "archived_tasks": 0,
            "files_cleaned": 0,
            "context_optimization": {},
            "recent_activity": []
        }
        
        # 检查今天的归档活动
        daily_memory = self.memory_dir / f"{datetime.now().strftime('%Y-%m-%d')}.md"
        if daily_memory.exists():
            content = daily_memory.read_text(encoding='utf-8')
            
            # 统计归档任务
            archive_count = content.count("📦 归档任务:")
            summary["archived_tasks"] = archive_count
            
            # 统计清理活动
            cleanup_count = content.count("🗑️ 删除")
            summary["files_cleaned"] = cleanup_count
        
        # 获取上下文优化统计
        context_stats = self.analyze_context_usage()
        summary["context_optimization"] = context_stats
        
        # 保存摘要
        summary_file = self.archive_dir / f"activity_summary_{datetime.now().strftime('%Y%m%d')}.json"
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        
        print(f"   📊 活动摘要已保存: {summary_file}")
        return summary
    
    def get_workspace_stats(self):
        """获取工作空间统计信息"""
        try:
            total_files = 0
            total_size = 0
            python_files = 0
            memory_files = 0
            
            for file_path in self.workspace.rglob("*"):
                if file_path.is_file():
                    total_files += 1
                    total_size += file_path.stat().st_size
                    
                    if file_path.suffix == '.py':
                        python_files += 1
                    
                    if 'memory' in str(file_path):
                        memory_files += 1
            
            return {
                "total_files": total_files,
                "total_size_mb": total_size / (1024 * 1024),
                "python_files": python_files,
                "memory_files": memory_files,
                "analysis_timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "error": f"工作空间统计失败: {e}"
            }
    
    def run_auto_archiving(self):
        """运行自动归档"""
        print("🚀 开始自动任务归档...")
        print("=" * 60)
        
        # 检查环境
        if not self.check_environment():
            print("❌ 环境配置不完整，无法继续归档")
            return False
        
        # 1. 检测已完成的任务
        completed_tasks = self.detect_completed_tasks()
        
        # 2. 归档任务
        archived_tasks = []
        for task in completed_tasks:
            if task["likely_complete"]:
                # 创建任务信息（模拟）
                task_info = {
                    "task_id": task["task_id"],
                    "title": f"{task['task_type']} 任务",
                    "completed_at": datetime.now().isoformat(),
                    "results": {
                        "key_achievements": ["任务已完成", "相关文件已创建"],
                        "files_created": [],  # 可以从task["files"]获取
                        "next_steps": []
                    },
                    "context_size": "Medium",
                    "cleanup_priority": "Medium"
                }
                
                # 归档任务
                archive_dir = self.archive_task(task_info)
                archived_tasks.append(archive_dir)
        
        # 3. 清理临时文件
        temp_files_cleaned = self.cleanup_temporary_files()
        
        # 4. 优化上下文大小
        context_stats = self.optimize_context_size()
        
        # 5. 生成活动摘要
        activity_summary = self.generate_activity_summary()
        
        # 显示完成信息
        print("\n🎊 自动归档完成!")
        print("=" * 60)
        print("✨ 归档统计:")
        print(f"   📦 归档任务: {len(archived_tasks)} 个")
        print(f"   🗑️ 清理文件: {temp_files_cleaned} 个")
        print(f"   📊 优化效果: {context_stats.get('reduction_percent', 0):.1f}% 上下文减少")
        print(f"   📋 活动摘要: {activity_summary['archived_tasks']} 个任务归档")
        
        print("\n📁 归档目录:")
        print(f"   🗂️ 主归档: {self.archive_dir}")
        summary_file = self.archive_dir / f"activity_summary_{datetime.now().strftime('%Y%m%d')}.json"
        print(f"   📄 活动摘要: {summary_file}")
        
        print("\n🎯 下一步:")
        print("   1. 检查归档的文件是否完整")
        print("   2. 验证上下文优化效果")
        print("   3. 根据需要调整归档策略")
        print("   4. 继续正常工作流程")
        
        return True

def main():
    """主函数"""
    print("🚀 任务归档器 - 自动归档和清理")
    print("=" * 80)
    print("这个工具会自动归档已完成的任务，清理临时文件，并优化上下文大小")
    print("=" * 80)
    
    archiver = TaskArchiver()
    
    try:
        success = archiver.run_auto_archiving()
        
        if success:
            print("\n✅ 任务归档器运行成功!")
            print("🎉 您的工作空间现在更整洁，响应速度更快了!")
        else:
            print("\n❌ 任务归档器运行失败")
            print("请检查环境配置并重试")
        
        return 0 if success else 1
        
    except Exception as e:
        print(f"❌ 归档过程中出现错误: {e}")
        return 1

if __name__ == "__main__":
    exit(main())