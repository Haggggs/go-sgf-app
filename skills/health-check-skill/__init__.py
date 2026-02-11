"""
health-check-skill - 健康检查技能
提供统一的系统健康检查、监控和自动化修复功能

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import os
import time
import subprocess
import psutil
import threading
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, List, Optional, Union
import logging
import requests
import sqlite3
from dataclasses import dataclass, asdict
from enum import Enum

class HealthStatus(Enum):
    """健康状态枚举"""
    HEALTHY = "healthy"
    WARNING = "warning"
    CRITICAL = "critical"
    UNKNOWN = "unknown"

@dataclass
class HealthCheckResult:
    """健康检查结果"""
    component: str
    status: HealthStatus
    message: str
    details: Dict[str, Any]
    timestamp: datetime
    metrics: Dict[str, Any]
    
class HealthCheckSkill:
    """健康检查技能"""
    
    def __init__(self, config_path: Optional[str] = None):
        """
        初始化健康检查技能
        
        Args:
            config_path: 配置文件路径
        """
        self.skill_dir = Path(__file__).parent
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        
        # 设置路径
        self.config_path = Path(config_path) if config_path else (self.skill_dir / "config.json")
        self.reports_dir = self.skill_dir / "reports"
        self.history_dir = self.skill_dir / "history"
        self.logs_dir = self.skill_dir / "logs"
        
        # 确保目录存在
        self.reports_dir.mkdir(exist_ok=True)
        self.history_dir.mkdir(exist_ok=True)
        self.logs_dir.mkdir(exist_ok=True)
        
        # 加载配置
        self.config = self._load_config()
        self.logger = self._setup_logger()
        
        # 初始化数据库
        self.db_path = self.history_dir / "health_checks.db"
        self._init_database()
        
        # 初始化状态
        self.check_history = []
        self.alert_thresholds = self._load_alert_thresholds()
        self.auto_repair_enabled = self.config.get("auto_repair", True)
        
        # 启动监控线程
        self.monitoring = False
        self.monitor_thread = None
        self._start_monitoring()
        
        self.logger.info("健康检查技能初始化完成")
    
    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger('health_check')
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
        """加载配置文件"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            # 返回默认配置
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """获取默认配置"""
        return {
            "check_interval": 60,  # 检查间隔（秒）
            "auto_repair": True,   # 启用自动修复
            "log_level": "INFO",
            "retention_days": 30,  # 数据保留天数
            "email_alerts": False,
            "webhook_url": None,
            "components": {
                "system": {
                    "enabled": True,
                    "checks": ["cpu", "memory", "disk", "network"]
                },
                "applications": {
                    "enabled": True,
                    "checks": ["finder", "terminal", "safari"]
                },
                "skills": {
                    "enabled": True,
                    "checks": ["status", "dependencies", "performance"]
                }
            }
        }
    
    def _load_alert_thresholds(self) -> Dict[str, Any]:
        """加载告警阈值"""
        return self.config.get("alert_thresholds", {
            "cpu_percent": 80,
            "memory_percent": 85,
            "disk_percent": 90,
            "network_errors": 5,
            "response_time": 5.0,
            "error_count": 10
        })
    
    def _init_database(self):
        """初始化数据库"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 创建健康检查记录表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS health_checks (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        component TEXT NOT NULL,
                        status TEXT NOT NULL,
                        message TEXT,
                        details TEXT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                        metrics TEXT
                    )
                ''')
                
                # 创建性能指标表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS performance_metrics (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        component TEXT NOT NULL,
                        metric_name TEXT NOT NULL,
                        metric_value REAL,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                
                # 创建告警记录表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS alerts (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        component TEXT NOT NULL,
                        alert_type TEXT NOT NULL,
                        message TEXT,
                        severity TEXT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                        resolved BOOLEAN DEFAULT FALSE
                    )
                ''')
                
                conn.commit()
                self.logger.info("数据库初始化完成")
                
        except Exception as e:
            self.logger.error(f"数据库初始化失败: {e}")
    
    def check_system_health(self) -> List[HealthCheckResult]:
        """检查系统整体健康状态"""
        results = []
        
        try:
            # CPU检查
            cpu_percent = psutil.cpu_percent(interval=1)
            cpu_status = self._evaluate_metric(cpu_percent, self.alert_thresholds["cpu_percent"])
            results.append(HealthCheckResult(
                component="CPU",
                status=cpu_status,
                message=f"CPU使用率: {cpu_percent}%",
                details={"cpu_percent": cpu_percent, "cores": psutil.cpu_count()},
                timestamp=datetime.now(),
                metrics={"cpu_percent": cpu_percent}
            ))
            
            # 内存检查
            memory = psutil.virtual_memory()
            memory_status = self._evaluate_metric(memory.percent, self.alert_thresholds["memory_percent"])
            results.append(HealthCheckResult(
                component="Memory",
                status=memory_status,
                message=f"内存使用率: {memory.percent}%",
                details={
                    "memory_percent": memory.percent,
                    "total": memory.total,
                    "available": memory.available,
                    "used": memory.used
                },
                timestamp=datetime.now(),
                metrics={"memory_percent": memory.percent}
            ))
            
            # 磁盘检查
            disk = psutil.disk_usage('/')
            disk_status = self._evaluate_metric(disk.percent, self.alert_thresholds["disk_percent"])
            results.append(HealthCheckResult(
                component="Disk",
                status=disk_status,
                message=f"磁盘使用率: {disk.percent}%",
                details={
                    "disk_percent": disk.percent,
                    "total": disk.total,
                    "used": disk.used,
                    "free": disk.free
                },
                timestamp=datetime.now(),
                metrics={"disk_percent": disk.percent}
            ))
            
            # 网络检查
            network_status = self._check_network_health()
            results.append(network_status)
            
            # 系统负载检查
            load_status = self._check_system_load()
            results.append(load_status)
            
        except Exception as e:
            self.logger.error(f"系统健康检查失败: {e}")
            results.append(HealthCheckResult(
                component="System",
                status=HealthStatus.CRITICAL,
                message=f"系统健康检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            ))
        
        return results
    
    def _evaluate_metric(self, value: float, threshold: float) -> HealthStatus:
        """评估指标状态"""
        if value >= threshold:
            return HealthStatus.CRITICAL
        elif value >= threshold * 0.8:
            return HealthStatus.WARNING
        else:
            return HealthStatus.HEALTHY
    
    def _check_network_health(self) -> HealthCheckResult:
        """检查网络健康状态"""
        try:
            # 测试网络连接
            response = requests.get("https://www.baidu.com", timeout=5)
            
            if response.status_code == 200:
                return HealthCheckResult(
                    component="Network",
                    status=HealthStatus.HEALTHY,
                    message="网络连接正常",
                    details={"response_time": response.elapsed.total_seconds()},
                    timestamp=datetime.now(),
                    metrics={"response_time": response.elapsed.total_seconds()}
                )
            else:
                return HealthCheckResult(
                    component="Network",
                    status=HealthStatus.WARNING,
                    message=f"网络连接异常，状态码: {response.status_code}",
                    details={"status_code": response.status_code},
                    timestamp=datetime.now(),
                    metrics={"status_code": response.status_code}
                )
                
        except Exception as e:
            return HealthCheckResult(
                component="Network",
                status=HealthStatus.CRITICAL,
                message=f"网络连接失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            )
    
    def _check_system_load(self) -> HealthCheckResult:
        """检查系统负载"""
        try:
            load_avg = os.getloadavg()
            cpu_count = psutil.cpu_count()
            
            # 计算负载百分比
            load_percent = (load_avg[0] / cpu_count) * 100
            
            load_status = self._evaluate_metric(load_percent, 80)
            
            return HealthCheckResult(
                component="System Load",
                status=load_status,
                message=f"系统负载: {load_avg[0]:.2f} ({load_percent:.1f}%)",
                details={
                    "load_avg_1min": load_avg[0],
                    "load_avg_5min": load_avg[1],
                    "load_avg_15min": load_avg[2],
                    "cpu_count": cpu_count,
                    "load_percent": load_percent
                },
                timestamp=datetime.now(),
                metrics={
                    "load_avg_1min": load_avg[0],
                    "load_avg_5min": load_avg[1],
                    "load_avg_15min": load_avg[2],
                    "load_percent": load_percent
                }
            )
            
        except Exception as e:
            return HealthCheckResult(
                component="System Load",
                status=HealthStatus.CRITICAL,
                message=f"系统负载检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            )
    
    def check_applications_health(self) -> List[HealthCheckResult]:
        """检查应用程序健康状态"""
        results = []
        
        try:
            # 检查Finder
            finder_status = self._check_finder_health()
            results.append(finder_status)
            
            # 检查Terminal
            terminal_status = self._check_terminal_health()
            results.append(terminal_status)
            
            # 检查Safari
            safari_status = self._check_safari_health()
            results.append(safari_status)
            
        except Exception as e:
            self.logger.error(f"应用程序健康检查失败: {e}")
            results.append(HealthCheckResult(
                component="Applications",
                status=HealthStatus.CRITICAL,
                message=f"应用程序健康检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            ))
        
        return results
    
    def _check_finder_health(self) -> HealthCheckResult:
        """检查Finder状态"""
        try:
            # 检查Finder进程是否存在
            for proc in psutil.process_iter(['name']):
                if proc.info['name'] == 'Finder':
                    return HealthCheckResult(
                        component="Finder",
                        status=HealthStatus.HEALTHY,
                        message="Finder运行正常",
                        details={"pid": proc.pid, "status": "running"},
                        timestamp=datetime.now(),
                        metrics={"pid": proc.pid}
                    )
            
            return HealthCheckResult(
                component="Finder",
                status=HealthStatus.CRITICAL,
                message="Finder进程未找到",
                details={"status": "not_found"},
                timestamp=datetime.now(),
                metrics={}
            )
            
        except Exception as e:
            return HealthCheckResult(
                component="Finder",
                status=HealthStatus.CRITICAL,
                message=f"Finder检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            )
    
    def _check_terminal_health(self) -> HealthCheckResult:
        """检查Terminal状态"""
        try:
            # 检查Terminal进程
            terminal_processes = []
            for proc in psutil.process_iter(['name']):
                if 'Terminal' in proc.info['name']:
                    terminal_processes.append(proc.pid)
            
            if terminal_processes:
                return HealthCheckResult(
                    component="Terminal",
                    status=HealthStatus.HEALTHY,
                    message=f"Terminal运行正常 ({len(terminal_processes)}个实例)",
                    details={"pids": terminal_processes, "count": len(terminal_processes)},
                    timestamp=datetime.now(),
                    metrics={"process_count": len(terminal_processes)}
                )
            else:
                return HealthCheckResult(
                    component="Terminal",
                    status=HealthStatus.WARNING,
                    message="未发现Terminal进程",
                    details={"status": "no_terminal"},
                    timestamp=datetime.now(),
                    metrics={}
                )
                
        except Exception as e:
            return HealthCheckResult(
                component="Terminal",
                status=HealthStatus.CRITICAL,
                message=f"Terminal检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            )
    
    def _check_safari_health(self) -> HealthCheckResult:
        """检查Safari状态"""
        try:
            # 检查Safari进程
            safari_processes = []
            for proc in psutil.process_iter(['name']):
                if 'Safari' in proc.info['name']:
                    safari_processes.append(proc.pid)
            
            if safari_processes:
                return HealthCheckResult(
                    component="Safari",
                    status=HealthStatus.HEALTHY,
                    message=f"Safari运行正常 ({len(safari_processes)}个实例)",
                    details={"pids": safari_processes, "count": len(safari_processes)},
                    timestamp=datetime.now(),
                    metrics={"process_count": len(safari_processes)}
                )
            else:
                return HealthCheckResult(
                    component="Safari",
                    status=HealthStatus.HEALTHY,
                    message="Safari未运行 (正常状态)",
                    details={"status": "not_running"},
                    timestamp=datetime.now(),
                    metrics={}
                )
                
        except Exception as e:
            return HealthCheckResult(
                component="Safari",
                status=HealthStatus.CRITICAL,
                message=f"Safari检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            )
    
    def check_skills_health(self) -> List[HealthCheckResult]:
        """检查技能系统健康状态"""
        results = []
        
        try:
            # 检查技能目录
            skills_status = self._check_skills_directory()
            results.append(skills_status)
            
            # 检查技能依赖
            dependencies_status = self._check_skills_dependencies()
            results.append(dependencies_status)
            
            # 检查技能性能
            performance_status = self._check_skills_performance()
            results.append(performance_status)
            
        except Exception as e:
            self.logger.error(f"技能健康检查失败: {e}")
            results.append(HealthCheckResult(
                component="Skills",
                status=HealthStatus.CRITICAL,
                message=f"技能健康检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            ))
        
        return results
    
    def _check_skills_directory(self) -> HealthCheckResult:
        """检查技能目录状态"""
        try:
            skills_dir = Path("/Users/galthran2027/.openclaw/workspace/skills")
            
            if not skills_dir.exists():
                return HealthCheckResult(
                    component="Skills Directory",
                    status=HealthStatus.CRITICAL,
                    message="技能目录不存在",
                    details={"path": str(skills_dir)},
                    timestamp=datetime.now(),
                    metrics={}
                )
            
            # 统计技能数量
            skill_count = len([f for f in skills_dir.iterdir() if f.is_dir()])
            
            # 检查是否有异常文件
            files = list(skills_dir.rglob("*"))
            error_files = [f for f in files if f.suffix in ['.tmp', '.bak', '.error']]
            
            if error_files:
                return HealthCheckResult(
                    component="Skills Directory",
                    status=HealthStatus.WARNING,
                    message=f"发现 {len(error_files)} 个异常文件",
                    details={
                        "total_skills": skill_count,
                        "error_files": [str(f) for f in error_files],
                        "error_count": len(error_files)
                    },
                    timestamp=datetime.now(),
                    metrics={
                        "total_skills": skill_count,
                        "error_count": len(error_files)
                    }
                )
            else:
                return HealthCheckResult(
                    component="Skills Directory",
                    status=HealthStatus.HEALTHY,
                    message=f"技能目录正常 ({skill_count}个技能)",
                    details={"total_skills": skill_count, "error_files": []},
                    timestamp=datetime.now(),
                    metrics={"total_skills": skill_count}
                )
                
        except Exception as e:
            return HealthCheckResult(
                component="Skills Directory",
                status=HealthStatus.CRITICAL,
                message=f"技能目录检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            )
    
    def _check_skills_dependencies(self) -> HealthCheckResult:
        """检查技能依赖状态"""
        try:
            import skills
            
            # 检查主要技能模块
            required_skills = [
                'system_launcher_skill',
                'asr_skill', 
                'gmail_skill',
                'tts_skill'
            ]
            
            missing_skills = []
            available_skills = []
            
            for skill_name in required_skills:
                try:
                    __import__(f"skills.{skill_name}")
                    available_skills.append(skill_name)
                except ImportError:
                    missing_skills.append(skill_name)
            
            if missing_skills:
                return HealthCheckResult(
                    component="Skills Dependencies",
                    status=HealthStatus.WARNING,
                    message=f"发现 {len(missing_skills)} 个缺失的技能",
                    details={
                        "available_skills": available_skills,
                        "missing_skills": missing_skills,
                        "missing_count": len(missing_skills)
                    },
                    timestamp=datetime.now(),
                    metrics={
                        "available_count": len(available_skills),
                        "missing_count": len(missing_skills)
                    }
                )
            else:
                return HealthCheckResult(
                    component="Skills Dependencies",
                    status=HealthStatus.HEALTHY,
                    message=f"所有依赖技能正常 ({len(available_skills)}个)",
                    details={"available_skills": available_skills, "missing_skills": []},
                    timestamp=datetime.now(),
                    metrics={"available_count": len(available_skills)}
                )
                
        except Exception as e:
            return HealthCheckResult(
                component="Skills Dependencies",
                status=HealthStatus.CRITICAL,
                message=f"技能依赖检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            )
    
    def _check_skills_performance(self) -> HealthCheckResult:
        """检查技能性能状态"""
        try:
            import skills
            
            # 检查主要技能的导入和基本功能
            skills_to_test = [
                'system_launcher_skill',
                'asr_skill',
                'gmail_skill',
                'tts_skill'
            ]
            
            performance_results = {}
            
            for skill_name in skills_to_test:
                try:
                    start_time = time.time()
                    skill_module = __import__(f"skills.{skill_name}")
                    import_time = time.time() - start_time
                    
                    performance_results[skill_name] = {
                        "import_time": import_time,
                        "status": "success"
                    }
                    
                except Exception as e:
                    performance_results[skill_name] = {
                        "import_time": None,
                        "status": "failed",
                        "error": str(e)
                    }
            
            # 计算平均导入时间
            successful_imports = [r for r in performance_results.values() if r["status"] == "success"]
            if successful_imports:
                avg_import_time = sum(r["import_time"] for r in successful_imports) / len(successful_imports)
            else:
                avg_import_time = 0
            
            # 评估性能
            if avg_import_time > 2.0:
                performance_status = HealthStatus.WARNING
            elif avg_import_time > 5.0:
                performance_status = HealthStatus.CRITICAL
            else:
                performance_status = HealthStatus.HEALTHY
            
            return HealthCheckResult(
                component="Skills Performance",
                status=performance_status,
                message=f"技能性能状态 - 平均导入时间: {avg_import_time:.3f}s",
                details=performance_results,
                timestamp=datetime.now(),
                metrics={
                    "avg_import_time": avg_import_time,
                    "successful_imports": len(successful_imports),
                    "total_skills_tested": len(skills_to_test)
                }
            )
            
        except Exception as e:
            return HealthCheckResult(
                component="Skills Performance",
                status=HealthStatus.CRITICAL,
                message=f"技能性能检查失败: {e}",
                details={"error": str(e)},
                timestamp=datetime.now(),
                metrics={}
            )
    
    def generate_health_report(self, detailed: bool = False) -> Dict[str, Any]:
        """生成健康报告"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "overall_status": HealthStatus.HEALTHY,
            "components": {}
        }
        
        try:
            # 系统健康检查
            system_results = self.check_system_health()
            report["components"]["system"] = {
                "status": self._get_worst_status(system_results),
                "checks": [self._result_to_dict(result) for result in system_results]
            }
            
            # 应用程序健康检查
            app_results = self.check_applications_health()
            report["components"]["applications"] = {
                "status": self._get_worst_status(app_results),
                "checks": [self._result_to_dict(result) for result in app_results]
            }
            
            # 技能健康检查
            skills_results = self.check_skills_health()
            report["components"]["skills"] = {
                "status": self._get_worst_status(skills_results),
                "checks": [self._result_to_dict(result) for result in skills_results]
            }
            
            # 计算整体状态
            all_results = system_results + app_results + skills_results
            report["overall_status"] = self._get_worst_status(all_results)
            
            # 添加摘要
            report["summary"] = self._generate_summary(all_results)
            
            # 如果需要详细报告，添加更多信息
            if detailed:
                report["recommendations"] = self._generate_recommendations(all_results)
                report["historical_data"] = self._get_historical_data()
                report["performance_trends"] = self._analyze_performance_trends()
            
            # 保存报告
            self._save_report(report, detailed)
            
        except Exception as e:
            self.logger.error(f"生成健康报告失败: {e}")
            report["error"] = str(e)
        
        return report
    
    def _get_worst_status(self, results: List[HealthCheckResult]) -> HealthStatus:
        """获取最差的状态"""
        if not results:
            return HealthStatus.UNKNOWN
        
        worst_status = HealthStatus.HEALTHY
        for result in results:
            if result.status.value == "critical":
                return HealthStatus.CRITICAL
            elif result.status.value == "warning" and worst_status != HealthStatus.CRITICAL:
                worst_status = HealthStatus.WARNING
        
        return worst_status
    
    def _result_to_dict(self, result: HealthCheckResult) -> Dict[str, Any]:
        """将结果转换为字典"""
        return {
            "component": result.component,
            "status": result.status.value,
            "message": result.message,
            "details": result.details,
            "timestamp": result.timestamp.isoformat(),
            "metrics": result.metrics
        }
    
    def _generate_summary(self, results: List[HealthCheckResult]) -> Dict[str, Any]:
        """生成摘要"""
        summary = {
            "total_checks": len(results),
            "healthy": 0,
            "warning": 0,
            "critical": 0,
            "unknown": 0
        }
        
        for result in results:
            summary[result.status.value] += 1
        
        summary["health_percentage"] = (summary["healthy"] / summary["total_checks"]) * 100 if summary["total_checks"] > 0 else 0
        
        return summary
    
    def _generate_recommendations(self, results: List[HealthCheckResult]) -> List[str]:
        """生成建议"""
        recommendations = []
        
        critical_issues = [r for r in results if r.status == HealthStatus.CRITICAL]
        warning_issues = [r for r in results if r.status == HealthStatus.WARNING]
        
        for issue in critical_issues:
            if "CPU" in issue.component:
                recommendations.append("建议检查高CPU占用进程，考虑优化或终止不必要的进程")
            elif "Memory" in issue.component:
                recommendations.append("建议释放内存，关闭不必要的应用程序")
            elif "Disk" in issue.component:
                recommendations.append("建议清理磁盘空间，删除不必要的文件")
            elif "Network" in issue.component:
                recommendations.append("建议检查网络连接，重启网络服务")
            elif "Finder" in issue.component or "Terminal" in issue.component:
                recommendations.append("建议重启应用程序")
        
        for issue in warning_issues:
            if "CPU" in issue.component or "Memory" in issue.component:
                recommendations.append("系统资源使用率较高，建议关注")
        
        if not recommendations:
            recommendations.append("系统状态良好，建议定期进行健康检查")
        
        return recommendations
    
    def _get_historical_data(self) -> List[Dict[str, Any]]:
        """获取历史数据"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT component, status, message, timestamp 
                    FROM health_checks 
                    ORDER BY timestamp DESC 
                    LIMIT 100
                ''')
                
                historical_data = []
                for row in cursor.fetchall():
                    historical_data.append({
                        "component": row[0],
                        "status": row[1],
                        "message": row[2],
                        "timestamp": row[3]
                    })
                
                return historical_data
                
        except Exception as e:
            self.logger.error(f"获取历史数据失败: {e}")
            return []
    
    def _analyze_performance_trends(self) -> Dict[str, Any]:
        """分析性能趋势"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 分析CPU使用趋势
                cursor.execute('''
                    SELECT AVG(CAST(metrics->>'cpu_percent' AS REAL)), 
                           COUNT(*)
                    FROM health_checks 
                    WHERE component = 'CPU' 
                    AND timestamp > datetime('now', '-1 hour')
                ''')
                
                cpu_result = cursor.fetchone()
                cpu_avg = cpu_result[0] if cpu_result[0] else 0
                cpu_count = cpu_result[1] if cpu_result[1] else 0
                
                return {
                    "cpu_avg_last_hour": cpu_avg,
                    "cpu_sample_count": cpu_count,
                    "trend": "stable" if cpu_avg < 70 else "increasing" if cpu_avg > 90 else "normal"
                }
                
        except Exception as e:
            self.logger.error(f"分析性能趋势失败: {e}")
            return {}
    
    def _save_report(self, report: Dict[str, Any], detailed: bool = False):
        """保存报告"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"health_report_{timestamp}{'_detailed' if detailed else ''}.json"
            filepath = self.reports_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(report, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"健康报告已保存: {filepath}")
            
        except Exception as e:
            self.logger.error(f"保存报告失败: {e}")
    
    def auto_repair_issues(self, results: List[HealthCheckResult]) -> List[Dict[str, Any]]:
        """自动修复问题"""
        repairs = []
        
        if not self.auto_repair_enabled:
            return [{"status": "skipped", "reason": "自动修复已禁用"}]
        
        try:
            for result in results:
                if result.status == HealthStatus.CRITICAL:
                    repair_result = self._try_repair_issue(result)
                    repairs.append(repair_result)
                    
        except Exception as e:
            self.logger.error(f"自动修复失败: {e}")
            repairs.append({
                "status": "failed",
                "message": str(e)
            })
        
        return repairs
    
    def _try_repair_issue(self, result: HealthCheckResult) -> Dict[str, Any]:
        """尝试修复单个问题"""
        try:
            if "Memory" in result.component:
                # 清理内存
                import gc
                gc.collect()
                return {
                    "status": "attempted",
                    "component": result.component,
                    "action": "memory_cleanup",
                    "message": "已尝试清理内存"
                }
            
            elif "Disk" in result.component:
                # 清理临时文件
                import tempfile
                import shutil
                
                temp_dir = tempfile.gettempdir()
                temp_files = list(Path(temp_dir).glob("*.tmp"))
                
                for temp_file in temp_files[:10]:  # 最多删除10个临时文件
                    try:
                        temp_file.unlink()
                    except:
                        pass
                
                return {
                    "status": "attempted",
                    "component": result.component,
                    "action": "temp_cleanup",
                    "message": f"已清理 {len(temp_files[:10])} 个临时文件"
                }
            
            else:
                return {
                    "status": "skipped",
                    "component": result.component,
                    "reason": "不支持自动修复"
                }
                
        except Exception as e:
            return {
                "status": "failed",
                "component": result.component,
                "error": str(e)
            }
    
    def _start_monitoring(self):
        """启动监控线程"""
        if not self.monitoring:
            self.monitoring = True
            self.monitor_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
            self.monitor_thread.start()
            self.logger.info("监控线程已启动")
    
    def _monitoring_loop(self):
        """监控循环"""
        while self.monitoring:
            try:
                # 执行健康检查
                results = self.check_system_health()
                
                # 保存到数据库
                self._save_health_checks(results)
                
                # 检查是否需要告警
                self._check_alerts(results)
                
                # 等待下次检查
                time.sleep(self.config.get("check_interval", 60))
                
            except Exception as e:
                self.logger.error(f"监控循环错误: {e}")
                time.sleep(30)  # 出错时等待更短时间
    
    def _save_health_checks(self, results: List[HealthCheckResult]):
        """保存健康检查结果到数据库"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                for result in results:
                    cursor.execute('''
                        INSERT INTO health_checks 
                        (component, status, message, details, timestamp, metrics)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (
                        result.component,
                        result.status.value,
                        result.message,
                        json.dumps(result.details),
                        result.timestamp.isoformat(),
                        json.dumps(result.metrics)
                    ))
                
                conn.commit()
                
        except Exception as e:
            self.logger.error(f"保存健康检查结果失败: {e}")
    
    def _check_alerts(self, results: List[HealthCheckResult]):
        """检查是否需要发送告警"""
        critical_results = [r for r in results if r.status == HealthStatus.CRITICAL]
        
        if critical_results:
            # 这里可以添加邮件、webhook等告警方式
            self.logger.warning(f"发现 {len(critical_results)} 个严重问题")
            for result in critical_results:
                self.logger.warning(f"{result.component}: {result.message}")
    
    def get_latest_report(self) -> Dict[str, Any]:
        """获取最新的健康报告"""
        try:
            report_files = list(self.reports_dir.glob("health_report_*.json"))
            if not report_files:
                return {"error": "没有找到健康报告"}
            
            latest_report = max(report_files, key=lambda f: f.stat().st_mtime)
            
            with open(latest_report, 'r', encoding='utf-8') as f:
                return json.load(f)
                
        except Exception as e:
            return {"error": str(e)}
    
    def cleanup_old_data(self):
        """清理旧数据"""
        try:
            retention_days = self.config.get("retention_days", 30)
            cutoff_date = datetime.now() - timedelta(days=retention_days)
            
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 删除旧的健康检查记录
                cursor.execute('''
                    DELETE FROM health_checks 
                    WHERE timestamp < ?
                ''', (cutoff_date.isoformat(),))
                
                deleted_records = cursor.rowcount
                
                # 删除旧的性能指标
                cursor.execute('''
                    DELETE FROM performance_metrics 
                    WHERE timestamp < ?
                ''', (cutoff_date.isoformat(),))
                
                conn.commit()
                
                self.logger.info(f"清理了 {deleted_records} 条旧记录")
                
        except Exception as e:
            self.logger.error(f"清理旧数据失败: {e}")
    
    def shutdown(self):
        """关闭技能"""
        self.monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        
        self.logger.info("健康检查技能已关闭")

# 使用示例
if __name__ == "__main__":
    skill = HealthCheckSkill()
    
    print("=== 系统健康检查 ===")
    system_results = skill.check_system_health()
    for result in system_results:
        print(f"{result.component}: {result.status.value} - {result.message}")
    
    print("\n=== 应用程序健康检查 ===")
    app_results = skill.check_applications_health()
    for result in app_results:
        print(f"{result.component}: {result.status.value} - {result.message}")
    
    print("\n=== 技能健康检查 ===")
    skills_results = skill.check_skills_health()
    for result in skills_results:
        print(f"{result.component}: {result.status.value} - {result.message}")
    
    print("\n=== 生成健康报告 ===")
    report = skill.generate_health_report(detailed=True)
    print(f"整体状态: {report['overall_status'].value}")
    print(f"检查总数: {report['summary']['total_checks']}")
    print(f"健康比例: {report['summary']['health_percentage']:.1f}%")
    
    if report['summary']['critical'] > 0:
        print("\n=== 建议措施 ===")
        for rec in report.get('recommendations', []):
            print(f"- {rec}")
    
    # 自动修复问题
    print("\n=== 自动修复 ===")
    all_results = system_results + app_results + skills_results
    repairs = skill.auto_repair_issues(all_results)
    for repair in repairs:
        print(f"{repair['component']}: {repair.get('action', 'no_action')}")
    
    skill.cleanup_old_data()