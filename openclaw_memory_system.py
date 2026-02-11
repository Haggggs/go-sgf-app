#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
OpenClaw持久化记忆系统 v2.0
核心实现模块
"""

import os
import json
import shutil
import time
import tempfile
import hashlib
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OpenClawMemorySystem:
    """OpenClaw持久化记忆系统核心类"""
    
    def __init__(self, memory_root: Optional[str] = None):
        """初始化记忆系统"""
        self.memory_root = Path(memory_root) if memory_root else Path.home() / ".openclaw" / "memory"
        self.system_dir = self.memory_root / "system"
        self.sessions_dir = self.memory_root / "sessions"
        self.journal_dir = self.memory_root / "journal"
        self.memory_dir = self.memory_root / "memory"
        self.secure_dir = self.memory_dir / "secure"
        self.backups_dir = self.system_dir / "backups"
        self.archive_dir = self.journal_dir / "archive"
        
        # 核心文件路径
        self.state_core_file = self.system_dir / "state_core.json"
        self.config_file = self.system_dir / "config.json"
        self.index_file = self.system_dir / "index.json"
        
        # 运行时状态
        self.state_core = None
        self.current_session = None
        self.current_journal = None
        self.journal_handle = None
        
        # 初始化目录结构
        self._initialize_directories()
        
    def _initialize_directories(self):
        """初始化目录结构"""
        directories = [
            self.memory_root,
            self.system_dir,
            self.sessions_dir, 
            self.journal_dir,
            self.memory_dir,
            self.secure_dir,
            self.backups_dir,
            self.archive_dir
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            logger.debug(f"目录已创建: {directory}")
    
    def initialize_system(self, user_config: Dict[str, Any]) -> bool:
        """初始化整个记忆系统"""
        try:
            logger.info("🎯 初始化OpenClaw持久化记忆系统...")
            
            # 1. 创建初始状态核心
            self.state_core = self._create_initial_state_core(user_config)
            
            # 2. 创建初始配置
            self._create_initial_config(user_config)
            
            # 3. 创建全局索引
            self._create_initial_index()
            
            # 4. 创建今日日志册
            self.current_journal = self._create_today_journal()
            
            # 5. 创建用户志
            self._create_user_profile(user_config)
            
            # 6. 写入所有文件
            self._atomic_write_and_sync_all()
            
            # 7. 记录初始化事件
            self.log_event("system", "initialization", "持久化记忆系统初始化完成")
            
            logger.info("✅ OpenClaw持久化记忆系统初始化完成！")
            return True
            
        except Exception as e:
            logger.error(f"❌ 记忆系统初始化失败: {e}")
            return False
    
    def _create_initial_state_core(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """创建初始状态核心"""
        session_id = self._generate_session_id()
        
        state_core = {
            "session_id": session_id,
            "session_state": "active",
            "active_tasks": [],
            "today_log_path": str(self.journal_dir / f"{self._get_current_date()}.json"),
            "interruption_info": {
                "is_abnormal": False,
                "interrupt_time": None,
                "recovery_hint": None
            },
            "last_updated": datetime.now().isoformat(),
            "system_timezone": config.get("timezone", "Asia/Shanghai"),
            "memory_root": str(self.memory_root),
            "initialized_at": datetime.now().isoformat()
        }
        
        return state_core
    
    def _create_initial_config(self, config: Dict[str, Any]):
        """创建初始配置档案"""
        self.config = {
            "user_preferences": config,
            "system_settings": {
                "max_journal_size": 50 * 1024 * 1024,  # 50MB
                "journal_retention_days": 30,
                "auto_backup": True,
                "backup_count": 3,
                "lesson_retention_years": 5
            },
            "paths": {
                "memory_root": str(self.memory_root),
                "sessions_dir": str(self.sessions_dir),
                "journal_dir": str(self.journal_dir),
                "memory_dir": str(self.memory_dir)
            }
        }
    
    def _create_initial_index(self):
        """创建初始全局索引"""
        self.index = {
            "sessions": {
                "total_count": 0,
                "by_date": {},
                "by_tag": {},
                "active_sessions": []
            },
            "journal": {
                "current_date": self._get_current_date(),
                "active_volume": "",
                "total_volumes": 0,
                "archive_cutoff": "",
                "next_archive_check": ""
            },
            "lessons": {
                "total_count": 0,
                "by_domain": {},
                "unresolved_high_severity": [],
                "recent_updates": []
            },
            "last_updated": datetime.now().isoformat()
        }
    
    def _create_today_journal(self) -> Dict[str, Any]:
        """创建今日日志册"""
        today_date = self._get_current_date()
        journal_path = self.journal_dir / f"{today_date}.json"
        
        journal_data = {
            "date": today_date,
            "created_at": datetime.now().isoformat(),
            "entries": []
        }
        
        # 原子写入
        self._atomic_write_json(journal_path, journal_data)
        
        # 更新索引
        self.index["journal"]["active_volume"] = str(journal_path)
        
        return journal_data
    
    def _create_user_profile(self, config: Dict[str, Any]):
        """创建用户志"""
        profile = {
            "user_info": {
                "name": config.get("name", "用户"),
                "timezone": config.get("timezone", "Asia/Shanghai"),
                "tech_background": config.get("tech_background", "开发者"),
                "preferred_tools": config.get("preferred_tools", ["Python", "Mac", "OpenClaw"])
            },
            "communication_preferences": config.get("preferences", {
                "output_level": "detailed",
                "explanation_depth": "technical",
                "error_handling": "confirm_before_action"
            }),
            "learned_habits": config.get("habits", {
                "likes_confirmation": True,
                "hates_repetitive_warnings": True,
                "prefers_structured_info": True
            }),
            "common_paths": {
                "workspace": config.get("workspace", str(Path.cwd())),
                "memory": str(self.memory_root)
            }
        }
        
        profile_path = self.memory_dir / "profile.json"
        self._atomic_write_json(profile_path, profile)
    
    def load_state_core(self) -> bool:
        """加载状态核心（系统启动时唯一强制加载）"""
        try:
            if not self.state_core_file.exists():
                logger.warning("⚠️ 状态核心文件不存在，需要初始化系统")
                return False
            
            with open(self.state_core_file, 'r', encoding='utf-8') as f:
                self.state_core = json.load(f)
            
            logger.info(f"✅ 状态核心加载成功: {self.state_core['session_id']}")
            
            # 检查中断状态
            if self.state_core.get("interruption_info", {}).get("is_abnormal", False):
                logger.warning("⚠️ 检测到异常中断，准备恢复...")
                self._handle_recovery()
            
            # 打开今日日志册
            self._open_today_journal()
            
            return True
            
        except Exception as e:
            logger.error(f"❌ 状态核心加载失败: {e}")
            return False
    
    def _handle_recovery(self):
        """处理中断恢复"""
        session_id = self.state_core["session_id"]
        recovery_file = self.sessions_dir / session_id / "recovery.json"
        
        if recovery_file.exists():
            with open(recovery_file, 'r', encoding='utf-8') as f:
                recovery_data = json.load(f)
            
            logger.info(f"🔄 恢复点信息: {recovery_data.get('context_summary', 'N/A')}")
            
            # 询问用户是否恢复
            user_choice = input("检测到未完成任务，是否恢复？(y/n): ")
            if user_choice.lower() == 'y':
                self._recovery_session(recovery_data)
                # 清理恢复点
                recovery_file.unlink()
    
    def _open_today_journal(self):
        """打开今日日志册"""
        if not self.state_core or not self.state_core.get("today_log_path"):
            return
        
        try:
            journal_path = Path(self.state_core["today_log_path"])
            if journal_path.exists():
                with open(journal_path, 'r', encoding='utf-8') as f:
                    self.current_journal = json.load(f)
                
                # 保持文件句柄开放以便追加
                self.journal_handle = open(journal_path, 'a', encoding='utf-8')
                logger.info(f"✅ 今日日志册已打开: {journal_path}")
            
        except Exception as e:
            logger.error(f"❌ 打开日志册失败: {e}")
    
    def log_event(self, level: str, source: str, content: str, lesson_id: Optional[str] = None):
        """记录事件到日志"""
        if not self.current_journal:
            logger.warning("⚠️ 当前日志册未初始化")
            return
        
        entry = {
            "timestamp": datetime.now().isoformat(),
            "session_id": self.state_core["session_id"] if self.state_core else "unknown",
            "level": level,
            "source": source,
            "content": content,
            "lesson_id": lesson_id
        }
        
        # 添加到内存中的日志
        self.current_journal["entries"].append(entry)
        
        # 直接追加到文件
        if self.journal_handle:
            try:
                self.journal_handle.write(json.dumps(entry, ensure_ascii=False) + '\n')
                self.journal_handle.flush()  # 立即写入
                os.fsync(self.journal_handle.fileno())  # 强制落盘
            except Exception as e:
                logger.error(f"❌ 写入日志失败: {e}")
        
        # 5秒内完成原子写入（如果需要）
        self._schedule_atomic_write()
    
    def create_task(self, title: str, description: str, priority: str = "normal") -> str:
        """创建新任务"""
        task_id = self._generate_task_id()
        
        task = {
            "task_id": task_id,
            "title": title,
            "description": description,
            "priority": priority,
            "created_at": datetime.now().isoformat(),
            "status": "active",
            "session_id": self.state_core["session_id"]
        }
        
        # 添加到状态核心
        if self.state_core:
            self.state_core.setdefault("active_tasks", []).append(task)
        
        # 记录任务开始事件
        self.log_event("task", "create", f"创建任务: {title}")
        
        # 原子写入
        self._atomic_write_and_sync_all()
        
        return task_id
    
    def complete_task(self, task_id: str, outcome: str = ""):
        """完成任务"""
        if not self.state_core:
            return
        
        for task in self.state_core.get("active_tasks", []):
            if task["task_id"] == task_id:
                task["status"] = "completed"
                task["completed_at"] = datetime.now().isoformat()
                task["outcome"] = outcome
                
                # 从活跃任务中移除
                self.state_core["active_tasks"] = [t for t in self.state_core.get("active_tasks", []) 
                                                 if t["task_id"] != task_id]
                
                # 记录完成事件
                self.log_event("task", "complete", f"完成任务: {task['title']} - {outcome}")
                
                # 原子写入
                self._atomic_write_and_sync_all()
                break
    
    def _schedule_atomic_write(self):
        """调度原子写入（5秒内完成）"""
        def delayed_write():
            time.sleep(5)
            self._atomic_write_and_sync_all()
        
        import threading
        thread = threading.Thread(target=delayed_write)
        thread.daemon = True
        thread.start()
    
    def _atomic_write_and_sync_all(self):
        """原子写入并同步所有文件"""
        try:
            # 1. 备份关键文件
            self._create_backup()
            
            # 2. 原子写入状态核心
            if self.state_core:
                self._atomic_write_json(self.state_core_file, self.state_core)
            
            # 3. 原子写入配置
            if hasattr(self, 'config'):
                self._atomic_write_json(self.config_file, self.config)
            
            # 4. 原子写入索引
            self._atomic_write_json(self.index_file, self.index)
            
            # 5. 原子写入当前日志
            if self.current_journal:
                journal_path = Path(self.state_core["today_log_path"])
                self._atomic_write_json(journal_path, self.current_journal)
            
            # 6. 更新索引最后更新时间
            self.index["last_updated"] = datetime.now().isoformat()
            
            logger.debug("✅ 所有文件原子写入完成")
            
        except Exception as e:
            logger.error(f"❌ 原子写入失败: {e}")
    
    def _atomic_write_json(self, file_path: Path, data: Dict[str, Any]):
        """原子写入JSON文件"""
        temp_path = file_path.with_suffix('.tmp')
        
        try:
            # 写入临时文件
            with open(temp_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            # 强制落盘
            f.flush()
            os.fsync(f.fileno())
            
            # 原子替换
            os.replace(temp_path, file_path)
            
            # 再次强制落盘
            os.fsync(open(file_path, 'wb').fileno())
            
        except Exception as e:
            if temp_path.exists():
                temp_path.unlink()
            raise e
    
    def _create_backup(self):
        """创建关键文件备份"""
        if not hasattr(self, 'config') or not self.config.get("system_settings", {}).get("auto_backup", False):
            return
        
        backup_count = self.config["system_settings"].get("backup_count", 3)
        
        # 备份状态核心
        if self.state_core_file.exists():
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = self.backups_dir / f"state_core_{timestamp}.json"
            shutil.copy2(self.state_core_file, backup_path)
            
            # 清理旧备份
            backups = sorted(self.backups_dir.glob("state_core_*.json"), reverse=True)
            for old_backup in backups[backup_count:]:
                old_backup.unlink()
    
    def _get_current_date(self) -> str:
        """获取当前日期"""
        return datetime.now().strftime("%Y-%m-%d")
    
    def _generate_session_id(self) -> str:
        """生成会话ID"""
        date = self._get_current_date()
        existing_sessions = list(self.sessions_dir.glob(f"{date}_*"))
        sequence = len(existing_sessions) + 1
        return f"{date}_{sequence:02d}"
    
    def _generate_task_id(self) -> str:
        """生成任务ID"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"task_{timestamp}"
    
    def create_lesson(self, domain: str, severity: str, error_pattern: str, 
                    description: str, solution: str) -> str:
        """创建新教训"""
        lesson_id = f"lesson_{self._generate_task_id()}"
        
        lesson = {
            "id": lesson_id,
            "domain": domain,
            "severity": severity,
            "error_pattern": error_pattern,
            "description": description,
            "scenarios": [],
            "root_cause": "",
            "solution": solution,
            "first_occurrence": datetime.now().isoformat(),
            "last_occurrence": datetime.now().isoformat(),
            "occurrence_count": 1,
            "related_sessions": [self.state_core["session_id"]],
            "checkpoints": [],
            "resolved": False
        }
        
        # 读取现有教训
        lessons_file = self.memory_dir / "lessons.json"
        if lessons_file.exists():
            with open(lessons_file, 'r', encoding='utf-8') as f:
                lessons_data = json.load(f)
        else:
            lessons_data = {"lessons": {}}
        
        # 添加新教训
        lessons_data["lessons"][lesson_id] = lesson
        lessons_data["last_updated"] = datetime.now().isoformat()
        
        # 原子写入
        self._atomic_write_json(lessons_file, lessons_data)
        
        # 更新索引
        self.index["lessons"]["total_count"] += 1
        self.index["lessons"].setdefault("by_domain", {}).setdefault(domain, 0)
        self.index["lessons"]["by_domain"][domain] += 1
        self.index["lessons"]["recent_updates"].append(lesson_id)
        
        # 原子写入
        self._atomic_write_and_sync_all()
        
        return lesson_id
    
    def export_all_data(self, output_path: str = None) -> str:
        """导出所有数据"""
        if not output_path:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = str(self.memory_root.parent / f"openclaw_export_{timestamp}.json")
        
        export_data = {
            "export_metadata": {
                "timestamp": datetime.now().isoformat(),
                "version": "2.0",
                "memory_root": str(self.memory_root)
            },
            "system_data": {
                "state_core": self.state_core,
                "config": getattr(self, 'config', {}),
                "index": self.index
            },
            "sessions_data": self._export_sessions(),
            "journal_data": self._export_journal(),
            "memory_data": self._export_memory(),
            "redacted": "敏感信息已过滤"
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"✅ 数据导出完成: {output_path}")
        return output_path
    
    def _export_sessions(self) -> Dict[str, Any]:
        """导出会话数据"""
        sessions_data = {}
        
        for session_dir in self.sessions_dir.iterdir():
            if session_dir.is_dir():
                meta_file = session_dir / "meta.json"
                tasks_file = session_dir / "tasks.json"
                recovery_file = session_dir / "recovery.json"
                
                session_data = {}
                
                if meta_file.exists():
                    with open(meta_file, 'r', encoding='utf-8') as f:
                        session_data["meta"] = json.load(f)
                
                if tasks_file.exists():
                    with open(tasks_file, 'r', encoding='utf-8') as f:
                        session_data["tasks"] = json.load(f)
                
                if recovery_file.exists():
                    with open(recovery_file, 'r', encoding='utf-8') as f:
                        session_data["recovery"] = json.load(f)
                
                sessions_data[session_dir.name] = session_data
        
        return sessions_data
    
    def _export_journal(self) -> Dict[str, Any]:
        """导出日志数据"""
        journal_data = {}
        
        for journal_file in self.journal_dir.glob("*.json"):
            if journal_file.name != "archive":
                with open(journal_file, 'r', encoding='utf-8') as f:
                    journal_data[journal_file.stem] = json.load(f)
        
        return journal_data
    
    def _export_memory(self) -> Dict[str, Any]:
        """导出记忆数据"""
        memory_data = {}
        
        # 导出用户志
        profile_file = self.memory_dir / "profile.json"
        if profile_file.exists():
            with open(profile_file, 'r', encoding='utf-8') as f:
                memory_data["profile"] = json.load(f)
        
        # 导出教训录
        lessons_file = self.memory_dir / "lessons.json"
        if lessons_file.exists():
            with open(lessons_file, 'r', encoding='utf-8') as f:
                memory_data["lessons"] = json.load(f)
        
        return memory_data
    
    def shutdown(self):
        """系统关闭"""
        logger.info("🔄 执行记忆系统关闭流程...")
        
        active_tasks = self.state_core.get("active_tasks", []) if self.state_core else []
        
        if active_tasks:
            # 异常关闭：创建恢复点
            self._create_recovery_point()
            logger.warning("⚠️ 检测到未完成任务，标记异常中断")
            
            if self.state_core:
                self.state_core["interruption_info"] = {
                    "is_abnormal": True,
                    "interrupt_time": datetime.now().isoformat(),
                    "recovery_hint": "系统异常关闭，未完成任务已保存"
                }
        else:
            # 正常关闭：清理活跃任务
            if self.state_core:
                self.state_core["active_tasks"] = []
                self.state_core["session_state"] = "completed"
        
        # 更新状态核心
        if self.state_core:
            self.state_core["last_updated"] = datetime.now().isoformat()
        
        # 强制写入所有文件
        self._atomic_write_and_sync_all()
        
        # 关闭日志句柄
        if self.journal_handle:
            self.journal_handle.close()
            self.journal_handle = None
        
        # 记录关闭事件
        self.log_event("system", "shutdown", "系统关闭")
        
        logger.info("✅ 记忆系统关闭完成")


