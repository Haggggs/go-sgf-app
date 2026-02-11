# Skill Audit Skill - 完整文档

> 技能安全审核和质量评估工具

## 🎯 技能概述

这是一个专业的技能审核技能，为OpenClaw生态系统提供全面的技能安全检查、质量评估和合规性验证。确保所有新安装的技能都符合安全标准，保护系统安全。

## 🚀 快速开始

### 基本使用

```python
# 导入技能审核技能
from skills.skill_audit_skill import SkillAuditSkill

# 创建审核实例
audit_skill = SkillAuditSkill({
    "strict_mode": True,
    "check_security": True,
    "check_quality": True,
    "check_compliance": True
})

# 审核单个技能
result = audit_skill.audit_skill("skills/your-skill-name")

if result["success"]:
    print(f"技能评分: {result['overall_score']['score']}")
    print(f"技能评级: {result['overall_score']['grade']}")
    print(f"审核状态: {result['overall_score']['status']}")
else:
    print(f"审核失败: {result['error']}")
```

### 批量审核技能目录

```python
# 批量审核所有技能
result = audit_skill.audit_skills_directory("skills")

if result["success"]:
    print(f"总技能数: {result['total_skills']}")
    print(f"通过审核: {result['passed_skills']}")
    print(f"平均评分: {result['average_score']}")
    
    # 显示每个技能的审核结果
    for skill in result["skills_audit"]:
        skill_name = skill["skill_name"]
        score = skill["overall_score"]["score"]
        status = skill["overall_score"]["status"]
        print(f"{skill_name}: {score}分 ({status})")
```

## 📊 审核类别

### 1. 安全审核 (40% 权重)
- **敏感信息检测**: 自动检测API密钥、密码等敏感信息
- **文件权限检查**: 验证凭据文件权限设置
- **注入防护验证**: 检查是否存在注入防护规则
- **删除安全检查**: 验证删除操作的安全性

### 2. 质量审核 (30% 权重)
- **必需文件检查**: 验证 __init__.py、README.md、SKILL.md、requirements.txt
- **文件数量控制**: 检查文件数量是否合理
- **文档完整性**: 评估文档行数和内容质量
- **错误处理**: 检查异常处理机制

### 3. 合规性审核 (20% 权重)
- **元数据完整性**: 检查版本、作者、名称、描述等必需字段
- **安全通知**: 验证是否包含安全声明
- **许可证检查**: 确保包含适当的许可证信息

### 4. 依赖审核 (10% 权重)
- **依赖文件**: 检查 requirements.txt 是否存在
- **依赖内容**: 验证依赖项的完整性
- **依赖安全性**: 评估依赖项的安全风险

## 🔧 高级功能

### 自定义审核规则

```python
# 获取当前审核规则
rules = audit_skill.get_audit_rules()

# 自定义审核模式
audit_skill = SkillAuditSkill({
    "strict_mode": True,
    "check_security": True,
    "check_quality": False,  # 跳过质量检查
    "check_compliance": True,
    "max_file_size": 2*1024*1024  # 增加文件大小限制
})
```

### 详细审核报告

```python
result = audit_skill.audit_skill("skills/your-skill")

if result["success"]:
    # 查看安全问题
    security_issues = result["audit_results"]["security"]["issues"]
    for issue in security_issues:
        print(f"严重问题: {issue['description']}")
        print(f"位置: {issue['file']}")
        print(f"严重程度: {issue['severity']}")
    
    # 查看质量问题
    quality_warnings = result["audit_results"]["quality"]["warnings"]
    for warning in quality_warnings:
        print(f"质量警告: {warning['description']}")
```

### 批量审核工具

```python
# 审核所有技能并生成报告
directory_result = audit_skill.audit_skills_directory()

if directory_result["success"]:
    print(f"📊 技能目录审核报告:")
    print(f"总技能数: {directory_result['total_skills']}")
    print(f"通过审核: {directory_result['passed_skills']}")
    print(f"未通过: {directory_result['failed_skills']}")
    print(f"平均评分: {directory_result['average_score']}")
    
    # 生成详细报告
    for skill in directory_result["skills_audit"]:
        skill_name = skill["skill_name"]
        score = skill["overall_score"]["score"]
        grade = skill["overall_score"]["grade"]
        status = skill["overall_score"]["status"]
        
        print(f"\n🎯 {skill_name}:")
        print(f"   评分: {score}/100 ({grade})")
        print(f"   状态: {status}")
```

## 🎮 实际应用

