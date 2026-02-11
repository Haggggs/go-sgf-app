"""
system-launcher-skill - 系统启动器技能
提供统一的系统服务启动、监控和管理功能

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import os
import time
import subprocess
import signal
import psutil
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, List, Optional, Union
import threading
import logging

class SystemLauncherSkill:
    """系统启动器技能"""
    
    def __init__(self, config_path: Optional[str] = None, services_dir: Optional[str] = None):
        """
        初始化系统启动器技能
        
        Args:
            config_path: 配置文件路径
            services_dir: 服务目录路径
        """
        self.skill_dir = Path(__file__).parent
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        
        # 设置路径
        self.config_path = Path(config_path) if config_path else (self.skill_dir / "system_launcher.json")
        self.services_dir = Path(services_dir) if services_dir else (self.skill_dir / "services")
        self.logs_dir = self.services_dir / "logs"
        self.pid_dir = self.services_dir / "pids"
        
        # 确保目录存在
        self.services_dir.mkdir(exist_ok=True)
        self.logs_dir.mkdir(exist_ok=True)
        self.pid_dir.mkdir(exist_ok=True)
        
        # 加载配置
        self.config = self._load_config()
        self.logger = self._setup_logger()
        
        # 初始化服务状态
        self.services_index = self._load_services_index()
        self.service_processes = {}
        self.monitor_thread = None
        self.monitoring = False
        
        # 启动监控线程
        self._start_monitoring()
        
    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger('system_launcher')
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
                "auto_start_enabled": True,
                "auto_restart_enabled": True,
                "restart_delay_seconds": 5,
                "max_restart_attempts": 3,
                "log_level": "INFO",
                "service_timeout_seconds": 30
            },
            "monitoring": {
                "monitor_interval_seconds": 10,
                "memory_limit_mb": 500,
                "cpu_limit_percent": 80,
                "disk_limit_percent": 90,
                "check_interval_seconds": 5
            },
            "logging": {
                "enable_service_logging": True,
                "log_rotation_size_mb": 10,
                "max_log_files": 5,
                "log_level": "INFO"
            },
            "services": {
                "default_working_dir": "/Users/galthran2027/.openclaw/workspace",
                "default_environment": {},
                "default_restart_policy": "always"
            },
            "security": {
                "allowed_commands": ["python3", "node", "npm", "java", "go"],
                "command_timeout_seconds": 300,
                "validate_command": True,
                "sandbox_mode": False
            }
        }
    
    def _load_services_index(self) -> Dict[str, Any]:
        """加载服务索引"""
        index_file = self.services_dir / "services_index.json"
        try:
            if index_file.exists():
                with open(index_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception:
            pass
        
        # 返回空索引
        return {"services": [], "logs": [], "pids": []}
    
    def _save_services_index(self):
        """保存服务索引"""
        index_file = self.services_dir / "services_index.json"
        try:
            with open(index_file, 'w', encoding='utf-8') as f:
                json.dump(self.services_index, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"保存服务索引失败: {e}")
    
    def _start_monitoring(self):
        """启动监控线程"""
        if self.monitoring:
            return
        
        self.monitoring = True
        self.monitor_thread = threading.Thread(target=self._monitor_services, daemon=True)
        self.monitor_thread.start()
        self.logger.info("启动服务监控线程")
    
    def _monitor_services(self):
        """监控服务运行状态"""
        while self.monitoring:
            try:
                # 检查所有运行中的服务
                service_names = list(self.service_processes.keys())
                for service_name in service_names:
                    if service_name in self.service_processes:
                        process = self.service_processes[service_name]
                        
                        # 检查进程是否还在运行
                        if process.poll() is not None:
                            # 进程已结束
                            self._handle_service_crash(service_name, process.returncode)
                
                # 资源监控
                self._monitor_system_resources()
                
                # 等待下次检查
                time.sleep(self.config["monitoring"]["monitor_interval_seconds"])
                
            except Exception as e:
                self.logger.error(f"服务监控失败: {e}")
                time.sleep(5)
    
    def _handle_service_crash(self, service_name: str, returncode: int):
        """处理服务崩溃"""
        self.logger.warning(f"服务崩溃: {service_name}, 返回码: {returncode}")
        
        # 从运行进程中移除
        if service_name in self.service_processes:
            del self.service_processes[service_name]
        
        # 记录到服务索引
        service_info = next((s for s in self.services_index["services"] if s["name"] == service_name), None)
        if service_info:
            service_info["last_crash"] = datetime.now().isoformat()
            service_info["crash_count"] = service_info.get("crash_count", 0) + 1
            service_info["status"] = "crashed"
            self._save_services_index()
        
        # 自动重启检查
        if self.config["general"]["auto_restart_enabled"]:
            self._auto_restart_service(service_name)
    
    def _auto_restart_service(self, service_name: str):
        """自动重启服务"""
        service_info = next((s for s in self.services_index["services"] if s["name"] == service_name), None)
        if not service_info:
            return
        
        # 检查重启尝试次数
        restart_attempts = service_info.get("restart_attempts", 0)
        max_attempts = self.config["general"]["max_restart_attempts"]
        
        if restart_attempts >= max_attempts:
            self.logger.error(f"服务 {service_name} 已达到最大重启次数 {max_attempts}")
            service_info["status"] = "stopped"
            service_info["restart_attempts"] = restart_attempts
            self._save_services_index()
            return
        
        # 延迟重启
        delay = self.config["general"]["restart_delay_seconds"]
        self.logger.info(f"将在 {delay} 秒后重启服务 {service_name}")
        
        def restart_service():
            time.sleep(delay)
            self.start_service(service_name)
        
        # 启动重启线程
        restart_thread = threading.Thread(target=restart_service, daemon=True)
        restart_thread.start()
    
    def _monitor_system_resources(self):
        """监控系统资源"""
        try:
            # 检查内存使用
            memory = psutil.virtual_memory()
            if memory.percent > self.config["monitoring"]["disk_limit_percent"]:
                self.logger.warning(f"内存使用过高: {memory.percent}%")
            
            # 检查CPU使用
            cpu_percent = psutil.cpu_percent(interval=1)
            if cpu_percent > self.config["monitoring"]["cpu_limit_percent"]:
                self.logger.warning(f"CPU使用过高: {cpu_percent}%")
            
            # 检查磁盘使用
            disk = psutil.disk_usage('/')
            if disk.percent > self.config["monitoring"]["disk_limit_percent"]:
                self.logger.warning(f"磁盘使用过高: {disk.percent}%")
                
        except Exception as e:
            self.logger.error(f"资源监控失败: {e}")
    
    def register_service(self, service_name: str, command: str, working_dir: Optional[str] = None,
                        environment: Optional[Dict[str, str]] = None, auto_start: bool = True,
                        restart_policy: str = "always") -> bool:
        """
        注册系统服务
        
        Args:
            service_name: 服务名称
            command: 启动命令
            working_dir: 工作目录
            environment: 环境变量
            auto_start: 是否自动启动
            restart_policy: 重启策略
            
        Returns:
            注册是否成功
        """
        try:
            # 验证命令
            if self.config["security"]["validate_command"]:
                if not self._validate_command(command):
                    self.logger.error(f"无效的服务命令: {command}")
                    return False
            
            # 创建服务信息
            service_info = {
                "name": service_name,
                "command": command,
                "working_dir": working_dir or self.config["services"]["default_working_dir"],
                "environment": environment or self.config["services"]["default_environment"],
                "auto_start": auto_start,
                "restart_policy": restart_policy,
                "status": "registered",
                "created_at": datetime.now().isoformat(),
                "last_started": None,
                "last_stopped": None,
                "restart_attempts": 0,
                "crash_count": 0,
                "pid_file": str(self.pid_dir / f"{service_name}.pid"),
                "log_file": str(self.logs_dir / f"{service_name}.log")
            }
            
            # 创建服务配置文件
            service_config_file = self.services_dir / f"{service_name}.json"
            with open(service_config_file, 'w', encoding='utf-8') as f:
                json.dump(service_info, f, ensure_ascii=False, indent=2)
            
            # 添加到索引
            self.services_index["services"].append(service_info)
            self._save_services_index()
            
            # 创建日志文件
            if self.config["logging"]["enable_service_logging"]:
                open(service_info["log_file"], 'a').close()
            
            # 自动启动
            if auto_start and self.config["general"]["auto_start_enabled"]:
                self.start_service(service_name)
            
            self.logger.info(f"服务注册成功: {service_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"注册服务失败: {e}")
            return False
    
    def _validate_command(self, command: str) -> bool:
        """验证命令安全性"""
        try:
            # 分割命令
            parts = command.split()
            if not parts:
                return False
            
            # 检查允许的命令
            allowed_commands = self.config["security"]["allowed_commands"]
            command_name = parts[0]
            
            # 检查是否在允许列表中
            if command_name not in allowed_commands:
                self.logger.warning(f"命令不在允许列表中: {command_name}")
                return False
            
            # 检查是否包含危险字符
            dangerous_chars = [';', '&', '|', '`', '$(', '${']
            if any(char in command for char in dangerous_chars):
                self.logger.warning(f"命令包含危险字符: {command}")
                return False
            
            return True
            
        except Exception as e:
            self.logger.error(f"命令验证失败: {e}")
            return False
    
    def start_service(self, service_name: str) -> bool:
        """
        启动服务
        
        Args:
            service_name: 服务名称
            
        Returns:
            启动是否成功
        """
        try:
            # 查找服务信息
            service_info = next((s for s in self.services_index["services"] if s["name"] == service_name), None)
            if not service_info:
                self.logger.error(f"未找到服务: {service_name}")
                return False
            
            # 检查是否已在运行
            if service_name in self.service_processes:
                process = self.service_processes[service_name]
                if process.poll() is None:
                    self.logger.warning(f"服务已在运行: {service_name}")
                    return True
            
            # 更新服务状态
            service_info["status"] = "starting"
            self._save_services_index()
            
            # 准备环境变量
            env = os.environ.copy()
            env.update(service_info["environment"])
            
            # 启动进程
            process = subprocess.Popen(
                service_info["command"],
                shell=True,
                cwd=service_info["working_dir"],
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True
            )
            
            # 记录进程
            self.service_processes[service_name] = process
            
            # 更新服务信息
            service_info["status"] = "running"
            service_info["last_started"] = datetime.now().isoformat()
            service_info["restart_attempts"] = 0
            self._save_services_index()
            
            # 保存PID
            with open(service_info["pid_file"], 'w') as f:
                f.write(str(process.pid))
            
            self.logger.info(f"服务启动成功: {service_name} (PID: {process.pid})")
            return True
            
        except Exception as e:
            self.logger.error(f"启动服务失败: {e}")
            service_info = next((s for s in self.services_index["services"] if s["name"] == service_name), None)
            if service_info:
                service_info["status"] = "failed"
                self._save_services_index()
            return False
    
    def stop_service(self, service_name: str, force: bool = False) -> bool:
        """
        停止服务
        
        Args:
            service_name: 服务名称
            force: 是否强制停止
            
        Returns:
            停止是否成功
        """
        try:
            # 查找服务信息
            service_info = next((s for s in self.services_index["services"] if s["name"] == service_name), None)
            if not service_info:
                self.logger.error(f"未找到服务: {service_name}")
                return False
            
            # 检查进程是否存在
            if service_name not in self.service_processes:
                # 尝试从PID文件读取
                if os.path.exists(service_info["pid_file"]):
                    with open(service_info["pid_file"], 'r') as f:
                        pid = int(f.read().strip())
                    
                    # 尝试终止进程
                    try:
                        os.kill(pid, signal.SIGTERM)
                        self.logger.info(f"通过PID文件终止服务: {service_name} (PID: {pid})")
                    except ProcessLookupError:
                        pass  # 进程已不存在
                
                # 清理PID文件
                if os.path.exists(service_info["pid_file"]):
                    os.unlink(service_info["pid_file"])
                
                self.logger.info(f"服务已停止: {service_name}")
                return True
            
            # 获取进程
            process = self.service_processes[service_name]
            
            # 发送停止信号
            if force:
                process.terminate()
                self.logger.info(f"强制终止服务: {service_name}")
            else:
                process.send_signal(signal.SIGTERM)
                self.logger.info(f"发送停止信号给服务: {service_name}")
            
            # 等待进程结束
            try:
                process.wait(timeout=self.config["general"]["service_timeout_seconds"])
            except subprocess.TimeoutExpired:
                if force:
                    process.kill()
                    self.logger.info(f"强制杀死服务: {service_name}")
                else:
                    self.logger.warning(f"服务停止超时: {service_name}")
            
            # 清理
            if service_name in self.service_processes:
                del self.service_processes[service_name]
            
            # 更新服务信息
            service_info["status"] = "stopped"
            service_info["last_stopped"] = datetime.now().isoformat()
            self._save_services_index()
            
            # 清理PID文件
            if os.path.exists(service_info["pid_file"]):
                os.unlink(service_info["pid_file"])
            
            self.logger.info(f"服务停止成功: {service_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"停止服务失败: {e}")
            return False
    
    def restart_service(self, service_name: str) -> bool:
        """
        重启服务
        
        Args:
            service_name: 服务名称
            
        Returns:
            重启是否成功
        """
        try:
            # 先停止服务
            if not self.stop_service(service_name):
                self.logger.error(f"停止服务失败，无法重启: {service_name}")
                return False
            
            # 等待一下
            time.sleep(1)
            
            # 启动服务
            return self.start_service(service_name)
            
        except Exception as e:
            self.logger.error(f"重启服务失败: {e}")
            return False
    
    def get_service_status(self, service_name: str) -> Dict[str, Any]:
        """
        获取服务状态
        
        Args:
            service_name: 服务名称
            
        Returns:
            服务状态信息
        """
        try:
            # 查找服务信息
            service_info = next((s for s in self.services_index["services"] if s["name"] == service_name), None)
            if not service_info:
                return {"error": f"未找到服务: {service_name}"}
            
            # 检查进程状态
            is_running = False
            pid = None
            
            if service_name in self.service_processes:
                process = self.service_processes[service_name]
                if process.poll() is None:
                    is_running = True
                    pid = process.pid
            
            # 检查PID文件
            if not pid and os.path.exists(service_info["pid_file"]):
                try:
                    with open(service_info["pid_file"], 'r') as f:
                        pid = int(f.read().strip())
                    
                    # 检查进程是否真的在运行
                    try:
                        os.kill(pid, 0)  # 只检查进程是否存在，不发送信号
                        is_running = True
                    except ProcessLookupError:
                        # 进程不存在，清理PID文件
                        os.unlink(service_info["pid_file"])
                except (ValueError, FileNotFoundError):
                    pass
            
            status = {
                "name": service_name,
                "status": service_info["status"],
                "is_running": is_running,
                "pid": pid,
                "command": service_info["command"],
                "working_dir": service_info["working_dir"],
                "auto_start": service_info["auto_start"],
                "restart_policy": service_info["restart_policy"],
                "created_at": service_info["created_at"],
                "last_started": service_info["last_started"],
                "last_stopped": service_info["last_stopped"],
                "crash_count": service_info.get("crash_count", 0),
                "restart_attempts": service_info.get("restart_attempts", 0)
            }
            
            # 获取进程信息
            if is_running and pid:
                try:
                    process = psutil.Process(pid)
                    status.update({
                        "cpu_percent": process.cpu_percent(),
                        "memory_percent": process.memory_percent(),
                        "memory_mb": process.memory_info().rss / 1024 / 1024
                    })
                except psutil.NoSuchProcess:
                    pass
            
            return status
            
        except Exception as e:
            self.logger.error(f"获取服务状态失败: {e}")
            return {"error": str(e)}
    
    def list_services(self, include_stopped: bool = False) -> List[Dict[str, Any]]:
        """
        列出所有服务
        
        Args:
            include_stopped: 是否包含已停止的服务
            
        Returns:
            服务列表
        """
        try:
            services = []
            
            for service_info in self.services_index["services"]:
                if include_stopped or service_info["status"] not in ["stopped", "crashed", "failed"]:
                    status = self.get_service_status(service_info["name"])
                    services.append(status)
            
            return services
            
        except Exception as e:
            self.logger.error(f"列出服务失败: {e}")
            return []
    
    def get_service_logs(self, service_name: str, lines: int = 100) -> List[str]:
        """
        获取服务日志
        
        Args:
            service_name: 服务名称
            lines: 获取行数
            
        Returns:
            日志行列表
        """
        try:
            service_info = next((s for s in self.services_index["services"] if s["name"] == service_name), None)
            if not service_info:
                return [f"未找到服务: {service_name}"]
            
            log_file = Path(service_info["log_file"])
            if not log_file.exists():
                return [f"日志文件不存在: {log_file}"]
            
            # 读取日志文件最后N行
            with open(log_file, 'r', encoding='utf-8') as f:
                all_lines = f.readlines()
            
            # 返回最后N行
            return [line.strip() for line in all_lines[-lines:]]
            
        except Exception as e:
            self.logger.error(f"获取服务日志失败: {e}")
            return [f"获取日志失败: {e}"]
    
    def get_launcher_status(self) -> Dict[str, Any]:
        """
        获取启动器状态
        
        Returns:
            启动器状态信息
        """
        try:
            return {
                "skill_version": "1.0.0",
                "monitoring_enabled": self.monitoring,
                "total_services": len(self.services_index["services"]),
                "running_services": len(self.service_processes),
                "registered_services": len(self.services_index["services"]),
                "monitoring_interval": self.config["monitoring"]["monitor_interval_seconds"],
                "auto_restart_enabled": self.config["general"]["auto_restart_enabled"],
                "auto_start_enabled": self.config["general"]["auto_start_enabled"],
                "last_index_update": datetime.fromtimestamp(
                    (self.services_dir / "services_index.json").stat().st_mtime
                ).isoformat() if (self.services_dir / "services_index.json").exists() else "从未更新",
                "services_running": list(self.service_processes.keys()),
                "system_status": "healthy"
            }
            
        except Exception as e:
            self.logger.error(f"获取启动器状态失败: {e}")
            return {"error": str(e)}
    
    def shutdown(self):
        """关闭启动器"""
        try:
            self.logger.info("正在关闭系统启动器...")
            
            # 停止监控
            self.monitoring = False
            if self.monitor_thread:
                self.monitor_thread.join(timeout=5)
            
            # 停止所有服务
            running_services = list(self.service_processes.keys())
            for service_name in running_services:
                self.stop_service(service_name, force=True)
            
            self.logger.info("系统启动器已关闭")
            
        except Exception as e:
            self.logger.error(f"关闭启动器失败: {e}")

# 使用示例
if __name__ == "__main__":
    # 创建技能实例
    skill = SystemLauncherSkill()
    
    # 显示启动器状态
    print("=== 系统启动器状态 ===")
    status = skill.get_launcher_status()
    print(json.dumps(status, indent=2, ensure_ascii=False))
    
    # 注册服务
    print("\n=== 注册服务 ===")
    success = skill.register_service("test_server", "python3 -m http.server 8000", 
                                   working_dir="/Users/galthran2027/.openclaw/workspace",
                                   auto_start=True, restart_policy="always")
    print(f"注册结果: {success}")
    
    # 启动服务
    if success:
        print("\n=== 启动服务 ===")
        start_success = skill.start_service("test_server")
        print(f"启动结果: {start_success}")
        
        # 获取服务状态
        print("\n=== 获取服务状态 ===")
        service_status = skill.get_service_status("test_server")
        print(json.dumps(service_status, indent=2, ensure_ascii=False))
        
        # 获取服务日志
        print("\n=== 获取服务日志 ===")
        logs = skill.get_service_logs("test_server", 10)
        for log in logs:
            print(f"   {log}")
        
        # 停止服务
        print("\n=== 停止服务 ===")
        stop_success = skill.stop_service("test_server")
        print(f"停止结果: {stop_success}")
    
    # 列出所有服务
    print("\n=== 列出所有服务 ===")
    services = skill.list_services()
    for service in services:
        print(f"   {service['name']}: {service['status']}")
    
    # 关闭启动器
    print("\n=== 关闭启动器 ===")
    skill.shutdown()