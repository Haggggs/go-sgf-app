"""
config-manager-skill - 配置管理技能
提供统一的配置文件管理、验证、备份和恢复功能

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import os
import shutil
import hashlib
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, List, Optional, Union
import logging

class ConfigManagerSkill:
    """配置管理技能"""
    
    def __init__(self, config_path: Optional[str] = None, backup_dir: Optional[str] = None):
        """
        初始化配置管理技能
        
        Args:
            config_path: 主配置文件路径
            backup_dir: 备份目录路径
        """
        self.skill_dir = Path(__file__).parent
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        
        # 设置路径
        self.config_path = Path(config_path) if config_path else (self.skill_dir / "config_manager.json")
        self.backup_dir = Path(backup_dir) if backup_dir else (self.skill_dir / "backups")
        self.templates_dir = self.skill_dir / "templates"
        
        # 确保目录存在
        self.backup_dir.mkdir(exist_ok=True)
        self.templates_dir.mkdir(exist_ok=True)
        
        # 加载配置
        self.config = self._load_config()
        self.logger = self._setup_logger()
        
        # 初始化配置文件索引
        self.config_index = self._load_config_index()
        
    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger('config_manager')
        logger.setLevel(logging.INFO)
        
        # 创建控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # 创建格式化器
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        
        # 添加处理器
        logger.addHandler(console_handler)
        
        return logger
    
    def _load_config(self) -> Dict[str, Any]:
        """加载技能配置"""
        try:
            if self.config_path.exists():
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            self.logger.error(f"配置文件加载失败: {e}")
        
        # 返回默认配置
        return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """获取默认配置"""
        return {
            "general": {
                "auto_backup": True,
                "backup_interval_hours": 24,
                "max_backups": 10,
                "validate_on_load": True,
                "log_level": "INFO",
                "backup_compression": False
            },
            "file_paths": {
                "config_dir": "/Users/galthran2027/.openclaw/workspace/configs",
                "backup_dir": str(self.backup_dir),
                "templates_dir": str(self.templates_dir)
            },
            "validation": {
                "check_syntax": True,
                "check_structure": True,
                "check_required_fields": True,
                "custom_validators": []
            },
            "security": {
                "backup_encryption": False,
                "file_permissions": "600",
                "hash_verification": True,
                "auto_cleanup": True
            }
        }
    
    def _load_config_index(self) -> Dict[str, Any]:
        """加载配置文件索引"""
        index_file = self.backup_dir / "config_index.json"
        try:
            if index_file.exists():
                with open(index_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception:
            pass
        
        # 返回空索引
        return {"configs": [], "backups": [], "templates": []}
    
    def _save_config_index(self):
        """保存配置文件索引"""
        index_file = self.backup_dir / "config_index.json"
        try:
            with open(index_file, 'w', encoding='utf-8') as f:
                json.dump(self.config_index, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"保存配置索引失败: {e}")
    
    def _calculate_file_hash(self, file_path: Path) -> str:
        """计算文件哈希值"""
        hash_md5 = hashlib.md5()
        try:
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except Exception:
            return ""
    
    def register_config(self, config_name: str, config_path: str, schema: Optional[Dict[str, Any]] = None) -> bool:
        """
        注册配置文件
        
        Args:
            config_name: 配置文件名称
            config_path: 配置文件路径
            schema: 配置验证模式
            
        Returns:
            注册是否成功
        """
        try:
            config_file = Path(config_path)
            
            if not config_file.exists():
                self.logger.error(f"配置文件不存在: {config_path}")
                return False
            
            # 验证配置文件
            if self.config["validation"]["validate_on_load"]:
                if not self.validate_config_file(config_path, schema):
                    self.logger.error(f"配置文件验证失败: {config_path}")
                    return False
            
            # 添加到索引
            config_info = {
                "name": config_name,
                "path": str(config_file.absolute()),
                "schema": schema,
                "registered_at": datetime.now().isoformat(),
                "last_modified": datetime.fromtimestamp(config_file.stat().st_mtime).isoformat(),
                "size": config_file.stat().st_size,
                "hash": self._calculate_file_hash(config_file),
                "type": self._detect_config_type(config_file)
            }
            
            # 检查是否已存在
            existing_index = next((c for c in self.config_index["configs"] if c["name"] == config_name), None)
            if existing_index:
                # 更新现有索引
                existing_index.update(config_info)
                self.logger.info(f"更新配置文件索引: {config_name}")
            else:
                # 添加新索引
                self.config_index["configs"].append(config_info)
                self.logger.info(f"注册新配置文件: {config_name}")
            
            self._save_config_index()
            return True
            
        except Exception as e:
            self.logger.error(f"注册配置文件失败: {e}")
            return False
    
    def _detect_config_type(self, config_file: Path) -> str:
        """检测配置文件类型"""
        try:
            if config_file.suffix.lower() == '.json':
                return "json"
            elif config_file.suffix.lower() == '.yaml' or config_file.suffix.lower() == '.yml':
                return "yaml"
            elif config_file.suffix.lower() == '.toml':
                return "toml"
            elif config_file.suffix.lower() == '.ini' or config_file.suffix.lower() == '.cfg':
                return "ini"
            else:
                return "unknown"
        except Exception:
            return "unknown"
    
    def validate_config_file(self, config_path: str, schema: Optional[Dict[str, Any]] = None) -> bool:
        """
        验证配置文件
        
        Args:
            config_path: 配置文件路径
            schema: 验证模式
            
        Returns:
            验证是否通过
        """
        try:
            config_file = Path(config_path)
            if not config_file.exists():
                self.logger.error(f"配置文件不存在: {config_path}")
                return False
            
            # 读取配置文件
            with open(config_file, 'r', encoding='utf-8') as f:
                if config_file.suffix.lower() == '.json':
                    config_data = json.load(f)
                else:
                    self.logger.warning(f"不支持的配置文件类型: {config_file.suffix}")
                    return False
            
            # 基础验证
            if self.config["validation"]["check_syntax"]:
                if not self._validate_syntax(config_data):
                    self.logger.error(f"配置文件语法错误: {config_path}")
                    return False
            
            # 结构验证
            if self.config["validation"]["check_structure"] and schema:
                if not self._validate_structure(config_data, schema):
                    self.logger.error(f"配置文件结构验证失败: {config_path}")
                    return False
            
            # 必需字段验证
            if self.config["validation"]["check_required_fields"] and schema:
                if not self._validate_required_fields(config_data, schema):
                    self.logger.error(f"配置文件缺少必需字段: {config_path}")
                    return False
            
            self.logger.info(f"配置文件验证通过: {config_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"验证配置文件失败: {e}")
            return False
    
    def _validate_syntax(self, config_data: Any) -> bool:
        """验证配置语法"""
        try:
            json.dumps(config_data, ensure_ascii=False, indent=2)
            return True
        except Exception:
            return False
    
    def _validate_structure(self, config_data: Dict[str, Any], schema: Dict[str, Any]) -> bool:
        """验证配置结构"""
        try:
            for key, expected_type in schema.get("type", {}).items():
                if key in config_data:
                    actual_type = type(config_data[key]).__name__
                    if actual_type != expected_type:
                        self.logger.error(f"字段类型不匹配: {key} 期望 {expected_type}, 实际 {actual_type}")
                        return False
            return True
        except Exception:
            return False
    
    def _validate_required_fields(self, config_data: Dict[str, Any], schema: Dict[str, Any]) -> bool:
        """验证必需字段"""
        try:
            required_fields = schema.get("required", [])
            for field in required_fields:
                if field not in config_data:
                    self.logger.error(f"缺少必需字段: {field}")
                    return False
            return True
        except Exception:
            return False
    
    def backup_config(self, config_name: str, backup_name: Optional[str] = None) -> bool:
        """
        备份配置文件
        
        Args:
            config_name: 配置文件名称
            backup_name: 备份名称，默认为时间戳
            
        Returns:
            备份是否成功
        """
        try:
            # 查找配置文件
            config_info = next((c for c in self.config_index["configs"] if c["name"] == config_name), None)
            if not config_info:
                self.logger.error(f"未找到配置文件: {config_name}")
                return False
            
            config_path = Path(config_info["path"])
            
            # 生成备份名称
            if not backup_name:
                backup_name = f"{config_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            # 创建备份文件
            backup_file = self.backup_dir / f"{backup_name}.json"
            
            # 复制配置文件
            shutil.copy2(config_path, backup_file)
            
            # 添加到备份索引
            backup_info = {
                "name": backup_name,
                "config_name": config_name,
                "original_path": str(config_path),
                "backup_path": str(backup_file.absolute()),
                "backup_time": datetime.now().isoformat(),
                "original_hash": config_info["hash"],
                "backup_hash": self._calculate_file_hash(backup_file),
                "size": backup_file.stat().st_size
            }
            
            self.config_index["backups"].append(backup_info)
            
            # 清理旧备份
            self._cleanup_old_backups()
            
            self._save_config_index()
            self.logger.info(f"配置文件备份成功: {config_name} -> {backup_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"备份配置文件失败: {e}")
            return False
    
    def _cleanup_old_backups(self):
        """清理旧的备份文件"""
        try:
            max_backups = self.config["general"]["max_backups"]
            if max_backups <= 0:
                return
            
            # 按时间排序备份
            backups = sorted(self.config_index["backups"], 
                           key=lambda x: x["backup_time"], reverse=True)
            
            # 删除超出限制的备份
            for backup in backups[max_backups:]:
                backup_path = Path(backup["backup_path"])
                if backup_path.exists():
                    backup_path.unlink()
                    self.logger.info(f"删除旧备份: {backup['name']}")
                
                # 从索引中删除
                self.config_index["backups"].remove(backup)
            
        except Exception as e:
            self.logger.error(f"清理旧备份失败: {e}")
    
    def restore_config(self, config_name: str, backup_name: str) -> bool:
        """
        恢复配置文件
        
        Args:
            config_name: 配置文件名称
            backup_name: 备份名称
            
        Returns:
            恢复是否成功
        """
        try:
            # 查找备份
            backup_info = next((b for b in self.config_index["backups"] 
                              if b["config_name"] == config_name and b["name"] == backup_name), None)
            if not backup_info:
                self.logger.error(f"未找到备份: {config_name}/{backup_name}")
                return False
            
            # 查找配置文件
            config_info = next((c for c in self.config_index["configs"] if c["name"] == config_name), None)
            if not config_info:
                self.logger.error(f"未找到配置文件: {config_name}")
                return False
            
            # 执行恢复
            backup_path = Path(backup_info["backup_path"])
            config_path = Path(config_info["path"])
            
            # 创建备份
            self.backup_config(config_name, f"restore_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
            
            # 恢复文件
            shutil.copy2(backup_path, config_path)
            
            # 更新索引
            config_info["last_modified"] = datetime.now().isoformat()
            config_info["hash"] = self._calculate_file_hash(config_path)
            
            self._save_config_index()
            self.logger.info(f"配置文件恢复成功: {config_name} <- {backup_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"恢复配置文件失败: {e}")
            return False
    
    def export_config(self, config_name: str, export_path: str, include_backups: bool = False) -> bool:
        """
        导出配置文件
        
        Args:
            config_name: 配置文件名称
            export_path: 导出路径
            include_backups: 是否包含备份
            
        Returns:
            导出是否成功
        """
        try:
            # 查找配置文件
            config_info = next((c for c in self.config_index["configs"] if c["name"] == config_name), None)
            if not config_info:
                self.logger.error(f"未找到配置文件: {config_name}")
                return False
            
            # 创建导出数据
            export_data = {
                "config": config_info,
                "export_time": datetime.now().isoformat(),
                "skill_version": "1.0.0"
            }
            
            # 添加备份信息
            if include_backups:
                config_backups = [b for b in self.config_index["backups"] 
                                if b["config_name"] == config_name]
                export_data["backups"] = config_backups
            
            # 写入导出文件
            export_file = Path(export_path)
            with open(export_file, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"配置文件导出成功: {config_name} -> {export_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"导出配置文件失败: {e}")
            return False
    
    def import_config(self, import_path: str, replace_existing: bool = False) -> bool:
        """
        导入配置文件
        
        Args:
            import_path: 导入文件路径
            replace_existing: 是否替换现有配置
            
        Returns:
            导入是否成功
        """
        try:
            import_file = Path(import_path)
            if not import_file.exists():
                self.logger.error(f"导入文件不存在: {import_path}")
                return False
            
            # 读取导入文件
            with open(import_file, 'r', encoding='utf-8') as f:
                import_data = json.load(f)
            
            # 导入主配置
            if "config" in import_data:
                config_info = import_data["config"]
                config_name = config_info["name"]
                
                if replace_existing or not any(c["name"] == config_name for c in self.config_index["configs"]):
                    success = self.register_config(
                        config_name, 
                        config_info["path"], 
                        config_info.get("schema")
                    )
                    if not success:
                        return False
                
                # 导入备份
                if "backups" in import_data and replace_existing:
                    for backup_info in import_data["backups"]:
                        backup_name = backup_info["name"]
                        backup_file = self.backup_dir / f"{backup_name}.json"
                        
                        # 复制备份文件
                        original_backup_path = Path(backup_info["backup_path"])
                        if original_backup_path.exists():
                            shutil.copy2(original_backup_path, backup_file)
                            
                            # 添加到索引
                            backup_info["backup_path"] = str(backup_file.absolute())
                            self.config_index["backups"].append(backup_info)
            
            self._save_config_index()
            self.logger.info(f"配置文件导入成功: {import_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"导入配置文件失败: {e}")
            return False
    
    def create_config_template(self, template_name: str, schema: Dict[str, Any]) -> bool:
        """
        创建配置模板
        
        Args:
            template_name: 模板名称
            schema: 模板模式
            
        Returns:
            创建是否成功
        """
        try:
            template_file = self.templates_dir / f"{template_name}.json"
            
            template_data = {
                "name": template_name,
                "schema": schema,
                "created_at": datetime.now().isoformat(),
                "description": schema.get("description", ""),
                "example": schema.get("example", {})
            }
            
            with open(template_file, 'w', encoding='utf-8') as f:
                json.dump(template_data, f, ensure_ascii=False, indent=2)
            
            # 更新模板索引
            if "templates" not in self.config_index:
                self.config_index["templates"] = []
            
            template_info = {
                "name": template_name,
                "path": str(template_file.absolute()),
                "created_at": datetime.now().isoformat()
            }
            
            # 检查是否已存在
            existing_template = next((t for t in self.config_index["templates"] if t["name"] == template_name), None)
            if existing_template:
                existing_template.update(template_info)
            else:
                self.config_index["templates"].append(template_info)
            
            self._save_config_index()
            self.logger.info(f"配置模板创建成功: {template_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"创建配置模板失败: {e}")
            return False
    
    def get_config_status(self, config_name: Optional[str] = None) -> Dict[str, Any]:
        """
        获取配置状态
        
        Args:
            config_name: 配置文件名称，None表示获取所有状态
            
        Returns:
            配置状态信息
        """
        try:
            if config_name:
                # 获取特定配置状态
                config_info = next((c for c in self.config_index["configs"] if c["name"] == config_name), None)
                if not config_info:
                    return {"error": f"未找到配置文件: {config_name}"}
                
                config_path = Path(config_info["path"])
                if config_path.exists():
                    current_hash = self._calculate_file_hash(config_path)
                    is_modified = current_hash != config_info["hash"]
                    last_modified = datetime.fromtimestamp(config_path.stat().st_mtime).isoformat()
                else:
                    is_modified = True
                    last_modified = None
                
                return {
                    "name": config_name,
                    "path": config_info["path"],
                    "type": config_info["type"],
                    "registered_at": config_info["registered_at"],
                    "original_modified": config_info["last_modified"],
                    "current_modified": last_modified,
                    "is_modified": is_modified,
                    "size": config_info["size"],
                    "backups_count": len([b for b in self.config_index["backups"] if b["config_name"] == config_name])
                }
            else:
                # 获取整体状态
                return {
                    "skill_version": "1.0.0",
                    "total_configs": len(self.config_index["configs"]),
                    "total_backups": len(self.config_index["backups"]),
                    "total_templates": len(self.config_index.get("templates", [])),
                    "backup_dir": str(self.backup_dir),
                    "last_index_update": self._get_last_index_update(),
                    "config_names": [c["name"] for c in self.config_index["configs"]]
                }
                
        except Exception as e:
            self.logger.error(f"获取配置状态失败: {e}")
            return {"error": str(e)}
    
    def _get_last_index_update(self) -> str:
        """获取索引最后更新时间"""
        try:
            index_file = self.backup_dir / "config_index.json"
            if index_file.exists():
                return datetime.fromtimestamp(index_file.stat().st_mtime).isoformat()
            return "从未更新"
        except Exception:
            return "未知"
    
    def auto_backup_all(self) -> int:
        """
        自动备份所有配置文件
        
        Returns:
            成功备份的数量
        """
        try:
            if not self.config["general"]["auto_backup"]:
                return 0
            
            success_count = 0
            for config_info in self.config_index["configs"]:
                if self.backup_config(config_info["name"]):
                    success_count += 1
            
            self.logger.info(f"自动备份完成: {success_count}/{len(self.config_index['configs'])} 个配置文件")
            return success_count
            
        except Exception as e:
            self.logger.error(f"自动备份失败: {e}")
            return 0
    
    def health_check(self) -> Dict[str, Any]:
        """执行健康检查"""
        try:
            health_status = {
                "status": "healthy",
                "timestamp": datetime.now().isoformat(),
                "checks": {}
            }
            
            # 检查备份目录
            backup_dir_status = self.backup_dir.exists() and os.access(self.backup_dir, os.W_OK)
            health_status["checks"]["backup_dir"] = {"status": "ok" if backup_dir_status else "error", "path": str(self.backup_dir)}
            
            # 检查配置文件
            config_files_status = []
            for config_info in self.config_index["configs"]:
                config_path = Path(config_info["path"])
                exists = config_path.exists()
                readable = os.access(config_path, os.R_OK) if exists else False
                config_files_status.append({
                    "name": config_info["name"],
                    "exists": exists,
                    "readable": readable
                })
            
            health_status["checks"]["config_files"] = {"status": "ok", "files": config_files_status}
            
            # 检查备份文件
            backup_files_count = len(self.config_index["backups"])
            health_status["checks"]["backup_files"] = {"status": "ok", "count": backup_files_count}
            
            # 检查磁盘空间
            try:
                disk_usage = shutil.disk_usage(self.backup_dir)
                health_status["checks"]["disk_space"] = {
                    "status": "ok" if disk_usage.free > 100 * 1024 * 1024 else "warning",
                    "free": disk_usage.free,
                    "total": disk_usage.total
                }
            except Exception:
                health_status["checks"]["disk_space"] = {"status": "error", "error": "无法获取磁盘信息"}
            
            return health_status
            
        except Exception as e:
            self.logger.error(f"健康检查失败: {e}")
            return {"status": "error", "error": str(e)}

# 使用示例
if __name__ == "__main__":
    # 创建技能实例
    skill = ConfigManagerSkill()
    
    # 显示技能状态
    print("=== 配置管理技能状态 ===")
    status = skill.get_config_status()
    print(json.dumps(status, indent=2, ensure_ascii=False))
    
    # 注册配置文件
    print("\n=== 注册配置文件 ===")
    success = skill.register_config("gmail_config", "/Users/galthran2027/.openclaw/workspace/gmail_complete_config.json")
    print(f"注册结果: {success}")
    
    # 备份配置文件
    if success:
        print("\n=== 备份配置文件 ===")
        backup_success = skill.backup_config("gmail_config")
        print(f"备份结果: {backup_success}")
        
        # 恢复配置文件
        print("\n=== 恢复配置文件 ===")
        backups = [b["name"] for b in skill.config_index["backups"] if b["config_name"] == "gmail_config"]
        if backups:
            restore_success = skill.restore_config("gmail_config", backups[-1])
            print(f"恢复结果: {restore_success}")
    
    # 健康检查
    print("\n=== 健康检查 ===")
    health = skill.health_check()
    print(f"健康状态: {health['status']}")