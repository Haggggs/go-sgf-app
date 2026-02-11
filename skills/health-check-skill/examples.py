#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
health-check-skill 使用示例
演示如何使用健康检查技能的各种功能

作者: VoiceBot
创建时间: 2026年2月11日
"""

import sys
import os
import time
import json
from pathlib import Path

# 添加技能目录到Python路径
sys.path.append(str(Path(__file__).parent.parent))

try:
    from skills.health_check_skill import HealthCheckSkill, HealthStatus
except ImportError:
    print("错误: 无法导入健康检查技能模块")
    sys.exit(1)

def demo_basic_health_checks():
    """演示基本健康检查功能"""
    print("=== 基本健康检查演示 ===")
    
    # 创建技能实例
    skill = HealthCheckSkill()
    
    # 系统健康检查
    print("\n🖥️  系统健康检查...")
    system_results = skill.check_system_health()
    for result in system_results:
        status_icon = {
            HealthStatus.HEALTHY: "✅",
            HealthStatus.WARNING: "⚠️",
            HealthStatus.CRITICAL: "❌",
            HealthStatus.UNKNOWN: "❓"
        }[result.status]
        print(f"   {status_icon} {result.component}: {result.message}")
    
    # 应用程序健康检查
    print("\n📱 应用程序健康检查...")
    app_results = skill.check_applications_health()
    for result in app_results:
        status_icon = {
            HealthStatus.HEALTHY: "✅",
            HealthStatus.WARNING: "⚠️", 
            HealthStatus.CRITICAL: "❌",
            HealthStatus.UNKNOWN: "❓"
        }[result.status]
        print(f"   {status_icon} {result.component}: {result.message}")
    
    # 技能健康检查
    print("\n🤖 技能健康检查...")
    skills_results = skill.check_skills_health()
    for result in skills_results:
        status_icon = {
            HealthStatus.HEALTHY: "✅",
            HealthStatus.WARNING: "⚠️",
            HealthStatus.CRITICAL: "❌", 
            HealthStatus.UNKNOWN: "❓"
        }[result.status]
        print(f"   {status_icon} {result.component}: {result.message}")
    
    return system_results, app_results, skills_results

def demo_health_report():
    """演示健康报告生成"""
    print("\n=== 健康报告生成演示 ===")
    
    skill = HealthCheckSkill()
    
    # 生成简要健康报告
    print("\n📊 生成简要健康报告...")
    brief_report = skill.generate_health_report(detailed=False)
    
    print(f"   整体状态: {brief_report['overall_status'].value}")
    print(f"   检查总数: {brief_report['summary']['total_checks']}")
    print(f"   健康检查: {brief_report['summary']['healthy']}")
    print(f"   警告检查: {brief_report['summary']['warning']}")
    print(f"   严重检查: {brief_report['summary']['critical']}")
    print(f"   健康比例: {brief_report['summary']['health_percentage']:.1f}%")
    
    # 生成详细健康报告
    print("\n📋 生成详细健康报告...")
    detailed_report = skill.generate_health_report(detailed=True)
    
    print("   🎯 系统组件状态:")
    for component_name, component_data in detailed_report['components'].items():
        status_icon = {
            'healthy': "✅",
            'warning': "⚠️",
            'critical': "❌",
            'unknown': "❓"
        }[component_data['status']]
        print(f"   {status_icon} {component_name}: {component_data['status']}")
    
    # 显示建议
    if 'recommendations' in detailed_report:
        print("\n   💡 建议措施:")
        for i, recommendation in enumerate(detailed_report['recommendations'], 1):
            print(f"   {i}. {recommendation}")
    
    return detailed_report

def demo_auto_repair():
    """演示自动修复功能"""
    print("\n=== 自动修复功能演示 ===")
    
    skill = HealthCheckSkill()
    
    # 获取所有检查结果
    system_results, app_results, skills_results = demo_basic_health_checks()
    all_results = system_results + app_results + skills_results
    
    # 显示需要修复的问题
    critical_issues = [r for r in all_results if r.status == HealthStatus.CRITICAL]
    warning_issues = [r for r in all_results if r.status == HealthStatus.WARNING]
    
    print(f"\n🔧 发现问题:")
    print(f"   严重问题: {len(critical_issues)}")
    print(f"   警告问题: {len(warning_issues)}")
    
    if critical_issues:
        print("\n   🚨 严重问题:")
        for issue in critical_issues:
            print(f"   ❌ {issue.component}: {issue.message}")
    
    # 执行自动修复
    if critical_issues or warning_issues:
        print("\n🛠️  执行自动修复...")
        repairs = skill.auto_repair_issues(all_results)
        
        for repair in repairs:
            status_icon = {
                'attempted': '🔄',
                'success': '✅',
                'failed': '❌',
                'skipped': '⏭️'
            }.get(repair.get('status', 'unknown'), '❓')
            
            print(f"   {status_icon} {repair.get('component', '未知')}: {repair.get('message', '无消息')}")
    else:
        print("\n✅ 没有发现需要修复的问题")

def demo_monitoring_status():
    """演示监控状态"""
    print("\n=== 监控状态演示 ===")
    
    skill = HealthCheckSkill()
    
    # 获取最新报告
    print("\n📈 获取最新健康报告...")
    latest_report = skill.get_latest_report()
    
    if 'error' not in latest_report:
        print(f"   报告生成时间: {latest_report.get('timestamp', '未知')}")
        print(f"   整体状态: {latest_report['overall_status'].value}")
        print(f"   健康检查: {latest_report['summary']['healthy']}/{latest_report['summary']['total_checks']}")
        
        # 显示各组件状态
        print("\n   🔍 各组件状态:")
        for component_name, component_data in latest_report['components'].items():
            status_icon = {
                'healthy': '✅',
                'warning': '⚠️', 
                'critical': '❌',
                'unknown': '❓'
            }[component_data['status']]
            print(f"   {status_icon} {component_name}: {component_data['status']}")
    else:
        print(f"   ❌ 无法获取报告: {latest_report['error']}")

def demo_configuration_management():
    """演示配置管理"""
    print("\n=== 配置管理演示 ===")
    
    skill = HealthCheckSkill()
    
    # 显示当前配置
    print("\n⚙️  当前配置:")
    config = skill.config
    print(f"   检查间隔: {config['general']['check_interval']} 秒")
    print(f"   自动修复: {'启用' if config['general']['auto_repair'] else '禁用'}")
    print(f"   日志级别: {config['general']['log_level']}")
    print(f"   数据保留: {config['general']['retention_days']} 天")
    
    # 显示告警阈值
    print("\n🚨 告警阈值:")
    thresholds = config['alert_thresholds']
    for key, value in thresholds.items():
        print(f"   {key}: {value}")
    
    # 显示组件配置
    print("\n🔧 组件配置:")
    for component_name, component_config in config['components'].items():
        print(f"   {component_name}: {'启用' if component_config['enabled'] else '禁用'}")
        if 'checks' in component_config:
            print(f"     检查项: {', '.join(component_config['checks'])}")

def demo_database_operations():
    """演示数据库操作"""
    print("\n=== 数据库操作演示 ===")
    
    skill = HealthCheckSkill()
    
    # 清理旧数据
    print("\n🧹 清理旧数据...")
    skill.cleanup_old_data()
    print("   ✅ 数据清理完成")
    
    # 关闭技能
    print("\n🔄 关闭健康检查技能...")
    skill.shutdown()
    print("   ✅ 技能已关闭")

def demo_advanced_usage():
    """演示高级用法"""
    print("\n=== 高级用法演示 ===")
    
    skill = HealthCheckSkill()
    
    # 自定义健康检查
    print("\n🔍 自定义系统健康检查...")
    
    # 执行多次检查观察趋势
    print("\n📊 执行5次健康检查，观察趋势...")
    for i in range(5):
        results = skill.check_system_health()
        
        # 计算平均CPU使用率
        cpu_results = [r for r in results if r.component == "CPU"]
        if cpu_results:
            cpu_percent = cpu_results[0].metrics.get('cpu_percent', 0)
            print(f"   第{i+1}次: CPU {cpu_percent:.1f}% - {cpu_results[0].status.value}")
        
        time.sleep(2)  # 等待2秒
    
    # 生成带历史数据的报告
    print("\n📈 生成带历史数据的详细报告...")
    historical_report = skill.generate_health_report(detailed=True)
    
    if 'historical_data' in historical_report:
        print(f"   历史记录数: {len(historical_report['historical_data'])}")
        
        # 显示最近的5条历史记录
        print("\n   📜 最近健康检查历史:")
        recent_history = historical_report['historical_data'][:5]
        for record in recent_history:
            print(f"   {record['timestamp'][:19]} - {record['component']}: {record['status']}")

def main():
    """主函数 - 运行所有演示"""
    print("🚀 Health-Check-Skill 使用演示")
    print("=" * 50)
    
    try:
        # 基本健康检查
        system_results, app_results, skills_results = demo_basic_health_checks()
        
        # 健康报告生成
        detailed_report = demo_health_report()
        
        # 自动修复功能
        demo_auto_repair()
        
        # 监控状态
        demo_monitoring_status()
        
        # 配置管理
        demo_configuration_management()
        
        # 数据库操作
        demo_database_operations()
        
        # 高级用法
        demo_advanced_usage()
        
        print("\n" + "=" * 50)
        print("✅ 所有演示完成!")
        print("\n🎯 功能总结:")
        print("   • 系统健康检查 (CPU/内存/磁盘/网络)")
        print("   • 应用程序状态监控")
        print("   • 技能系统健康检查")
        print("   • 详细健康报告生成")
        print("   • 自动问题修复")
        print("   • 实时监控和告警")
        print("   • 配置管理")
        print("   • 数据持久化")
        print("   • 历史数据分析")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  演示被用户中断")
    except Exception as e:
        print(f"\n\n❌ 演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()