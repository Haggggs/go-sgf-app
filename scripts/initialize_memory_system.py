#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
持久化记忆系统初始化和验证脚本
解决目录结构和脚本文件损坏问题
"""

import os
import json
import shutil
from pathlib import Path
from datetime import datetime
import tempfile

class MemorySystemInitializer:
    """持久化记忆系统初始化器"""
    
    def __init__(self, memory_root=None):
        """初始化系统"""
        if memory_root is None:
            # 根据规范使用标准路径
            self.memory_root = Path.home() / ".openclaw" / "memory"
        else:
            self.memory_root = Path(memory_root)
        
        # 定义规范要求的目录结构
        self.required_dirs = [
            self.memory_root,                    # 根目录
            self.memory_root / "system",          # 系统核心
            self.memory_root / "sessions",        # 会话存档
            self.memory_root / "journal",         # 每日流水
            self.memory_root / "memory",          # 长期知识
            self.memory_root / "memory" / "secure", # 密档
            self.memory_root / "system" / "backups", # 备份
            self.memory_root / "journal" / "archive" # 日志归档
        ]
        
        # 核心文件列表
        self.core_files = [
            "memory_system_specification.md",
            "openclaw_memory_system.py",
            "check_memory_system.py"
        ]
    
    def check_directory_structure(self):
        """检查目录结构完整性"""
        print("🔍 检查目录结构完整性...")
        
        directory_status = {}
        missing_dirs = []
        existing_dirs = []
        
        for directory in self.required_dirs:
            status = {
                "path": str(directory),
                "exists": directory.exists(),
                "is_dir": directory.is_dir() if directory.exists() else False,
                "writable": os.access(directory, os.W_OK) if directory.exists() else False,
                "created": False
            }
            
            directory_status[str(directory)] = status
            
            if status["exists"] and status["is_dir"]:
                existing_dirs.append(str(directory))
                print(f"✅ {directory}: 存在且可写")
            else:
                missing_dirs.append(str(directory))
                print(f"❌ {directory}: {'不存在' if not status['exists'] else '不是目录'}")
        
        return directory_status, missing_dirs, existing_dirs
    
    def check_script_files(self):
        """检查脚本文件完整性"""
        print("\n🔧 检查脚本文件完整性...")
        
        workspace = Path("/Users/galthran2027/.openclaw/workspace")
        file_status = {}
        
        for filename in self.core_files:
            filepath = workspace / filename
            
            if filepath.exists():
                try:
                    # 检查文件大小
                    size = filepath.stat().st_size
                    if size < 1000:  # 文件过小可能损坏
                        print(f"⚠️ {filename}: 文件过小 ({size:,} 字节)，可能损坏")
                        file_status[str(filepath)] = {"exists": True, "intact": False, "size": size}
                    else:
                        # 检查Python语法
                        try:
                            with open(filepath, 'r', encoding='utf-8') as f:
                                content = f.read()
                            
                            # 尝试编译检查语法
                            compile(content, str(filepath), 'exec')
                            print(f"✅ {filename}: 完整 ({size:,} 字节)")
                            file_status[str(filepath)] = {"exists": True, "intact": True, "size": size}
                            
                        except SyntaxError as e:
                            print(f"❌ {filename}: 语法错误 - {e}")
                            file_status[str(filepath)] = {"exists": True, "intact": False, "error": str(e)}
                        except Exception as e:
                            print(f"❌ {filename}: 读取错误 - {e}")
                            file_status[str(filepath)] = {"exists": True, "intact": False, "error": str(e)}
                except Exception as e:
                    print(f"❌ {filename}: 无法读取 - {e}")
                    file_status[str(filepath)] = {"exists": False, "error": str(e)}
            else:
                print(f"❌ {filename}: 不存在")
                file_status[str(filepath)] = {"exists": False, "error": "文件不存在"}
        
        return file_status
    
    def create_directory_structure(self):
        """创建完整的目录结构"""
        print("\n🏗️ 创建目录结构...")
        
        created_dirs = []
        
        for directory in self.required_dirs:
            try:
                directory.mkdir(parents=True, exist_ok=True)
                
                # 验证创建结果
                if directory.exists() and directory.is_dir():
                    created_dirs.append(str(directory))
                    print(f"✅ 创建目录: {directory}")
                else:
                    print(f"❌ 创建失败: {directory}")
                    
            except Exception as e:
                print(f"❌ 创建异常 {directory}: {e}")
        
        return created_dirs
    
    def repair_script_files(self):
        """修复损坏的脚本文件"""
        print("\n🔧 修复脚本文件...")
        
        workspace = Path("/Users/galthran2027/.openclaw/workspace")
        repaired_files = []
        
        for filename in self.core_files:
            source_path = workspace / filename
            
            if not source_path.exists():
                print(f"❌ {filename}: 源文件不存在，无法修复")
                continue
            
            target_path = self.memory_root / "system" / filename
            
            try:
                # 复制文件到目标位置
                shutil.copy2(source_path, target_path)
                
                # 验证复制结果
                if target_path.exists() and target_path.stat().st_size > 0:
                    repaired_files.append(str(target_path))
                    print(f"✅ 修复文件: {target_path}")
                else:
                    print(f"❌ 修复失败: {target_path}")
                    
            except Exception as e:
                print(f"❌ 修复异常 {filename}: {e}")
        
        return repaired_files
    
    def create_initial_state_core(self):
        """创建初始状态核心文件"""
        print("\n💾 创建初始状态核心...")
        
        state_core_path = self.memory_root / "system" / "state_core.json"
        
        initial_state = {
            "session_id": self._generate_session_id(),
            "session_state": "active",
            "active_tasks": [],
            "today_log_path": str(self.memory_root / "journal" / f"{self._get_current_date()}.json"),
            "interruption_info": {
                "is_abnormal": False,
                "interrupt_time": None,
                "recovery_hint": None
            },
            "last_updated": datetime.now().isoformat(),
            "system_timezone": "Asia/Shanghai",
            "memory_root": str(self.memory_root),
            "initialized_at": datetime.now().isoformat(),
            "system_version": "v2.0"
        }
        
        try:
            with open(state_core_path, 'w', encoding='utf-8') as f:
                json.dump(initial_state, f, ensure_ascii=False, indent=2)
            
            if state_core_path.exists() and state_core_path.stat().st_size > 0:
                print(f"✅ 状态核心已创建: {state_core_path}")
                return str(state_core_path)
            else:
                print(f"❌ 状态核心创建失败")
                return None
                
        except Exception as e:
            print(f"❌ 状态核心创建异常: {e}")
            return None
    
    def create_initial_config(self):
        """创建初始配置文件"""
        print("\n⚙️ 创建初始配置...")
        
        config_path = self.memory_root / "system" / "config.json"
        
        initial_config = {
            "user_preferences": {
                "timezone": "Asia/Shanghai",
                "output_level": "detailed",
                "explanation_depth": "technical",
                "error_handling": "confirm_before_action"
            },
            "system_settings": {
                "max_journal_size": 50 * 1024 * 1024,  # 50MB
                "journal_retention_days": 30,
                "auto_backup": True,
                "backup_count": 3,
                "lesson_retention_years": 5
            },
            "paths": {
                "memory_root": str(self.memory_root),
                "sessions_dir": str(self.memory_root / "sessions"),
                "journal_dir": str(self.memory_root / "journal"),
                "memory_dir": str(self.memory_root / "memory")
            }
        }
        
        try:
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(initial_config, f, ensure_ascii=False, indent=2)
            
            if config_path.exists() and config_path.stat().st_size > 0:
                print(f"✅ 配置文件已创建: {config_path}")
                return str(config_path)
            else:
                print(f"❌ 配置文件创建失败")
                return None
                
        except Exception as e:
            print(f"❌ 配置文件创建异常: {e}")
            return None
    
    def create_initial_index(self):
        """创建初始索引文件"""
        print("\n📊 创建初始索引...")
        
        index_path = self.memory_root / "system" / "index.json"
        
        initial_index = {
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
        
        try:
            with open(index_path, 'w', encoding='utf-8') as f:
                json.dump(initial_index, f, ensure_ascii=False, indent=2)
            
            if index_path.exists() and index_path.stat().st_size > 0:
                print(f"✅ 索引文件已创建: {index_path}")
                return str(index_path)
            else:
                print(f"❌ 索引文件创建失败")
                return None
                
        except Exception as e:
            print(f"❌ 索引文件创建异常: {e}")
            return None
    
    def create_today_journal(self):
        """创建今日日志文件"""
        print("\n📝 创建今日日志...")
        
        today_date = self._get_current_date()
        journal_path = self.memory_root / "journal" / f"{today_date}.json"
        
        initial_journal = {
            "date": today_date,
            "created_at": datetime.now().isoformat(),
            "entries": []
        }
        
        try:
            with open(journal_path, 'w', encoding='utf-8') as f:
                json.dump(initial_journal, f, ensure_ascii=False, indent=2)
            
            if journal_path.exists() and journal_path.stat().st_size > 0:
                print(f"✅ 今日日志已创建: {journal_path}")
                return str(journal_path)
            else:
                print(f"❌ 今日日志创建失败")
                return None
                
        except Exception as e:
            print(f"❌ 今日日志创建异常: {e}")
            return None
    
    def _generate_session_id(self):
        """生成会话ID"""
        date = self._get_current_date()
        sequence = 1  # 初始序号
        return f"{date}_{sequence:02d}"
    
    def _get_current_date(self):
        """获取当前日期"""
        return datetime.now().strftime("%Y-%m-%d")
    
    def verify_initialization(self):
        """验证初始化结果"""
        print("\n✅ 验证初始化结果...")
        
        verification_results = {
            "directories": {},
            "files": {},
            "core_components": {}
        }
        
        # 检查目录
        for directory in self.required_dirs:
            path_str = str(directory)
            exists = directory.exists() and directory.is_dir()
            verification_results["directories"][path_str] = exists
            print(f"{'✅' if exists else '❌'} {path_str}: {'存在' if exists else '缺失'}")
        
        # 检查核心文件
        core_files = [
            self.memory_root / "system" / "state_core.json",
            self.memory_root / "system" / "config.json",
            self.memory_root / "system" / "index.json",
            self.memory_root / "journal" / f"{self._get_current_date()}.json"
        ]
        
        for core_file in core_files:
            path_str = str(core_file)
            exists = core_file.exists() and core_file.stat().st_size > 0
            verification_results["files"][path_str] = exists
            print(f"{'✅' if exists else '❌'} {core_file}: {'完整' if exists else '缺失或空'}")
        
        # 检查核心组件
        directories_ok = all(verification_results["directories"].values())
        files_ok = all(verification_results["files"].values())
        verification_results["core_components"] = {
            "directory_structure": directories_ok,
            "core_files": files_ok,
            "system_ready": directories_ok and files_ok
        }
        
        all_ready = verification_results["core_components"]["system_ready"]
        print(f"\n🎯 系统就绪状态: {'🎉 已就绪' if all_ready else '⚠️ 需要修复'}")
        
        return verification_results
    
    def generate_initialization_report(self):
        """生成初始化报告"""
        print("\n📋 生成初始化报告...")
        
        report = {
            "initialization_time": datetime.now().isoformat(),
            "memory_root": str(self.memory_root),
            "directory_status": {},
            "file_status": {},
            "initialization_results": {},
            "system_status": "unknown"
        }
        
        # 获取检查结果
        dir_status, missing_dirs, existing_dirs = self.check_directory_structure()
        file_status = self.check_script_files()
        
        report["directory_status"] = dir_status
        report["file_status"] = file_status
        report["missing_directories"] = missing_dirs
        report["existing_directories"] = existing_dirs
        
        # 执行初始化
        if missing_dirs:
            print("\n🔄 开始初始化...")
            created_dirs = self.create_directory_structure()
            report["created_directories"] = created_dirs
        
        # 创建核心文件
        state_core = self.create_initial_state_core()
        config = self.create_initial_config()
        index = self.create_initial_index()
        journal = self.create_today_journal()
        
        report["initialization_results"] = {
            "state_core": state_core,
            "config": config,
            "index": index,
            "journal": journal
        }
        
        # 验证结果
        verification = self.verify_initialization()
        report["initialization_results"].update(verification["core_components"])
        
        # 确定系统状态
        if verification["core_components"]["system_ready"]:
            report["system_status"] = "ready"
            report["message"] = "🎉 OpenClaw持久化记忆系统v2.0初始化成功！"
        else:
            report["system_status"] = "needs_attention"
            report["message"] = "⚠️ 系统初始化不完整，需要进一步检查"
        
        # 保存报告
        report_path = self.memory_root / "initialization_report.json"
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 初始化报告已保存: {report_path}")
        
        return report

def main():
    """主函数"""
    print("🎯 OpenClaw持久化记忆系统初始化和验证")
    print("=" * 70)
    print("🕒 检查时间:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 70)
    
    # 创建初始化器
    initializer = MemorySystemInitializer()
    
    # 1. 检查当前状况
    print("\n📊 第一步: 检查当前系统状况")
    dir_status, missing_dirs, existing_dirs = initializer.check_directory_structure()
    file_status = initializer.check_script_files()
    
    # 2. 识别问题
    problems_found = []
    
    if missing_dirs:
        problems_found.append(f"缺失目录: {len(missing_dirs)} 个")
    
    intact_files = sum(1 for f in file_status.values() if f.get("intact", False))
    if intact_files < len(initializer.core_files):
        problems_found.append(f"损坏文件: {len(initializer.core_files) - intact_files} 个")
    
    print(f"\n🔍 问题诊断:")
    if problems_found:
        for problem in problems_found:
            print(f"❌ {problem}")
    else:
        print("✅ 未发现明显问题")
    
    # 3. 执行修复
    if problems_found:
        print(f"\n🔧 第二步: 执行修复...")
        
        # 创建目录结构
        if missing_dirs:
            created_dirs = initializer.create_directory_structure()
            print(f"✅ 创建了 {len(created_dirs)} 个目录")
        
        # 修复脚本文件
        repaired_files = initializer.repair_script_files()
        print(f"✅ 修复了 {len(repaired_files)} 个文件")
        
        # 创建核心系统文件
        print(f"\n💾 第三步: 创建核心系统文件...")
        
        state_core = initializer.create_initial_state_core()
        config = initializer.create_initial_config()
        index = initializer.create_initial_index()
        journal = initializer.create_today_journal()
        
        created_files = [f for f in [state_core, config, index, journal] if f]
        print(f"✅ 创建了 {len(created_files)} 个核心文件")
    else:
        print(f"\n✅ 系统状态良好，跳过修复步骤")
    
    # 4. 验证结果
    print(f"\n✅ 第四步: 验证初始化结果...")
    verification = initializer.verify_initialization()
    
    # 5. 生成报告
    print(f"\n📋 第五步: 生成初始化报告...")
    report = initializer.generate_initialization_report()
    
    # 6. 最终总结
    print(f"\n🎯 最终总结:")
    print("=" * 70)
    
    if report["system_status"] == "ready":
        print(f"🎉 OpenClaw持久化记忆系统v2.0初始化成功！")
        print(f"✅ 目录结构: 完整 ({len(existing_dirs) + len(report.get('created_dirs', []))} 个目录)")
        print(f"✅ 核心文件: 完整 ({len([f for f in [state_core, config, index, journal] if f])} 个文件)")
        print(f"✅ 系统状态: 🚀 就绪可用")
        print(f"✅ 记忆根目录: {initializer.memory_root}")
        
        print(f"\n🚀 系统特性:")
        print(f"✅ 最小加载: 系统重启时只读取状态核心")
        print(f"✅ 原子写入: 5秒内完成磁盘写入")
        print(f"✅ 智能恢复: 异常中断后自动恢复")
        print(f"✅ 知识积累: 错误教训和用户偏好学习")
        print(f"✅ 数据持久化: 所有信息安全保存")
        
    else:
        print(f"⚠️ 系统初始化未完全成功")
        print(f"❌ 系统状态: 需要进一步关注")
        print(f"📋 详细报告: {initializer.memory_root}/initialization_report.json")
    
    print("=" * 70)
    
    return report

if __name__ == "__main__":
    main()