"""
api-key-manager-skill - API密钥管理技能
提供安全的API密钥存储、验证、轮换和管理功能

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import os
import hashlib
import base64
import secrets
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, List, Optional, Union
import logging

class APIKeyManagerSkill:
    """API密钥管理技能"""
    
    def __init__(self, config_path: Optional[str] = None, storage_dir: Optional[str] = None):
        """
        初始化API密钥管理技能
        
        Args:
            config_path: 配置文件路径
            storage_dir: 存储目录路径
        """
        self.skill_dir = Path(__file__).parent
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        
        # 设置路径
        self.config_path = Path(config_path) if config_path else (self.skill_dir / "api_key_manager.json")
        self.storage_dir = Path(storage_dir) if storage_dir else (self.skill_dir / "api_keys")
        self.encrypted_storage = self.storage_dir / "encrypted"
        self.decrypted_storage = self.storage_dir / "decrypted"
        
        # 确保目录存在
        self.storage_dir.mkdir(exist_ok=True)
        self.encrypted_storage.mkdir(exist_ok=True)
        self.decrypted_storage.mkdir(exist_ok=True)
        
        # 加载配置
        self.config = self._load_config()
        self.logger = self._setup_logger()
        
        # 初始化密钥管理系统
        self.encryption_key = self._get_or_create_encryption_key()
        self.key_index = self._load_key_index()
        
    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger('api_key_manager')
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
            "security": {
                "encryption_enabled": True,
                "key_rotation_days": 90,
                "auto_rotation": False,
                "backup_encryption": True,
                "max_failed_attempts": 5,
                "lockout_duration_minutes": 15
            },
            "storage": {
                "storage_dir": str(self.storage_dir),
                "encrypted_dir": str(self.encrypted_storage),
                "decrypted_dir": str(self.decrypted_storage),
                "backup_dir": str(self.storage_dir / "backups"),
                "max_backups": 10
            },
            "validation": {
                "key_format_validation": True,
                "api_endpoint_validation": True,
                "rate_limit_monitoring": True,
                "usage_tracking": True
            },
            "general": {
                "log_level": "INFO",
                "auto_cleanup": True,
                "cleanup_days": 30,
                "audit_log": True,
                "notification_enabled": False
            }
        }
    
    def _get_or_create_encryption_key(self) -> bytes:
        """获取或创建加密密钥"""
        key_file = self.storage_dir / ".encryption_key"
        
        if key_file.exists():
            try:
                with open(key_file, 'rb') as f:
                    return f.read()
            except Exception:
                pass
        
        # 生成新的加密密钥
        encryption_key = secrets.token_bytes(32)  # 256-bit AES密钥
        
        # 保存加密密钥
        try:
            with open(key_file, 'wb') as f:
                f.write(encryption_key)
            
            # 设置文件权限
            os.chmod(key_file, 0o600)
            
            self.logger.info("生成新的加密密钥")
            return encryption_key
            
        except Exception as e:
            self.logger.error(f"保存加密密钥失败: {e}")
            return b''
    
    def _load_key_index(self) -> Dict[str, Any]:
        """加载密钥索引"""
        index_file = self.storage_dir / "key_index.json"
        try:
            if index_file.exists():
                with open(index_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception:
            pass
        
        # 返回空索引
        return {"keys": [], "backups": [], "audit": []}
    
    def _save_key_index(self):
        """保存密钥索引"""
        index_file = self.storage_dir / "key_index.json"
        try:
            with open(index_file, 'w', encoding='utf-8') as f:
                json.dump(self.key_index, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"保存密钥索引失败: {e}")
    
    def _encrypt_data(self, data: str) -> str:
        """加密数据"""
        if not self.config["security"]["encryption_enabled"]:
            return data
        
        try:
            # 这里使用简单的XOR加密作为示例
            # 在生产环境中应该使用更强的加密算法如AES
            encoded = data.encode('utf-8')
            key_encoded = self.encryption_key
            
            # 如果密钥长度不够，重复使用
            if len(encoded) > len(key_encoded):
                key_encoded = (key_encoded * ((len(encoded) // len(key_encoded)) + 1))[:len(encoded)]
            else:
                key_encoded = key_encoded[:len(encoded)]
            
            # XOR加密
            encrypted = bytes([a ^ b for a, b in zip(encoded, key_encoded)])
            
            # Base64编码
            encrypted_b64 = base64.b64encode(encrypted).decode('utf-8')
            
            return f"encrypted:{encrypted_b64}"
            
        except Exception as e:
            self.logger.error(f"加密数据失败: {e}")
            return data
    
    def _decrypt_data(self, encrypted_data: str) -> str:
        """解密数据"""
        if not encrypted_data.startswith("encrypted:"):
            return encrypted_data
        
        try:
            # 移除前缀
            encrypted_b64 = encrypted_data[10:]
            
            # Base64解码
            encrypted = base64.b64decode(encrypted_b64)
            
            # XOR解密
            key_encoded = self.encryption_key
            if len(encrypted) > len(key_encoded):
                key_encoded = (key_encoded * ((len(encrypted) // len(key_encoded)) + 1))[:len(encrypted)]
            else:
                key_encoded = key_encoded[:len(encrypted)]
            
            decrypted = bytes([a ^ b for a, b in zip(encrypted, key_encoded)])
            
            return decrypted.decode('utf-8')
            
        except Exception as e:
            self.logger.error(f"解密数据失败: {e}")
            return encrypted_data
    
    def register_api_key(self, api_name: str, api_key: str, service_info: Optional[Dict[str, Any]] = None) -> bool:
        """
        注册API密钥
        
        Args:
            api_name: API名称
            api_key: API密钥
            service_info: 服务信息
            
        Returns:
            注册是否成功
        """
        try:
            # 验证密钥格式
            if self.config["validation"]["key_format_validation"]:
                if not self._validate_key_format(api_key):
                    self.logger.error(f"API密钥格式无效: {api_name}")
                    return False
            
            # 检查是否已存在
            existing_key = next((k for k in self.key_index["keys"] if k["api_name"] == api_name), None)
            if existing_key:
                self.logger.warning(f"API密钥已存在: {api_name}")
                return False
            
            # 创建密钥信息
            key_info = {
                "api_name": api_name,
                "encrypted_key": self._encrypt_data(api_key),
                "service_info": service_info or {},
                "created_at": datetime.now().isoformat(),
                "last_used": None,
                "usage_count": 0,
                "status": "active",
                "expires_at": self._calculate_expiry_date(),
                "metadata": {
                    "version": "1.0",
                    "hash": self._calculate_key_hash(api_key)
                }
            }
            
            # 保存密钥信息
            key_file = self.encrypted_storage / f"{api_name}.json"
            with open(key_file, 'w', encoding='utf-8') as f:
                json.dump(key_info, f, ensure_ascii=False, indent=2)
            
            # 添加到索引
            self.key_index["keys"].append(key_info)
            
            # 创建明文副本（如果不禁用）
            if not self.config["security"]["encryption_enabled"]:
                decrypted_file = self.decrypted_storage / f"{api_name}.json"
                with open(decrypted_file, 'w', encoding='utf-8') as f:
                    decrypted_info = key_info.copy()
                    decrypted_info["api_key"] = api_key  # 明文存储
                    json.dump(decrypted_info, f, ensure_ascii=False, indent=2)
            
            self._save_key_index()
            
            # 记录审计日志
            self._add_audit_log("register", api_name, "成功注册API密钥")
            
            self.logger.info(f"API密钥注册成功: {api_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"注册API密钥失败: {e}")
            self._add_audit_log("register", api_name, f"注册失败: {e}")
            return False
    
    def _validate_key_format(self, api_key: str) -> bool:
        """验证密钥格式"""
        # 基本的密钥格式验证
        if not api_key or len(api_key.strip()) < 8:
            return False
        
        # 检查是否包含敏感信息
        if "password" in api_key.lower() or "secret" in api_key.lower():
            return False
        
        # 这里可以添加更复杂的验证规则
        return True
    
    def _calculate_expiry_date(self) -> str:
        """计算过期日期"""
        expiry_days = self.config["security"]["key_rotation_days"]
        return (datetime.now() + timedelta(days=expiry_days)).isoformat()
    
    def _calculate_key_hash(self, api_key: str) -> str:
        """计算密钥哈希"""
        return hashlib.sha256(api_key.encode('utf-8')).hexdigest()
    
    def _add_audit_log(self, action: str, api_name: str, details: str):
        """添加审计日志"""
        if self.config["general"]["audit_log"]:
            audit_entry = {
                "timestamp": datetime.now().isoformat(),
                "action": action,
                "api_name": api_name,
                "details": details
            }
            self.key_index["audit"].append(audit_entry)
            
            # 限制审计日志大小
            if len(self.key_index["audit"]) > 1000:
                self.key_index["audit"] = self.key_index["audit"][-500:]
            
            self._save_key_index()
    
    def get_api_key(self, api_name: str) -> Optional[str]:
        """
        获取API密钥
        
        Args:
            api_name: API名称
            
        Returns:
            API密钥或None
        """
        try:
            # 查找密钥信息
            key_info = next((k for k in self.key_index["keys"] if k["api_name"] == api_name), None)
            if not key_info:
                self.logger.warning(f"未找到API密钥: {api_name}")
                self._add_audit_log("get", api_name, "密钥不存在")
                return None
            
            # 检查状态
            if key_info["status"] != "active":
                self.logger.warning(f"API密钥非活跃状态: {api_name}")
                self._add_audit_log("get", api_name, f"密钥状态: {key_info['status']}")
                return None
            
            # 检查过期
            if datetime.now() > datetime.fromisoformat(key_info["expires_at"]):
                self.logger.warning(f"API密钥已过期: {api_name}")
                self._add_audit_log("get", api_name, "密钥已过期")
                return None
            
            # 解密密钥
            api_key = self._decrypt_data(key_info["encrypted_key"])
            
            # 更新使用信息
            key_info["last_used"] = datetime.now().isoformat()
            key_info["usage_count"] += 1
            
            self._save_key_index()
            self._add_audit_log("get", api_name, "成功获取密钥")
            
            return api_key
            
        except Exception as e:
            self.logger.error(f"获取API密钥失败: {e}")
            self._add_audit_log("get", api_name, f"获取失败: {e}")
            return None
    
    def update_api_key(self, api_name: str, new_api_key: str) -> bool:
        """
        更新API密钥
        
        Args:
            api_name: API名称
            new_api_key: 新API密钥
            
        Returns:
            更新是否成功
        """
        try:
            # 查找密钥信息
            key_info = next((k for k in self.key_index["keys"] if k["api_name"] == api_name), None)
            if not key_info:
                self.logger.error(f"未找到API密钥: {api_name}")
                return False
            
            # 验证新密钥格式
            if self.config["validation"]["key_format_validation"]:
                if not self._validate_key_format(new_api_key):
                    self.logger.error(f"新API密钥格式无效: {api_name}")
                    return False
            
            # 更新密钥信息
            key_info["encrypted_key"] = self._encrypt_data(new_api_key)
            key_info["updated_at"] = datetime.now().isoformat()
            key_info["expires_at"] = self._calculate_expiry_date()
            key_info["metadata"]["hash"] = self._calculate_key_hash(new_api_key)
            key_info["metadata"]["version"] = str(int(key_info["metadata"]["version"]) + 1)
            
            # 保存更新
            key_file = self.encrypted_storage / f"{api_name}.json"
            with open(key_file, 'w', encoding='utf-8') as f:
                json.dump(key_info, f, ensure_ascii=False, indent=2)
            
            self._save_key_index()
            
            # 记录审计日志
            self._add_audit_log("update", api_name, "成功更新API密钥")
            
            self.logger.info(f"API密钥更新成功: {api_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"更新API密钥失败: {e}")
            self._add_audit_log("update", api_name, f"更新失败: {e}")
            return False
    
    def delete_api_key(self, api_name: str) -> bool:
        """
        删除API密钥
        
        Args:
            api_name: API名称
            
        Returns:
            删除是否成功
        """
        try:
            # 查找密钥索引
            key_index = next((i for i, k in enumerate(self.key_index["keys"]) if k["api_name"] == api_name), None)
            if key_index is None:
                self.logger.error(f"未找到API密钥: {api_name}")
                return False
            
            # 获取密钥信息
            key_info = self.key_index["keys"][key_index]
            
            # 删除文件
            key_file = self.encrypted_storage / f"{api_name}.json"
            if key_file.exists():
                key_file.unlink()
            
            # 删除明文文件
            decrypted_file = self.decrypted_storage / f"{api_name}.json"
            if decrypted_file.exists():
                decrypted_file.unlink()
            
            # 从索引中删除
            del self.key_index["keys"][key_index]
            
            self._save_key_index()
            
            # 记录审计日志
            self._add_audit_log("delete", api_name, "成功删除API密钥")
            
            self.logger.info(f"API密钥删除成功: {api_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"删除API密钥失败: {e}")
            self._add_audit_log("delete", api_name, f"删除失败: {e}")
            return False
    
    def backup_keys(self, backup_name: Optional[str] = None) -> bool:
        """
        备份API密钥
        
        Args:
            backup_name: 备份名称
            
        Returns:
            备份是否成功
        """
        try:
            if not backup_name:
                backup_name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            # 创建备份目录
            backup_dir = self.storage_dir / "backups" / backup_name
            backup_dir.mkdir(parents=True, exist_ok=True)
            
            # 复制所有密钥文件
            for key_file in self.encrypted_storage.glob("*.json"):
                shutil.copy2(key_file, backup_dir)
            
            # 复制索引和配置
            shutil.copy2(self.storage_dir / "key_index.json", backup_dir)
            shutil.copy2(self.config_path, backup_dir)
            
            # 复制备份密钥（如果存在）
            key_file = self.storage_dir / ".encryption_key"
            if key_file.exists():
                shutil.copy2(key_file, backup_dir)
            
            # 添加到备份索引
            backup_info = {
                "name": backup_name,
                "backup_time": datetime.now().isoformat(),
                "key_count": len(self.key_index["keys"]),
                "backup_path": str(backup_dir.absolute())
            }
            
            if "backups" not in self.key_index:
                self.key_index["backups"] = []
            
            self.key_index["backups"].append(backup_info)
            
            # 清理旧备份
            self._cleanup_old_backups()
            
            self._save_key_index()
            
            self.logger.info(f"API密钥备份成功: {backup_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"备份API密钥失败: {e}")
            return False
    
    def _cleanup_old_backups(self):
        """清理旧备份"""
        try:
            max_backups = self.config["storage"]["max_backups"]
            if max_backups <= 0:
                return
            
            backup_dir = self.storage_dir / "backups"
            if not backup_dir.exists():
                return
            
            # 获取所有备份目录
            backups = []
            for backup_subdir in backup_dir.iterdir():
                if backup_subdir.is_dir():
                    # 获取备份时间
                    backup_time_file = backup_subdir / ".backup_time"
                    if backup_time_file.exists():
                        with open(backup_time_file, 'r') as f:
                            backup_time = f.read().strip()
                        try:
                            backup_datetime = datetime.fromisoformat(backup_time)
                            backups.append((backup_datetime, backup_subdir))
                        except:
                            pass
            
            # 按时间排序并删除超出限制的备份
            backups.sort(reverse=True)
            for backup_datetime, backup_subdir in backups[max_backups:]:
                if backup_subdir.exists():
                    shutil.rmtree(backup_subdir)
                    self.logger.info(f"删除旧备份: {backup_subdir.name}")
                
                # 从索引中删除
                backup_name = backup_subdir.name
                self.key_index["backups"] = [b for b in self.key_index["backups"] if b["name"] != backup_name]
            
        except Exception as e:
            self.logger.error(f"清理旧备份失败: {e}")
    
    def restore_keys(self, backup_name: str) -> bool:
        """
        恢复API密钥
        
        Args:
            backup_name: 备份名称
            
        Returns:
            恢复是否成功
        """
        try:
            # 查找备份
            backup_info = next((b for b in self.key_index["backups"] if b["name"] == backup_name), None)
            if not backup_info:
                self.logger.error(f"未找到备份: {backup_name}")
                return False
            
            backup_path = Path(backup_info["backup_path"])
            if not backup_path.exists():
                self.logger.error(f"备份不存在: {backup_path}")
                return False
            
            # 创建临时备份
            self.backup_keys(f"restore_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
            
            # 清空当前密钥
            for key_file in self.encrypted_storage.glob("*.json"):
                key_file.unlink()
            
            # 复制备份文件
            for backup_file in backup_path.glob("*.json"):
                if backup_file.name != "key_index.json":
                    shutil.copy2(backup_file, self.encrypted_storage)
            
            # 复制备份密钥（如果存在）
            backup_key_file = backup_path / ".encryption_key"
            if backup_key_file.exists():
                shutil.copy2(backup_key_file, self.storage_dir / ".encryption_key")
                self.encryption_key = self._get_or_create_encryption_key()
            
            # 更新索引
            self.key_index = self._load_key_index()
            
            self._save_key_index()
            
            # 记录审计日志
            self._add_audit_log("restore", "all", f"从备份恢复: {backup_name}")
            
            self.logger.info(f"API密钥恢复成功: {backup_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"恢复API密钥失败: {e}")
            self._add_audit_log("restore", "all", f"恢复失败: {e}")
            return False
    
    def list_api_keys(self, include_inactive: bool = False) -> List[Dict[str, Any]]:
        """
        列出API密钥
        
        Args:
            include_inactive: 是否包含非活跃密钥
            
        Returns:
            API密钥列表
        """
        try:
            api_keys = []
            for key_info in self.key_index["keys"]:
                if include_inactive or key_info["status"] == "active":
                    # 创建副本，不包含加密数据
                    key_copy = key_info.copy()
                    key_copy["api_key"] = "***"  # 显示掩码
                    api_keys.append(key_copy)
            
            return api_keys
            
        except Exception as e:
            self.logger.error(f"列出API密钥失败: {e}")
            return []
    
    def rotate_keys(self) -> int:
        """
        轮换所有API密钥
        
        Returns:
            成功轮换的密钥数量
        """
        try:
            rotated_count = 0
            
            for key_info in self.key_index["keys"]:
                if key_info["status"] == "active":
                    api_name = key_info["api_name"]
                    
                    # 生成新密钥
                    new_key = secrets.token_urlsafe(32)
                    
                    # 更新密钥
                    if self.update_api_key(api_name, new_key):
                        rotated_count += 1
            
            self.logger.info(f"API密钥轮换完成: {rotated_count} 个密钥")
            return rotated_count
            
        except Exception as e:
            self.logger.error(f"轮换API密钥失败: {e}")
            return 0
    
    def get_key_status(self, api_name: str) -> Dict[str, Any]:
        """
        获取密钥状态
        
        Args:
            api_name: API名称
            
        Returns:
            密钥状态信息
        """
        try:
            key_info = next((k for k in self.key_index["keys"] if k["api_name"] == api_name), None)
            if not key_info:
                return {"error": f"未找到API密钥: {api_name}"}
            
            # 计算剩余天数
            expiry_date = datetime.fromisoformat(key_info["expires_at"])
            remaining_days = (expiry_date - datetime.now()).days
            
            status = {
                "api_name": api_name,
                "status": key_info["status"],
                "created_at": key_info["created_at"],
                "last_used": key_info["last_used"],
                "usage_count": key_info["usage_count"],
                "expires_at": key_info["expires_at"],
                "remaining_days": remaining_days,
                "service_info": key_info.get("service_info", {}),
                "metadata": key_info.get("metadata", {})
            }
            
            return status
            
        except Exception as e:
            self.logger.error(f"获取密钥状态失败: {e}")
            return {"error": str(e)}
    
    def get_manager_status(self) -> Dict[str, Any]:
        """
        获取管理器状态
        
        Returns:
            管理器状态信息
        """
        try:
            return {
                "skill_version": "1.0.0",
                "encryption_enabled": self.config["security"]["encryption_enabled"],
                "total_keys": len(self.key_index["keys"]),
                "active_keys": len([k for k in self.key_index["keys"] if k["status"] == "active"]),
                "inactive_keys": len([k for k in self.key_index["keys"] if k["status"] != "active"]),
                "total_backups": len(self.key_index.get("backups", [])),
                "total_audit_logs": len(self.key_index.get("audit", [])),
                "storage_dir": str(self.storage_dir),
                "key_rotation_days": self.config["security"]["key_rotation_days"],
                "auto_rotation": self.config["security"]["auto_rotation"],
                "last_key_index_update": datetime.fromtimestamp(
                    (self.storage_dir / "key_index.json").stat().st_mtime
                ).isoformat() if (self.storage_dir / "key_index.json").exists() else "从未更新"
            }
            
        except Exception as e:
            self.logger.error(f"获取管理器状态失败: {e}")
            return {"error": str(e)}
    
    def security_check(self) -> Dict[str, Any]:
        """执行安全检查"""
        try:
            security_status = {
                "status": "healthy",
                "timestamp": datetime.now().isoformat(),
                "checks": {}
            }
            
            # 检查加密密钥
            key_file = self.storage_dir / ".encryption_key"
            if key_file.exists():
                security_status["checks"]["encryption_key"] = {
                    "status": "ok",
                    "exists": True,
                    "permissions": oct(os.stat(key_file).st_mode)[-3:]
                }
            else:
                security_status["checks"]["encryption_key"] = {
                    "status": "warning",
                    "exists": False,
                    "message": "加密密钥不存在"
                }
            
            # 检查文件权限
            for key_file in self.encrypted_storage.glob("*.json"):
                current_perms = oct(os.stat(key_file).st_mode)[-3:]
                if current_perms != "600":
                    security_status["checks"]["file_permissions"] = {
                        "status": "warning",
                        "file": str(key_file),
                        "current_permissions": current_perms,
                        "expected_permissions": "600"
                    }
                    break
            else:
                security_status["checks"]["file_permissions"] = {
                    "status": "ok",
                    "message": "所有文件权限正确"
                }
            
            # 检查过期密钥
            expired_keys = []
            for key_info in self.key_index["keys"]:
                expiry_date = datetime.fromisoformat(key_info["expires_at"])
                if datetime.now() > expiry_date:
                    expired_keys.append(key_info["api_name"])
            
            security_status["checks"]["expired_keys"] = {
                "status": "warning" if expired_keys else "ok",
                "expired_count": len(expired_keys),
                "expired_keys": expired_keys
            }
            
            # 检查未使用密钥
            unused_keys = []
            for key_info in self.key_index["keys"]:
                if (key_info["status"] == "active" and 
                    key_info["last_used"] is None and 
                    datetime.now() - datetime.fromisoformat(key_info["created_at"]) > timedelta(days=30)):
                    unused_keys.append(key_info["api_name"])
            
            security_status["checks"]["unused_keys"] = {
                "status": "info" if unused_keys else "ok",
                "unused_count": len(unused_keys),
                "unused_keys": unused_keys
            }
            
            return security_status
            
        except Exception as e:
            self.logger.error(f"安全检查失败: {e}")
            return {"status": "error", "error": str(e)}

# 使用示例
if __name__ == "__main__":
    # 创建技能实例
    skill = APIKeyManagerSkill()
    
    # 显示技能状态
    print("=== API密钥管理技能状态 ===")
    status = skill.get_manager_status()
    print(json.dumps(status, indent=2, ensure_ascii=False))
    
    # 注册API密钥
    print("\n=== 注册API密钥 ===")
    success = skill.register_api_key("tavily", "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", {
        "service": "Tavily Search",
        "description": "Tavily搜索引擎API",
        "base_url": "https://api.tavily.ai/v1"
    })
    print(f"注册结果: {success}")
    
    # 获取API密钥
    if success:
        print("\n=== 获取API密钥 ===")
        api_key = skill.get_api_key("tavily")
        print(f"获取结果: {api_key[:20] + '...' if api_key else None}")
        
        # 更新API密钥
        print("\n=== 更新API密钥 ===")
        update_success = skill.update_api_key("tavily", "new-tavily-key-here")
        print(f"更新结果: {update_success}")
        
        # 获取密钥状态
        print("\n=== 获取密钥状态 ===")
        key_status = skill.get_key_status("tavily")
        print(json.dumps(key_status, indent=2, ensure_ascii=False))
    
    # 安全检查
    print("\n=== 安全检查 ===")
    security = skill.security_check()
    print(f"安全状态: {security['status']}")