#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工作流程自动化技能核心管理器
支持创建、管理和执行各种工作流程
"""

import asyncio
import json
import logging
import subprocess
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import uuid
import os
from pathlib import Path

class WorkflowManager:
    """工作流程管理器"""
    
    def __init__(self, config_dir: str = None):
        """
        初始化工作流程管理器
        
        Args:
            config_dir: 配置文件目录
        """
        self.config_dir = config_dir or os.path.join(os.path.dirname(__file__), 'config')
        self.workflows_dir = os.path.join(self.config_dir, 'workflows')
        self.logs_dir = os.path.join(self.config_dir, 'logs')
        self.templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
        
        # 创建目录
        os.makedirs(self.config_dir, exist_ok=True)
        os.makedirs(self.workflows_dir, exist_ok=True)
        os.makedirs(self.logs_dir, exist_ok=True)
        
        # 初始化存储
        self.workflows: Dict[str, Dict] = {}
        self.running_tasks: Dict[str, asyncio.Task] = {}
        self.scheduler = None
        
        # 设置日志
        self.logger = self._setup_logger()
        
        # 加载现有工作流
        self._load_workflows()
        
    def _setup_logger(self):
        """设置日志记录"""
        logger = logging.getLogger('WorkflowManager')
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
    
    def _load_workflows(self):
        """加载现有工作流"""
        try:
            if os.path.exists(os.path.join(self.workflows_dir, 'workflows.json')):
                with open(os.path.join(self.workflows_dir, 'workflows.json'), 'r') as f:
                    self.workflows = json.load(f)
                self.logger.info(f"加载了 {len(self.workflows)} 个工作流")
        except Exception as e:
            self.logger.error(f"加载工作流失败: {str(e)}")
            self.workflows = {}
    
    def _save_workflows(self):
        """保存工作流配置"""
        try:
            with open(os.path.join(self.workflows_dir, 'workflows.json'), 'w') as f:
                json.dump(self.workflows, f, indent=2)
            self.logger.info("工作流配置已保存")
        except Exception as e:
            self.logger.error(f"保存工作流配置失败: {str(e)}")
    
    def _get_workflow_id(self, workflow_name: str) -> str:
        """获取工作流ID"""
        return workflow_name.lower().replace(' ', '_').replace('-', '_')
    
    def create_workflow(self, workflow_def: Dict) -> bool:
        """
        创建工作流
        
        Args:
            workflow_def: 工作流定义
            
        Returns:
            bool: 创建成功返回True，否则返回False
        """
        try:
            workflow_name = workflow_def.get('name')
            if not workflow_name:
                self.logger.error("工作流名称不能为空")
                return False
            
            workflow_id = self._get_workflow_id(workflow_name)
            
            # 验证工作流定义
            if not self._validate_workflow(workflow_def):
                return False
            
            # 添加ID和时间戳
            workflow_def['id'] = workflow_id
            workflow_def['created_at'] = datetime.now().isoformat()
            workflow_def['status'] = 'created'
            workflow_def['last_run'] = None
            workflow_def['run_count'] = 0
            workflow_def['success_count'] = 0
            workflow_def['failure_count'] = 0
            
            # 保存工作流
            self.workflows[workflow_id] = workflow_def
            self._save_workflows()
            
            self.logger.info(f"工作流创建成功: {workflow_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"创建工作流失败: {str(e)}")
            return False
    
    def _validate_workflow(self, workflow_def: Dict) -> bool:
        """
        验证工作流定义
        
        Args:
            workflow_def: 工作流定义
            
        Returns:
            bool: 验证通过返回True，否则返回False
        """
        try:
            # 必需字段
            required_fields = ['name', 'description', 'schedule', 'tasks']
            for field in required_fields:
                if field not in workflow_def:
                    self.logger.error(f"缺少必需字段: {field}")
                    return False
            
            # 验证tasks
            tasks = workflow_def.get('tasks', [])
            if not isinstance(tasks, list) or len(tasks) == 0:
                self.logger.error("tasks必须是有效的列表")
                return False
            
            for task in tasks:
                if 'name' not in task or 'command' not in task:
                    self.logger.error("每个task必须包含name和command")
                    return False
            
            # 验证cron表达式
            schedule = workflow_def.get('schedule')
            if not self._validate_cron(schedule):
                self.logger.error(f"无效的cron表达式: {schedule}")
                return False
            
            return True
            
        except Exception as e:
            self.logger.error(f"验证工作流失败: {str(e)}")
            return False
    
    def _validate_cron(self, cron_expr: str) -> bool:
        """验证cron表达式"""
        try:
            croniter.croniter(cron_expr)
            return True
        except:
            return False
    
    def delete_workflow(self, workflow_id: str) -> bool:
        """
        删除工作流
        
        Args:
            workflow_id: 工作流ID
            
        Returns:
            bool: 删除成功返回True，否则返回False
        """
        try:
            if workflow_id in self.workflows:
                # 停止运行中的任务
                if workflow_id in self.running_tasks:
                    self.running_tasks[workflow_id].cancel()
                    del self.running_tasks[workflow_id]
                
                # 删除工作流
                del self.workflows[workflow_id]
                self._save_workflows()
                
                self.logger.info(f"工作流删除成功: {workflow_id}")
                return True
            else:
                self.logger.warning(f"工作流不存在: {workflow_id}")
                return False
                
        except Exception as e:
            self.logger.error(f"删除工作流失败: {str(e)}")
            return False
    
    def get_workflow(self, workflow_id: str) -> Optional[Dict]:
        """
        获取工作流信息
        
        Args:
            workflow_id: 工作流ID
            
        Returns:
            Dict: 工作流信息，不存在返回None
        """
        return self.workflows.get(workflow_id)
    
    def list_workflows(self) -> List[Dict]:
        """
        列出所有工作流
        
        Returns:
            List[Dict]: 工作流列表
        """
        return list(self.workflows.values())
    
    def start_workflow(self, workflow_id: str) -> bool:
        """
        启动工作流
        
        Args:
            workflow_id: 工作流ID
            
        Returns:
            bool: 启动成功返回True，否则返回False
        """
        try:
            workflow = self.get_workflow(workflow_id)
            if not workflow:
                self.logger.error(f"工作流不存在: {workflow_id}")
                return False
            
            if workflow_id in self.running_tasks:
                self.logger.warning(f"工作流已经在运行: {workflow_id}")
                return False
            
            # 创建异步任务
            task = asyncio.create_task(self._run_workflow(workflow))
            self.running_tasks[workflow_id] = task
            
            # 更新状态
            workflow['status'] = 'running'
            self._save_workflows()
            
            self.logger.info(f"工作流启动成功: {workflow_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"启动工作流失败: {str(e)}")
            return False
    
    def stop_workflow(self, workflow_id: str) -> bool:
        """
        停止工作流
        
        Args:
            workflow_id: 工作流ID
            
        Returns:
            bool: 停止成功返回True，否则返回False
        """
        try:
            if workflow_id in self.running_tasks:
                self.running_tasks[workflow_id].cancel()
                del self.running_tasks[workflow_id]
                
                # 更新状态
                workflow = self.get_workflow(workflow_id)
                if workflow:
                    workflow['status'] = 'stopped'
                    self._save_workflows()
                
                self.logger.info(f"工作流停止成功: {workflow_id}")
                return True
            else:
                self.logger.warning(f"工作流未在运行: {workflow_id}")
                return False
                
        except Exception as e:
            self.logger.error(f"停止工作流失败: {str(e)}")
            return False
    
    async def _run_workflow(self, workflow: Dict):
        """
        执行工作流
        
        Args:
            workflow: 工作流定义
        """
        workflow_id = workflow['id']
        workflow_name = workflow['name']
        
        try:
            self.logger.info(f"开始执行工作流: {workflow_name}")
            
            # 更新状态
            workflow['status'] = 'running'
            workflow['last_run'] = datetime.now().isoformat()
            workflow['run_count'] += 1
            self._save_workflows()
            
            # 执行任务
            tasks = workflow.get('tasks', [])
            success = True
            
            for task in tasks:
                task_name = task['name']
                command = task['command']
                
                self.logger.info(f"执行任务: {task_name}")
                
                try:
                    # 执行命令
                    result = await self._execute_command(command, task.get('timeout', 300))
                    
                    if result['success']:
                        self.logger.info(f"任务执行成功: {task_name}")
                        
                        # 检查是否需要执行下一个任务
                        if 'depends_on' in task:
                            dep_task = task['depends_on']
                            if not self._check_dependency(tasks, dep_task):
                                self.logger.warning(f"依赖任务未成功，跳过: {task_name}")
                                success = False
                                break
                    else:
                        self.logger.error(f"任务执行失败: {task_name} - {result['error']}")
                        success = False
                        
                        # 处理失败策略
                        if 'on_failure' in task:
                            await self._handle_failure(task['on_failure'])
                        break
                        
                except Exception as e:
                    self.logger.error(f"任务执行异常: {task_name} - {str(e)}")
                    success = False
                    break
            
            # 更新统计信息
            if success:
                workflow['success_count'] += 1
                self.logger.info(f"工作流执行成功: {workflow_name}")
                
                # 处理成功通知
                if 'notifications' in workflow and 'success' in workflow['notifications']:
                    await self._handle_notification(workflow['notifications']['success'])
            else:
                workflow['failure_count'] += 1
                self.logger.error(f"工作流执行失败: {workflow_name}")
                
                # 处理失败通知
                if 'notifications' in workflow and 'failure' in workflow['notifications']:
                    await self._handle_notification(workflow['notifications']['failure'])
            
            # 更新状态
            workflow['status'] = 'completed' if success else 'failed'
            self._save_workflows()
            
            self.logger.info(f"工作流执行完成: {workflow_name} - {'成功' if success else '失败'}")
            
        except Exception as e:
            self.logger.error(f"工作流执行异常: {workflow_name} - {str(e)}")
            workflow['status'] = 'error'
            workflow['failure_count'] += 1
            self._save_workflows()
    
    async def _execute_command(self, command: str, timeout: int = 300) -> Dict:
        """
        执行命令
        
        Args:
            command: 要执行的命令
            timeout: 超时时间（秒）
            
        Returns:
            Dict: 执行结果
        """
        try:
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
                    'success': process.returncode == 0,
                    'stdout': stdout.decode('utf-8'),
                    'stderr': stderr.decode('utf-8'),
                    'returncode': process.returncode
                }
                
            except asyncio.TimeoutError:
                process.kill()
                return {
                    'success': False,
                    'error': f'命令执行超时 ({timeout}s)',
                    'returncode': -1
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'returncode': -1
            }
    
    def _check_dependency(self, tasks: List[Dict], dep_task: str) -> bool:
        """
        检查任务依赖
        
        Args:
            tasks: 任务列表
            dep_task: 依赖任务名称
            
        Returns:
            bool: 依赖满足返回True，否则返回False
        """
        for task in tasks:
            if task['name'] == dep_task:
                return True
        return False
    
    async def _handle_failure(self, failure_config: Dict):
        """
        处理任务失败
        
        Args:
            failure_config: 失败配置
        """
        if 'notify' in failure_config:
            await self._send_notification('failure', failure_config['notify'])
        elif 'webhook' in failure_config:
            await self._send_webhook(failure_config['webhook'])
    
    async def _handle_notification(self, notification_config: Dict):
        """
        处理通知
        
        Args:
            notification_config: 通知配置
        """
        if 'email' in notification_config:
            await self._send_notification('success', notification_config['email'])
        elif 'webhook' in notification_config:
            await self._send_webhook(notification_config['webhook'])
    
    async def _send_notification(self, type: str, recipient: str):
        """
        发送通知
        
        Args:
            type: 通知类型
            recipient: 接收者
        """
        self.logger.info(f"发送{type}通知到: {recipient}")
        # 这里可以实现具体的邮件发送逻辑
    
    async def _send_webhook(self, url: str):
        """
        发送webhook
        
        Args:
            url: webhook URL
        """
        self.logger.info(f"发送webhook到: {url}")
        # 这里可以实现具体的webhook发送逻辑
    
    def start_scheduler(self):
        """启动调度器"""
        if self.scheduler is None:
            self.scheduler = asyncio.create_task(self._schedule_workflows())
            self.logger.info("调度器已启动")
    
    def stop_scheduler(self):
        """停止调度器"""
        if self.scheduler is not None:
            self.scheduler.cancel()
            self.scheduler = None
            self.logger.info("调度器已停止")
    
    async def _schedule_workflows(self):
        """
        调度工作流
        """
        self.logger.info("开始调度工作流")
        
        while True:
            try:
                current_time = datetime.now()
                
                for workflow_id, workflow in self.workflows.items():
                    if workflow['status'] in ['created', 'completed', 'failed']:
                        schedule = workflow.get('schedule')
                        
                        if schedule and self._should_run(schedule, current_time):
                            self.logger.info(f"准备执行工作流: {workflow['name']}")
                            self.start_workflow(workflow_id)
                
                # 每分钟检查一次
                await asyncio.sleep(60)
                
            except Exception as e:
                self.logger.error(f"调度工作流异常: {str(e)}")
                await asyncio.sleep(60)
    
    def _should_run(self, cron_expr: str, current_time: datetime) -> bool:
        """
        判断是否应该运行
        
        Args:
            cron_expr: cron表达式
            current_time: 当前时间
            
        Returns:
            bool: 应该运行返回True，否则返回False
        """
        try:
            cron = croniter.croniter(cron_expr, current_time)
            next_run = cron.get_next(datetime)
            
            # 如果下一次运行时间在下一分钟内，则应该运行
            time_diff = (next_run - current_time).total_seconds()
            return time_diff < 60
            
        except Exception as e:
            self.logger.error(f"判断运行时间失败: {str(e)}")
            return False
    
    def get_workflow_status(self, workflow_id: str) -> Dict:
        """
        获取工作流状态
        
        Args:
            workflow_id: 工作流ID
            
        Returns:
            Dict: 状态信息
        """
        workflow = self.get_workflow(workflow_id)
        if not workflow:
            return {'exists': False}
        
        return {
            'exists': True,
            'id': workflow['id'],
            'name': workflow['name'],
            'status': workflow['status'],
            'created_at': workflow.get('created_at'),
            'last_run': workflow.get('last_run'),
            'run_count': workflow.get('run_count', 0),
            'success_count': workflow.get('success_count', 0),
            'failure_count': workflow.get('failure_count', 0),
            'is_running': workflow_id in self.running_tasks
        }
    
    def get_system_status(self) -> Dict:
        """
        获取系统状态
        
        Returns:
            Dict: 系统状态
        """
        return {
            'total_workflows': len(self.workflows),
            'running_workflows': len(self.running_tasks),
            'workflows_status': {
                status: len([w for w in self.workflows.values() if w.get('status') == status])
                for status in ['created', 'running', 'completed', 'failed', 'stopped']
            },
            'config_dir': self.config_dir,
            'workflows_dir': self.workflows_dir,
            'logs_dir': self.logs_dir,
            'scheduler_active': self.scheduler is not None
        }


# 使用示例和测试
def main():
    """主函数 - 演示使用方法"""
    print("🔄 工作流程自动化演示")
    print("=" * 50)
    
    # 创建工作流管理器
    workflow = WorkflowManager()
    
    # 定义简单工作流
    simple_workflow = {
        "name": "简单备份任务",
        "description": "演示用的简单备份任务",
        "schedule": "*/1 * * * *",  # 每分钟运行
        "tasks": [
            {
                "name": "创建备份文件",
                "command": "echo 'Backup created at $(date)' > /tmp/demo_backup_$(date +%Y%m%d_%H%M%S).txt",
                "timeout": 30
            },
            {
                "name": "显示备份信息",
                "command": "ls -la /tmp/demo_backup_*.txt",
                "depends_on": "创建备份文件"
            }
        ],
        "notifications": {
            "success": {"email": "admin@example.com"},
            "failure": {"email": "admin@example.com"}
        }
    }
    
    print("📝 创建工作流...")
    success = workflow.create_workflow(simple_workflow)
    
    if success:
        print("✅ 工作流创建成功")
        print(f"📋 工作流ID: {workflow._get_workflow_id(simple_workflow['name'])}")
    else:
        print("❌ 工作流创建失败")
        return
    
    print()
    print("📊 工作流状态:")
    workflows = workflow.list_workflows()
    for wf in workflows:
        status = workflow.get_workflow_status(wf['id'])
        print(f"  • {wf['name']}: {status['status']}")
    
    print()
    print("🔧 系统状态:")
    system_status = workflow.get_system_status()
    print(f"  • 总工作流数: {system_status['total_workflows']}")
    print(f"  • 运行中工作流: {system_status['running_workflows']}")
    print(f"  • 调度器状态: {'运行中' if system_status['scheduler_active'] else '停止'}")
    
    print()
    print("🎉 工作流程自动化演示完成！")

if __name__ == "__main__":
    main()