"""
使用skill-audit技能审核newsapi技能
"""

import sys
from pathlib import Path

# 添加技能路径
sys.path.append(str(Path(__file__).parent / "skills" / "skill-audit-skill"))

try:
    from __init__ import SkillAuditSkill
    print("✅ Skill Audit 技能导入成功")
    
    # 创建审核实例
    audit_skill = SkillAuditSkill({
        "strict_mode": True,
        "check_security": True,
        "check_quality": True,
        "check_compliance": True
    })
    
    print("✅ Skill Audit 技能创建成功")
    
    # 审核newsapi技能
    newsapi_skill_path = "/Users/galthran2027/.openclaw/workspace/skills/newsapi-skill"
    
    print(f"\n🔍 开始审核 NewsAPI 技能...")
    print(f"📁 审核路径: {newsapi_skill_path}")
    print("=" * 60)
    
    audit_result = audit_skill.audit_skill(newsapi_skill_path)
    
    if audit_result["success"]:
        print(f"✅ 审核成功完成")
        print(f"🎯 技能名称: {audit_result['skill_name']}")
        print(f"📊 总体评分: {audit_result['overall_score']['score']}/100")
        print(f"🏆 技能评级: {audit_result['overall_score']['grade']}")
        print(f"📝 审核状态: {audit_result['overall_score']['status']}")
        print(f"⏱️ 审核耗时: {audit_result['audit_time']:.3f}秒")
        
        # 显示各分类审核结果
        print(f"\n📋 各分类审核结果:")
        for category, result in audit_result["audit_results"].items():
            if category != "dependencies":
                score = result.get("score", 0)
                passed = result.get("passed", False)
                status = "✅ 通过" if passed else "❌ 失败"
                print(f"   {category.upper()}: {score}/100 ({status})")
        
        # 显示安全问题
        security_results = audit_result["audit_results"].get("security", {})
        security_issues = security_results.get("issues", [])
        security_warnings = security_results.get("warnings", [])
        
        if security_issues:
            print(f"\n🚨 安全问题 ({len(security_issues)} 个):")
            for issue in security_issues:
                print(f"   ❌ {issue['description']} ({issue['file']})")
        
        if security_warnings:
            print(f"\n⚠️ 安全警告 ({len(security_warnings)} 个):")
            for warning in security_warnings:
                print(f"   ⚠️ {warning['description']}")
        
        # 显示质量问题
        quality_results = audit_result["audit_results"].get("quality", {})
        quality_warnings = quality_results.get("warnings", [])
        
        if quality_warnings:
            print(f"\n📐 质量问题 ({len(quality_warnings)} 个):")
            for warning in quality_warnings:
                print(f"   📐 {warning['description']}")
        
        # 显示合规性问题
        compliance_results = audit_result["audit_results"].get("compliance", {})
        compliance_warnings = compliance_results.get("warnings", [])
        
        if compliance_warnings:
            print(f"\n📋 合规性问题 ({len(compliance_warnings)} 个):")
            for warning in compliance_warnings:
                print(f"   📋 {warning['description']}")
        
        # 显示依赖问题
        dependency_results = audit_result["audit_results"].get("dependencies", {})
        dependency_warnings = dependency_results.get("warnings", [])
        
        if dependency_warnings:
            print(f"\n📦 依赖问题 ({len(dependency_warnings)} 个):")
            for warning in dependency_warnings:
                print(f"   📦 {warning['description']}")
        
        # 给出最终建议
        print(f"\n🎯 审核结论:")
        overall_score = audit_result['overall_score']['score']
        grade = audit_result['overall_score']['grade']
        
        if overall_score >= 90:
            print("🎉 技能质量优秀，建议通过审核！")
            print("📊 评分优秀，可以直接安装使用")
        elif overall_score >= 70:
            print("✅ 技能质量良好，建议通过审核！")
            print("📊 评分良好，建议稍作修改后使用")
        elif overall_score >= 60:
            print("⚠️ 技能质量中等，建议修复问题后通过")
            print("📊 评分及格，建议修复发现的问题")
        else:
            print("❌ 技能质量较差，建议拒绝安装")
            print("📊 评分过低，需要大幅改进")
        
        print(f"\n📝 详细审核报告已保存到相应文件")
        
    else:
        print(f"❌ 审核失败: {audit_result['error']}")
    
    print("\n" + "=" * 60)
    print("🎊 Skill Audit 审核完成")
    
    # 同时检查其他技能的审核状态
    print(f"\n🔍 审核所有已安装技能...")
    skills_audit_result = audit_skill.audit_skills_directory("skills")
    
    if skills_audit_result["success"]:
        print(f"📊 技能目录审核报告:")
        print(f"总技能数: {skills_audit_result['total_skills']}")
        print(f"通过审核: {skills_audit_result['passed_skills']}")
        print(f"未通过: {skills_audit_result['failed_skills']}")
        print(f"平均评分: {skills_audit_result['average_score']}")
        
        print(f"\n📋 各技能审核状态:")
        for skill in skills_audit_result["skills_audit"]:
            skill_name = skill["skill_name"]
            if skill["success"]:
                score = skill["overall_score"]["score"]
                grade = skill["overall_score"]["grade"]
                status = skill["overall_score"]["status"]
                print(f"   {skill_name}: {score}分 ({grade}, {status})")
            else:
                print(f"   {skill_name}: ❌ {skill['error']}")
    
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    print("💡 请确保技能文件存在且路径正确")
except Exception as e:
    print(f"❌ 执行失败: {str(e)}")
    import traceback
    traceback.print_exc()