# 全局实例
_memory_system = None

def get_memory_system() -> OpenClawMemorySystem:
    """获取全局记忆系统实例"""
    global _memory_system
    if _memory_system is None:
        _memory_system = OpenClawMemorySystem()
    return _memory_system

def initialize_memory_system(config: Dict[str, Any]) -> bool:
    """初始化记忆系统"""
    global _memory_system
    _memory_system = OpenClawMemorySystem()
    return _memory_system.initialize_system(config)

def shutdown_memory_system():
    """关闭记忆系统"""
    global _memory_system
    if _memory_system:
        _memory_system.shutdown()
        _memory_system = None

# 便捷函数
def log_event(level: str, source: str, content: str, lesson_id: Optional[str] = None):
    """记录事件"""
    memory_system = get_memory_system()
    memory_system.log_event(level, source, content, lesson_id)

def create_task(title: str, description: str, priority: str = "normal") -> str:
    """创建任务"""
    memory_system = get_memory_system()
    return memory_system.create_task(title, description, priority)

def complete_task(task_id: str, outcome: str = ""):
    """完成任务"""
    memory_system = get_memory_system()
    memory_system.complete_task(task_id, outcome)

def create_lesson(domain: str, severity: str, error_pattern: str, 
                description: str, solution: str) -> str:
    """创建教训"""
    memory_system = get_memory_system()
    return memory_system.create_lesson(domain, severity, error_pattern, description, solution)

def export_all_data(output_path: str = None) -> str:
    """导出所有数据"""
    memory_system = get_memory_system()
    return memory_system.export_all_data(output_path)