### 示例1: 安装新技能前的审核

```python
def install_safely(skill_name: str):
    """安全安装技能"""
    audit_skill = SkillAuditSkill()
    
    # 审核技能
    result = audit_skill.audit_skill(f"skills/{skill_name}")
    
    if not result["success"]:
        print(f"❌ 审核失败: {result['error']}")
        return False
    
    # 检查评分
    score = result["overall_score"]["score"]
    grade = result["overall_score"]["grade"]
    
    if score < 60:
        print(f"❌ 技能评分过低 ({score}分, {grade})，拒绝安装")
        return False
    
    print(f"✅ 技能审核通过 ({score}分, {grade})")
    
    # 检查安全警告
    security_warnings = result["audit_results"]["security"]["warnings"]
    if security_warnings:
        print(f"⚠️ 发现 {len(security_warnings)} 个安全警告，请谨慎安装")
    
    # 继续安装...
    return True
```

### 示例2: 定期安全审计

```python
def regular_security_audit():
    """定期安全审计"""
    audit_skill = SkillAuditSkill({
        "strict_mode": True,
        "check_security": True,
        "check_quality": False,
        "check_compliance": False
    })
    
    result = audit_skill.audit_skills_directory()
    
    if result["success"]:
        critical_issues = 0
        for skill in result["skills_audit"]:
            if skill["success"]:
                security_issues = skill["audit_results"]["security"]["issues"]
                critical_issues += len([i for i in security_issues if i.get("severity") == "critical"])
        
        print(f"🔒 安全审计结果:")
        print(f"发现 {critical_issues} 个严重安全风险")
        
        if critical_issues > 0:
            print("⚠️ 建议立即修复安全风险")
        
        return critical_issues == 0
    
    return False
```

### 示例3: 技能质量评估

```python
def evaluate_skill_quality(skill_path: str):
    """评估技能质量"""
    audit_skill = SkillAuditSkill({
        "check_security": False,
        "check_quality": True,
        "check_compliance": True
    })
    
    result = audit_skill.audit_skill(skill_path)
    
    if result["success"]:
        quality_score = result["audit_results"]["quality"]["score"]
        compliance_score = result["audit_results"]["compliance"]["score"]
        
        print(f"📊 质量评估:")
        print(f"质量评分: {quality_score}")
        print(f"合规评分: {compliance_score}")
        
        return quality_score >= 70 and compliance_score >= 70
    
    return False
```

## 📋 评分标准

### 评分计算
- **总体评分**: 各类别得分的加权平均
- **权重分配**: 安全40%，质量30%，合规20%，依赖10%
- **评级标准**: 
  - A+ (90-100分): 优秀
  - A (80-89分): 良好
  - B (70-79分): 中等
  - C (60-69分): 及格
  - D/E (<60分): 不合格

### 重要扣分项
- **安全漏洞**: 每次-20分
- **安全警告**: 每次-5分
- **质量问题**: 每次-10分
- **合规问题**: 每次-15分
- **依赖问题**: 每次-20分

## 🛠️ 配置选项

| 参数 | 类型 | 默认值 | 描述 |
|------|------|--------|------|
| `strict_mode` | bool | False | 严格模式，增加扣分力度 |
| `check_dependencies` | bool | True | 检查依赖 |
| `check_security` | bool | True | 检查安全性 |
| `check_quality` | bool | True | 检查质量 |
| `check_compliance` | bool | True | 检查合规性 |
| `output_format` | str | "json" | 输出格式 |
| `max_file_size` | int | 1048576 | 最大文件大小(字节) |

## 🎊 技能特点

- ✅ **全面审核**: 覆盖安全、质量、合规、依赖四大维度
- ✅ **智能检测**: 自动识别敏感信息和安全风险
- ✅ **批量处理**: 支持技能目录批量审核
- ✅ **详细报告**: 提供完整的审核报告和建议
- ✅ **可配置**: 灵活的审核配置选项
- ✅ **评分系统**: 科学的评分和评级机制
- ✅ **向前兼容**: 支持现有技能架构
- ✅ **性能优化**: 高效的文件扫描和处理

## 📞 技术支持

如有问题，请查看：
- `README.md` - 详细文档
- `examples.py` - 使用示例
- `tests.py` - 测试套件
- `requirements.txt` - 依赖列表

---

**版本**: 1.0.0  
**作者**: OpenClaw AI Assistant  
**更新日期**: 2026-02-10  
**兼容性**: Python 3.7+  
**权限**: 只读文件访问