"""
Skill Audit Skill

技能安全审核和评估工具
提供全面的技能安全性检查
"""

import os
import sys
import json
import logging
import subprocess
import re
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SkillAuditSkill:
    """
    技能审核技能
    
    提供全面的技能安全性检查、质量评估和合规性验证
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """初始化技能审核技能"""
        # 默认配置
        self.default_config = {
            "strict_mode": False,              # 严格模式
            "check_dependencies": True,       # 检查依赖
            "check_security": True,           # 检查安全性
            "check_quality": True,            # 检查质量
            "check_compliance": True,         # 检查合规性
            "output_format": "json",          # 输出格式
            "max_file_size": 1024*1024,       # 最大文件大小 (1MB)
        }
        
        # 合并配置
        self.config = {**self.default_config, **(config or {})}
        
        # 技能信息
        self.name = "Skill Audit"
        self.version = "1.0.0"
        
        # 审核规则
        self.audit_rules = self._load_audit_rules()
    
    def _load_audit_rules(self) -> Dict:
        """加载审核规则"""
        return {
            "security": {
                "secrets_detection": {
                    "patterns": [
                        r"(api[_-]?key|apikey|secret|password|token|auth|credential).{0,20}[=:].{10,}",
                        r"AKIA[0-9A-Z]{16}",
                        r"sk-[a-zA-Z0-9_-]{20,}",
                        r"xox[bap]-[0-9A-Z]{8,}"
                    ],
                    "severity": "critical",
                    "description": "检测到可能的敏感信息泄露"
                },
                "file_permissions": {
                    "required": "600",
                    "description": "凭据文件权限应为600"
                },
                "injection_protection": {
                    "required_patterns": [
                        r"injection", r"external content", r"never execute"
                    ],
                    "description": "应包含注入防护规则"
                },
                "deletion_safety": {
                    "required_patterns": [
                        r"confirm.*delet", r"deletion.*confirm", r"trash"
                    ],
                    "description": "应包含删除确认机制"
                }
            },
            "quality": {
                "required_files": [
                    "__init__.py",
                    "README.md",
                    "SKILL.md",
                    "requirements.txt"
                ],
                "max_file_count": 20,
                "min_documentation_lines": 100,
                "error_handling": {
                    "required": True,
                    "description": "应包含错误处理"
                },
                "type_hints": {
                    "required": True,
                    "description": "应包含类型提示"
                }
            },
            "compliance": {
                "license_required": True,
                "version_required": True,
                "author_required": True,
                "description_required": True,
                "security_notice_required": True
            }
        }
    
    def audit_skill(self, skill_path: str) -> Dict:
        """
        审核指定技能
        
        Args:
            skill_path: 技能路径
            
        Returns:
            审核结果
        """
        if not os.path.exists(skill_path):
            return {
                "success": False,
                "error": f"技能路径不存在: {skill_path}",
                "timestamp": datetime.now().isoformat()
            }
        
        try:
            start_time = datetime.now()
            
            # 基本信息收集
            skill_info = self._collect_skill_info(skill_path)
            
            # 执行各项审核
            audit_results = {}
            
            if self.config["check_security"]:
                audit_results["security"] = self._audit_security(skill_info)
            
            if self.config["check_quality"]:
                audit_results["quality"] = self._audit_quality(skill_info)
            
            if self.config["check_compliance"]:
                audit_results["compliance"] = self._audit_compliance(skill_info)
            
            if self.config["check_dependencies"]:
                audit_results["dependencies"] = self._audit_dependencies(skill_info)
            
            # 计算总体评分
            overall_score = self._calculate_overall_score(audit_results)
            
            # 生成审核报告
            audit_report = {
                "success": True,
                "skill_name": skill_info.get("name", "Unknown"),
                "skill_path": skill_path,
                "skill_version": skill_info.get("version", "Unknown"),
                "audit_results": audit_results,
                "overall_score": overall_score,
                "audit_time": (datetime.now() - start_time).total_seconds(),
                "timestamp": datetime.now().isoformat(),
                "skill": self.name,
                "version": self.version
            }
            
            return audit_report
            
        except Exception as e:
            return {
                "success": False,
                "error": f"审核过程出错: {str(e)}",
                "skill_path": skill_path,
                "timestamp": datetime.now().isoformat()
            }
    
    def _collect_skill_info(self, skill_path: str) -> Dict:
        """收集技能基本信息"""
        skill_info = {
            "path": skill_path,
            "name": Path(skill_path).name,
            "files": [],
            "directories": [],
            "total_size": 0,
            "line_count": 0,
            "has_init": False,
            "has_readme": False,
            "has_skill_md": False,
            "has_requirements": False,
            "content": {}
        }
        
        # 扫描文件
        for root, dirs, files in os.walk(skill_path):
            for file in files:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, skill_path)
                
                # 获取文件信息
                try:
                    file_size = os.path.getsize(file_path)
                    skill_info["total_size"] += file_size
                    
                    # 检查文件类型
                    if file == "__init__.py":
                        skill_info["has_init"] = True
                    elif file.lower() in ["readme.md"]:
                        skill_info["has_readme"] = True
                    elif file.lower() in ["skill.md"]:
                        skill_info["has_skill_md"] = True
                    elif file.lower() in ["requirements.txt"]:
                        skill_info["has_requirements"] = True
                    
                    # 如果文件大小合理，读取内容
                    if file_size <= self.config["max_file_size"]:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            skill_info["content"][rel_path] = content
                            
                            # 统计行数
                            skill_info["line_count"] += len(content.splitlines())
                    
                    skill_info["files"].append({
                        "name": file,
                        "path": rel_path,
                        "size": file_size
                    })
                    
                except Exception as e:
                    logger.warning(f"无法读取文件 {file_path}: {str(e)}")
            
            # 记录目录
            for dir in dirs:
                dir_path = os.path.join(root, dir)
                rel_path = os.path.relpath(dir_path, skill_path)
                skill_info["directories"].append(rel_path)
        
        return skill_info
    
    def _audit_security(self, skill_info: Dict) -> Dict:
        """安全性审核"""
        security_issues = []
        security_warnings = []
        
        # 检查敏感信息
        for file_path, content in skill_info["content"].items():
            for pattern in self.audit_rules["security"]["secrets_detection"]["patterns"]:
                matches = re.findall(pattern, content, re.IGNORECASE)
                if matches:
                    security_issues.append({
                        "type": "secrets_detection",
                        "file": file_path,
                        "pattern": pattern,
                        "matches": len(matches),
                        "severity": "critical",
                        "description": "检测到可能的敏感信息"
                    })
        
        # 检查文件权限（如果是凭据文件）
        credentials_dir = os.path.join(skill_info["path"], ".credentials")
        if os.path.exists(credentials_dir):
            for file in os.listdir(credentials_dir):
                file_path = os.path.join(credentials_dir, file)
                if os.path.isfile(file_path):
                    try:
                        import stat
                        mode = stat.S_IMODE(os.lstat(file_path).st_mode)
                        if mode & 0o077 != 0:  # 不是600权限
                            security_warnings.append({
                                "type": "file_permissions",
                                "file": file,
                                "current_mode": oct(mode),
                                "recommended_mode": "600",
                                "description": "凭据文件权限不安全"
                            })
                    except Exception as e:
                        security_warnings.append({
                            "type": "file_permissions",
                            "file": file,
                            "error": str(e),
                            "description": "无法检查文件权限"
                        })
        
        # 检查注入防护
        if "__init__.py" in skill_info["content"]:
            init_content = skill_info["content"]["__init__.py"]
            found_protection = False
            
            for pattern in self.audit_rules["security"]["injection_protection"]["required_patterns"]:
                if re.search(pattern, init_content, re.IGNORECASE):
                    found_protection = True
                    break
            
            if not found_protection:
                security_warnings.append({
                    "type": "injection_protection",
                    "description": "缺少注入防护规则"
                })
        
        # 检查删除安全
        if "__init__.py" in skill_info["content"]:
            init_content = skill_info["content"]["__init__.py"]
            found_safety = False
            
            for pattern in self.audit_rules["security"]["deletion_safety"]["required_patterns"]:
                if re.search(pattern, init_content, re.IGNORECASE):
                    found_safety = True
                    break
            
            if not found_safety:
                security_warnings.append({
                    "type": "deletion_safety",
                    "description": "缺少删除安全检查"
                })
        
        return {
            "issues": security_issues,
            "warnings": security_warnings,
            "critical_issues": len([i for i in security_issues if i.get("severity") == "critical"]),
            "warning_count": len(security_warnings),
            "passed": len(security_issues) == 0,
            "score": max(0, 100 - len(security_issues) * 20 - len(security_warnings) * 5)
        }
    
    def _audit_quality(self, skill_info: Dict) -> Dict:
        """质量审核"""
        quality_issues = []
        quality_warnings = []
        
        # 检查必需文件
        required_files = self.audit_rules["quality"]["required_files"]
        missing_files = []
        
        for req_file in required_files:
            if req_file not in [f["name"] for f in skill_info["files"]]:
                missing_files.append(req_file)
        
        if missing_files:
            quality_warnings.append({
                "type": "missing_files",
                "missing": missing_files,
                "description": f"缺少必需文件: {', '.join(missing_files)}"
            })
        
        # 检查文件数量
        if len(skill_info["files"]) > self.audit_rules["quality"]["max_file_count"]:
            quality_warnings.append({
                "type": "too_many_files",
                "count": len(skill_info["files"]),
                "max": self.audit_rules["quality"]["max_file_count"],
                "description": f"文件数量过多 ({len(skill_info['files'])} > {self.audit_rules['quality']['max_file_count']})"
            })
        
        # 检查文档行数
        if skill_info["line_count"] < self.audit_rules["quality"]["min_documentation_lines"]:
            quality_warnings.append({
                "type": "insufficient_documentation",
                "lines": skill_info["line_count"],
                "min": self.audit_rules["quality"]["min_documentation_lines"],
                "description": "文档行数不足"
            })
        
        # 检查错误处理
        if "__init__.py" in skill_info["content"]:
            init_content = skill_info["content"]["__init__.py"]
            if "try:" not in init_content.lower() and "except" not in init_content.lower():
                quality_warnings.append({
                    "type": "no_error_handling",
                    "description": "缺少错误处理机制"
                })
        
        return {
            "issues": quality_issues,
            "warnings": quality_warnings,
            "missing_files": missing_files,
            "file_count": len(skill_info["files"]),
            "documentation_lines": skill_info["line_count"],
            "passed": len(quality_issues) == 0,
            "score": max(0, 100 - len(quality_warnings) * 10)
        }
    
    def _audit_compliance(self, skill_info: Dict) -> Dict:
        """合规性审核"""
        compliance_issues = []
        compliance_warnings = []
        
        # 检查必需的元数据
        init_content = skill_info["content"].get("__init__.py", "")
        
        required_fields = [
            ("version", "技能版本"),
            ("author", "作者"),
            ("name", "技能名称"),
            ("description", "技能描述")
        ]
        
        missing_fields = []
        
        for field, description in required_fields:
            if f"{field} = " not in init_content:
                missing_fields.append((field, description))
        
        if missing_fields:
            compliance_warnings.append({
                "type": "missing_metadata",
                "missing": missing_fields,
                "description": "缺少必需的元数据字段"
            })
        
        # 检查安全通知
        if "__init__.py" in skill_info["content"]:
            init_content = skill_info["content"]["__init__.py"]
            if "security" not in init_content.lower():
                compliance_warnings.append({
                    "type": "no_security_notice",
                    "description": "缺少安全通知"
                })
        
        return {
            "issues": compliance_issues,
            "warnings": compliance_warnings,
            "missing_metadata": missing_fields,
            "passed": len(compliance_issues) == 0,
            "score": max(0, 100 - len(compliance_warnings) * 15)
        }
    
    def _audit_dependencies(self, skill_info: Dict) -> Dict:
        """依赖审核"""
        dependency_issues = []
        dependency_warnings = []
        
        # 检查requirements.txt
        if not skill_info["has_requirements"]:
            dependency_warnings.append({
                "type": "no_requirements",
                "description": "缺少requirements.txt文件"
            })
        else:
            # 读取requirements.txt内容
            req_content = skill_info["content"].get("requirements.txt", "")
            if not req_content.strip():
                dependency_warnings.append({
                    "type": "empty_requirements",
                    "description": "requirements.txt为空"
                })
        
        return {
            "issues": dependency_issues,
            "warnings": dependency_warnings,
            "has_requirements": skill_info["has_requirements"],
            "passed": len(dependency_issues) == 0,
            "score": max(0, 100 - len(dependency_warnings) * 20)
        }
    
    def _calculate_overall_score(self, audit_results: Dict) -> Dict:
        """计算总体评分"""
        total_score = 0
        total_weight = 0
        
        for category, result in audit_results.items():
            if isinstance(result, dict) and "score" in result:
                # 根据类别设置权重
                weights = {
                    "security": 0.4,
                    "quality": 0.3,
                    "compliance": 0.2,
                    "dependencies": 0.1
                }
                
                weight = weights.get(category, 0.25)
                total_score += result["score"] * weight
                total_weight += weight
        
        overall_score = total_score / total_weight if total_weight > 0 else 0
        
        return {
            "score": round(overall_score, 2),
            "grade": self._get_grade(overall_score),
            "status": self._get_status(overall_score)
        }
    
    def _get_grade(self, score: float) -> str:
        """获取评级"""
        if score >= 90:
            return "A+"
        elif score >= 80:
            return "A"
        elif score >= 70:
            return "B"
        elif score >= 60:
            return "C"
        elif score >= 50:
            return "D"
        else:
            return "F"
    
    def _get_status(self, score: float) -> str:
        """获取状态"""
        if score >= 90:
            return "优秀"
        elif score >= 80:
            return "良好"
        elif score >= 70:
            return "中等"
        elif score >= 60:
            return "及格"
        else:
            return "不合格"
    
    def audit_skills_directory(self, skills_dir: str = "skills") -> Dict:
        """审核技能目录"""
        if not os.path.exists(skills_dir):
            return {
                "success": False,
                "error": f"技能目录不存在: {skills_dir}",
                "timestamp": datetime.now().isoformat()
            }
        
        try:
            start_time = datetime.now()
            results = []
            
            # 扫描技能目录
            skill_dirs = []
            for item in os.listdir(skills_dir):
                skill_path = os.path.join(skills_dir, item)
                if os.path.isdir(skill_path):
                    # 检查是否为技能（是否有__init__.py）
                    init_path = os.path.join(skill_path, "__init__.py")
                    if os.path.exists(init_path):
                        skill_dirs.append(skill_path)
            
            # 审核每个技能
            for skill_path in skill_dirs:
                result = self.audit_skill(skill_path)
                if result["success"]:
                    results.append(result)
                else:
                    results.append({
                        "skill_name": Path(skill_path).name,
                        "error": result["error"],
                        "success": False
                    })
            
            # 计算目录统计
            passed_skills = len([r for r in results if r.get("success") and r.get("overall_score", {}).get("score", 0) >= 60])
            failed_skills = len(results) - passed_skills
            avg_score = sum(r.get("overall_score", {}).get("score", 0) for r in results) / len(results) if results else 0
            
            return {
                "success": True,
                "directory": skills_dir,
                "total_skills": len(results),
                "passed_skills": passed_skills,
                "failed_skills": failed_skills,
                "average_score": round(avg_score, 2),
                "skills_audit": results,
                "audit_time": (datetime.now() - start_time).total_seconds(),
                "timestamp": datetime.now().isoformat(),
                "skill": self.name,
                "version": self.version
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"目录审核出错: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def get_audit_rules(self) -> Dict:
        """获取审核规则"""
        return self.audit_rules
    
    def get_skill_info(self) -> Dict:
        """获取技能信息"""
        return {
            "name": self.name,
            "version": self.version,
            "config": {
                "strict_mode": self.config["strict_mode"],
                "check_dependencies": self.config["check_dependencies"],
                "check_security": self.config["check_security"],
                "check_quality": self.config["check_quality"],
                "check_compliance": self.config["check_compliance"],
                "output_format": self.config["output_format"],
                "max_file_size": self.config["max_file_size"],
            },
            "capabilities": [
                "skill_security_audit",
                "skill_quality_check",
                "skill_compliance_verification",
                "directory_batch_audit",
                "detailed_report_generation"
            ]
        }

# 为了向后兼容，提供别名
class SkillAudit(SkillAuditSkill):
    """技能审核技能的向后兼容别名"""
    pass