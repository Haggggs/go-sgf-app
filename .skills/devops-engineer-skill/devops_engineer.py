#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DevOps工程师技能核心管理器
提供全面的DevOps工具集，包括容器管理、部署自动化、监控告警等功能
"""

import asyncio
import json
import logging
import os
import subprocess
import time
from datetime import datetime
from typing import Dict, List, Optional, Any, Union
import uuid
from pathlib import Path

try:
    import docker
    DOCKER_AVAILABLE = True
except ImportError:
    DOCKER_AVAILABLE = False

try:
    import yaml
    YAML_AVAILABLE = True
except ImportError:
    YAML_AVAILABLE = False

class DevOpsEngineer:
    """DevOps工程师管理器"""
    
    def __init__(self, config_dir: str = None):
        """
        初始化DevOps工程师管理器
        
        Args:
            config_dir: 配置文件目录
        """
        self.config_dir = config_dir or os.path.join(os.path.dirname(__file__), 'config')
        self.docker_client = None
        self.logger = self._setup_logger()
        
        # 创建目录
        os.makedirs(self.config_dir, exist_ok=True)
        
        # 检查依赖
        self._check_dependencies()
        
        # 初始化Docker客户端
        if DOCKER_AVAILABLE:
            self._init_docker()
        
    def _setup_logger(self):
        """设置日志记录"""
        logger = logging.getLogger('DevOpsEngineer')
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
    
    def _check_dependencies(self):
        """检查依赖项"""
        self.logger.info("检查依赖项...")
        
        dependencies = {
            "docker": DOCKER_AVAILABLE,
            "yaml": YAML_AVAILABLE
        }
        
        for dep, available in dependencies.items():
            if available:
                self.logger.info(f"✅ {dep} 可用")
            else:
                self.logger.warning(f"⚠️ {dep} 不可用，某些功能可能受限")
        
        return all(dependencies.values())
    
    def _init_docker(self):
        """初始化Docker客户端"""
        try:
            self.docker_client = docker.from_env()
            self.logger.info("Docker客户端初始化成功")
        except Exception as e:
            self.logger.error(f"Docker客户端初始化失败: {str(e)}")
            self.docker_client = None
    
    async def check_docker_available(self) -> bool:
        """检查Docker是否可用"""
        if not DOCKER_AVAILABLE:
            self.logger.error("Docker不可用")
            return False
        
        if not self.docker_client:
            self.logger.error("Docker客户端未初始化")
            return False
        
        try:
            self.docker_client.ping()
            self.logger.info("Docker服务可用")
            return True
        except Exception as e:
            self.logger.error(f"Docker服务检查失败: {str(e)}")
            return False
    
    async def list_containers(self, all_containers: bool = False) -> List[Dict]:
        """
        列出容器
        
        Args:
            all_containers: 是否包含所有容器（包括停止的）
            
        Returns:
            List[Dict]: 容器列表
        """
        try:
            if not await self.check_docker_available():
                return []
            
            containers = self.docker_client.containers.list(all=all_containers)
            container_list = []
            
            for container in containers:
                container_info = {
                    "id": container.id[:12],
                    "name": container.name,
                    "image": container.image.tags[0] if container.image.tags else container.image.id[:12],
                    "status": container.status,
                    "ports": container.ports,
                    "created": container.attrs["Created"]
                }
                container_list.append(container_info)
            
            self.logger.info(f"找到 {len(container_list)} 个容器")
            return container_list
            
        except Exception as e:
            self.logger.error(f"列出容器失败: {str(e)}")
            return []
    
    async def create_container(self, image: str, name: str, **kwargs) -> Optional[Dict]:
        """
        创建容器
        
        Args:
            image: 镜像名称
            name: 容器名称
            kwargs: 其他参数
            
        Returns:
            Dict: 容器信息，创建失败返回None
        """
        try:
            if not await self.check_docker_available():
                return None
            
            self.logger.info(f"创建容器: {name} (镜像: {image})")
            
            # 构建容器参数
            container_kwargs = {
                "image": image,
                "name": name
            }
            
            # 添加可选参数
            for key, value in kwargs.items():
                if key in ["ports", "environment", "volumes", "command", "detach"]:
                    container_kwargs[key] = value
            
            # 创建容器
            container = self.docker_client.containers.create(**container_kwargs)
            
            container_info = {
                "id": container.id[:12],
                "name": container.name,
                "image": container.image.tags[0] if container.image.tags else container.image.id[:12],
                "status": container.status,
                "created": container.attrs["Created"]
            }
            
            self.logger.info(f"容器创建成功: {name}")
            return container_info
            
        except Exception as e:
            self.logger.error(f"创建容器失败: {str(e)}")
            return None
    
    async def start_container(self, container_id: str) -> bool:
        """
        启动容器
        
        Args:
            container_id: 容器ID
            
        Returns:
            bool: 启动成功返回True，否则返回False
        """
        try:
            if not await self.check_docker_available():
                return False
            
            container = self.docker_client.containers.get(container_id)
            container.start()
            
            self.logger.info(f"容器启动成功: {container_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"启动容器失败: {str(e)}")
            return False
    
    async def stop_container(self, container_id: str, timeout: int = 10) -> bool:
        """
        停止容器
        
        Args:
            container_id: 容器ID
            timeout: 超时时间（秒）
            
        Returns:
            bool: 停止成功返回True，否则返回False
        """
        try:
            if not await self.check_docker_available():
                return False
            
            container = self.docker_client.containers.get(container_id)
            container.stop(timeout=timeout)
            
            self.logger.info(f"容器停止成功: {container_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"停止容器失败: {str(e)}")
            return False
    
    async def remove_container(self, container_id: str, force: bool = False) -> bool:
        """
        删除容器
        
        Args:
            container_id: 容器ID
            force: 是否强制删除
            
        Returns:
            bool: 删除成功返回True，否则返回False
        """
        try:
            if not await self.check_docker_available():
                return False
            
            container = self.docker_client.containers.get(container_id)
            container.remove(force=force)
            
            self.logger.info(f"容器删除成功: {container_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"删除容器失败: {str(e)}")
            return False
    
    async def get_container_logs(self, container_id: str, tail: int = 100) -> List[str]:
        """
        获取容器日志
        
        Args:
            container_id: 容器ID
            tail: 日志行数
            
        Returns:
            List[str]: 日志行列表
        """
        try:
            if not await self.check_docker_available():
                return []
            
            container = self.docker_client.containers.get(container_id)
            logs = container.logs(tail=tail).decode('utf-8')
            
            log_lines = logs.strip().split('\n') if logs else []
            self.logger.info(f"获取容器日志: {container_id} ({len(log_lines)} 行)")
            return log_lines
            
        except Exception as e:
            self.logger.error(f"获取容器日志失败: {str(e)}")
            return []
    
    async def get_container_stats(self, container_id: str) -> Dict:
        """
        获取容器统计信息
        
        Args:
            container_id: 容器ID
            
        Returns:
            Dict: 统计信息
        """
        try:
            if not await self.check_docker_available():
                return {}
            
            container = self.docker_client.containers.get(container_id)
            stats = container.stats(stream=False)
            
            # 处理统计数据
            processed_stats = {
                "cpu_percent": stats['cpu_stats']['cpu_usage']['total_usage'] / stats['cpu_stats']['system_cpu_usage'] * 100,
                "memory_usage": stats['memory_stats']['usage'],
                "memory_limit": stats['memory_stats']['limit'],
                "network_rx": stats['networks']['eth0']['rx_bytes'],
                "network_tx": stats['networks']['eth0']['tx_bytes'],
                "block_read": stats['blkio_stats']['io_service_bytes_recursive'][0]['value'],
                "block_write": stats['blkio_stats']['io_service_bytes_recursive'][2]['value']
            }
            
            self.logger.info(f"获取容器统计信息: {container_id}")
            return processed_stats
            
        except Exception as e:
            self.logger.error(f"获取容器统计信息失败: {str(e)}")
            return {}
    
    async def deploy_application(self, deployment_config: Dict) -> Dict:
        """
        部署应用
        
        Args:
            deployment_config: 部署配置
            
        Returns:
            Dict: 部署结果
        """
        try:
            app_name = deployment_config.get("name", "unknown")
            self.logger.info(f"开始部署应用: {app_name}")
            
            deployment_result = {
                "app_name": app_name,
                "status": "success",
                "containers": [],
                "message": "部署成功"
            }
            
            # 创建容器
            container_config = {
                "image": deployment_config.get("image", "nginx:latest"),
                "name": f"{app_name}-container",
                "ports": deployment_config.get("ports", {}),
                "environment": deployment_config.get("env", {})
            }
            
            container = await self.create_container(**container_config)
            
            if container:
                # 启动容器
                await self.start_container(container["id"])
                deployment_result["containers"].append(container)
                
                self.logger.info(f"应用部署成功: {app_name}")
            else:
                deployment_result["status"] = "failed"
                deployment_result["message"] = "容器创建失败"
            
            return deployment_result
            
        except Exception as e:
            self.logger.error(f"部署应用失败: {str(e)}")
            return {
                "app_name": deployment_config.get("name", "unknown"),
                "status": "failed",
                "message": f"部署失败: {str(e)}"
            }
    
    async def check_system_health(self) -> List[Dict]:
        """
        检查系统健康状态
        
        Returns:
            List[Dict]: 健康检查结果
        """
        try:
            health_checks = []
            
            # 检查Docker
            docker_available = await self.check_docker_available()
            health_checks.append({
                "component": "Docker",
                "status": "healthy" if docker_available else "unhealthy",
                "message": "Docker服务可用" if docker_available else "Docker服务不可用"
            })
            
            # 检查容器数量
            if docker_available:
                containers = await self.list_containers()
                running_containers = len([c for c in containers if "running" in c["status"].lower()])
                health_checks.append({
                    "component": "Containers",
                    "status": "healthy" if running_containers >= 1 else "warning",
                    "message": f"运行中容器数量: {running_containers}/{len(containers)}"
                })
            
            # 检查系统资源
            cpu_usage, memory_usage = await self.get_system_resources()
            if cpu_usage > 80:
                health_checks.append({
                    "component": "CPU",
                    "status": "warning",
                    "message": f"CPU使用率过高: {cpu_usage}%"
                })
            
            if memory_usage > 80:
                health_checks.append({
                    "component": "Memory",
                    "status": "warning",
                    "message": f"内存使用率过高: {memory_usage}%"
                })
            
            self.logger.info(f"完成系统健康检查，发现 {len(health_checks)} 个检查项")
            return health_checks
            
        except Exception as e:
            self.logger.error(f"系统健康检查失败: {str(e)}")
            return []
    
    async def get_system_resources(self) -> tuple:
        """
        获取系统资源使用情况
        
        Returns:
            tuple: (cpu_usage, memory_usage)
        """
        try:
            # 使用psutil获取系统资源信息
            import psutil
            
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            
            return cpu_percent, memory.percent
            
        except ImportError:
            # 如果psutil不可用，返回默认值
            return 0, 0
        except Exception as e:
            self.logger.error(f"获取系统资源失败: {str(e)}")
            return 0, 0
    
    async def backup_files(self, source_path: str, destination_path: str) -> bool:
        """
        备份文件
        
        Args:
            source_path: 源路径
            destination_path: 目标路径
            
        Returns:
            bool: 备份成功返回True，否则返回False
        """
        try:
            self.logger.info(f"开始备份文件: {source_path} -> {destination_path}")
            
            # 使用tar命令创建压缩包
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            backup_file = f"{destination_path}/backup_{timestamp}.tar.gz"
            
            cmd = f"tar -czf {backup_file} -C {os.path.dirname(source_path)} {os.path.basename(source_path)}"
            
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.logger.info(f"文件备份成功: {backup_file}")
                return True
            else:
                self.logger.error(f"文件备份失败: {result.stderr}")
                return False
                
        except Exception as e:
            self.logger.error(f"文件备份失败: {str(e)}")
            return False
    
    async def execute_shell_command(self, command: str, timeout: int = 30) -> Dict:
        """
        执行Shell命令
        
        Args:
            command: 要执行的命令
            timeout: 超时时间（秒）
            
        Returns:
            Dict: 执行结果
        """
        try:
            self.logger.info(f"执行Shell命令: {command}")
            
            process = await asyncio.create_subprocess_shell(
                command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            try:
                stdout, stderr = await asyncio.wait_for(
                    process.communicate(),
                    timeout=timeout
                )
                
                return {
                    "success": process.returncode == 0,
                    "stdout": stdout.decode('utf-8'),
                    "stderr": stderr.decode('utf-8'),
                    "returncode": process.returncode
                }
                
            except asyncio.TimeoutError:
                process.kill()
                return {
                    "success": False,
                    "error": f'命令执行超时 ({timeout}s)',
                    "returncode": -1
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "returncode": -1
            }
    
    async def get_system_status(self) -> Dict:
        """
        获取系统状态
        
        Returns:
            Dict: 系统状态信息
        """
        try:
            # 获取容器状态
            containers = await self.list_containers()
            running_containers = len([c for c in containers if "running" in c["status"].lower()])
            
            # 获取系统资源
            cpu_usage, memory_usage = await self.get_system_resources()
            
            # 获取健康检查状态
            health_checks = await self.check_system_health()
            healthy_components = len([h for h in health_checks if h["status"] == "healthy"])
            
            status = {
                "timestamp": datetime.now().isoformat(),
                "docker_available": await self.check_docker_available(),
                "total_containers": len(containers),
                "running_containers": running_containers,
                "cpu_usage": cpu_usage,
                "memory_usage": memory_usage,
                "health_checks": health_checks,
                "healthy_components": healthy_components,
                "unhealthy_components": len(health_checks) - healthy_components,
                "dependencies": {
                    "docker": DOCKER_AVAILABLE,
                    "yaml": YAML_AVAILABLE
                }
            }
            
            self.logger.info("系统状态已更新")
            return status
            
        except Exception as e:
            self.logger.error(f"获取系统状态失败: {str(e)}")
            return {"error": str(e)}


# 使用示例和测试
async def main():
    """主函数 - 演示使用方法"""
    print("⚙️ DevOps工程师技能演示")
    print("=" * 50)
    
    # 创建DevOps工程师
    devops = DevOpsEngineer()
    
    try:
        # 1. 检查系统状态
        print("1. 📊 检查系统状态...")
        system_status = await devops.get_system_status()
        print(f"   Docker可用: {system_status['docker_available']}")
        print(f"   总容器数: {system_status['total_containers']}")
        print(f"   运行中容器: {system_status['running_containers']}")
        print(f"   CPU使用率: {system_status['cpu_usage']}%")
        print(f"   内存使用率: {system_status['memory_usage']}%")
        
        # 2. 列出容器
        print("\n2. 🐳 列出容器...")
        containers = await devops.list_containers()
        if containers:
            for container in containers:
                print(f"   • {container['name']} ({container['status']}) - {container['image']}")
        else:
            print("   没有找到运行中的容器")
        
        # 3. 创建测试容器
        print("\n3. 🚀 创建测试容器...")
        container = await devops.create_container(
            image="alpine:latest",
            name="test-container",
            command=["echo", "Hello, DevOps!"],
            ports={}
        )
        
        if container:
            print(f"   ✅ 容器创建成功: {container['id']}")
            
            # 4. 启动容器
            print("\n4. ▶️ 启动容器...")
            success = await devops.start_container(container['id'])
            print(f"   启动结果: {'✅ 成功' if success else '❌ 失败'}")
            
            # 5. 获取容器状态
            print("\n5. 📈 获取容器状态...")
            containers = await devops.list_containers()
            for c in containers:
                if c['id'] == container['id']:
                    print(f"   • {c['name']} - {c['status']}")
                    break
            
            # 6. 获取容器日志
            print("\n6. 📋 获取容器日志...")
            logs = await devops.get_container_logs(container['id'])
            if logs:
                print(f"   日志内容: {logs[0] if logs else '无日志'}")
            
            # 7. 获取容器统计信息
            print("\n7. 📊 获取容器统计信息...")
            stats = await devops.get_container_stats(container['id'])
            if stats:
                print(f"   CPU使用率: {stats.get('cpu_percent', 0):.2f}%")
                print(f"   内存使用: {stats.get('memory_usage', 0) / 1024 / 1024:.2f} MB")
            
            # 8. 停止容器
            print("\n8. ⏹️ 停止容器...")
            success = await devops.stop_container(container['id'])
            print(f"   停止结果: {'✅ 成功' if success else '❌ 失败'}")
            
            # 9. 删除容器
            print("\n9. 🗑️ 删除容器...")
            success = await devops.remove_container(container['id'])
            print(f"   删除结果: {'✅ 成功' if success else '❌ 失败'}")
            
        else:
            print("   ❌ 容器创建失败")
        
        # 10. 部署应用示例
        print("\n10. 🚀 部署应用示例...")
        deployment_config = {
            "name": "web-app",
            "image": "nginx:latest",
            "ports": {"80": "8080"},
            "env": {
                "NGINX_PORT": "8080"
            }
        }
        
        deployment_result = await devops.deploy_application(deployment_config)
        print(f"   部署状态: {deployment_result['status']}")
        print(f"   部署信息: {deployment_result['message']}")
        
        # 11. 系统健康检查
        print("\n11. ❤️ 系统健康检查...")
        health_checks = await devops.check_system_health()
        for check in health_checks:
            status_icon = "✅" if check['status'] == 'healthy' else "⚠️"
            print(f"   {status_icon} {check['component']}: {check['message']}")
        
        # 12. Shell命令执行示例
        print("\n12. 🔧 Shell命令执行...")
        result = await devops.execute_shell_command("echo 'Hello from DevOps!'")
        print(f"   执行结果: {'✅ 成功' if result['success'] else '❌ 失败'}")
        if result['success']:
            print(f"   输出: {result['stdout'].strip()}")
        
        print("\n🎉 DevOps工程师技能演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中出错: {str(e)}")
        
    finally:
        print("\n🔄 清理资源...")
        # 清理所有测试容器
        containers = await devops.list_containers()
        for container in containers:
            if "test" in container['name'] or "web-app" in container['name']:
                await devops.stop_container(container['id'])
                await devops.remove_container(container['id'])

if __name__ == "__main__":
    asyncio.run(main())