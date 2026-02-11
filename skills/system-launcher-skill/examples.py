#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
system-launcher-skill 使用示例
演示如何使用系统启动器技能
"""

import sys
import os
import time
import threading
from pathlib import Path

# 添加技能目录到Python路径
sys.path.append(str(Path(__file__).parent.parent))

try:
    from skills.system_launcher_skill import SystemLauncherSkill
except ImportError:
    print("错误: 无法导入技能模块")
    sys.exit(1)

def demo_basic_usage():
    """演示基本使用"""
    print("=== 基本使用演示 ===")
    
    # 创建技能实例
    skill = SystemLauncherSkill()
    
    # 显示启动器状态
    print("\n📊 启动器状态...")
    status = skill.get_launcher_status()
    print(f"   状态: {status['status']}")
    print(f"   监控启用: {status['monitoring_enabled']}")
    print(f"   服务总数: {status['total_services']}")
    print(f"   运行中服务: {status['running_services']}")
    
    # 注册简单的HTTP服务
    print("\n📝 注册HTTP服务...")
    success = skill.register_service(
        "demo_web_server", 
        "python3 -m http.server 8000",
        working_dir="/Users/galthran2027/.openclaw/workspace",
        auto_start=False,  # 先不自启动
        restart_policy="always"
    )
    
    if success:
        print("✅ 服务注册成功")
        
        # 启动服务
        print("\n🚀 启动服务...")
        start_success = skill.start_service("demo_web_server")
        if start_success:
            print("✅ 服务启动成功")
            
            # 获取服务状态
            print("\n📊 获取服务状态...")
            service_status = skill.get_service_status("demo_web_server")
            print(f"   服务状态: {service_status['status']}")
            print(f"   进程ID: {service_status.get('pid', 'N/A')}")
            print(f"   运行中: {service_status.get('is_running', False)}")
            
            # 检查进程信息
            if service_status.get('is_running'):
                print(f"   CPU使用: {service_status.get('cpu_percent', 0):.1f}%")
                print(f"   内存使用: {service_status.get('memory_mb', 0):.1f}MB")
            
            # 等待一会儿
            print("\n⏳ 等待5秒...")
            time.sleep(5)
            
            # 停止服务
            print("\n🛑 停止服务...")
            stop_success = skill.stop_service("demo_web_server")
            if stop_success:
                print("✅ 服务停止成功")
                
                # 最终状态
                final_status = skill.get_service_status("demo_web_server")
                print(f"   最终状态: {final_status['status']}")
        
        else:
            print("❌ 服务启动失败")
    else:
        print("❌ 服务注册失败")

def demo_service_monitoring():
    """演示服务监控"""
    print("\n=== 服务监控演示 ===")
    
    skill = SystemLauncherSkill()
    
    # 注册一个长时间运行的服务（模拟）
    print("\n📝 注册监控服务...")
    success = skill.register_service(
        "monitor_test",
        "sleep 30",  # 30秒后自动结束
        auto_start=True,
        restart_policy="on-failure"
    )
    
    if success:
        print("✅ 监控服务注册成功")
        
        # 启动服务
        skill.start_service("monitor_test")
        
        # 监控服务状态变化
        print("\n🔍 监控服务状态变化...")
        start_time = time.time()
        max_wait = 35  # 最多等待35秒
        
        while time.time() - start_time < max_wait:
            status = skill.get_service_status("monitor_test")
            print(f"   {time.strftime('%H:%M:%S')} - {status['status']}")
            
            if status['status'] == 'stopped':
                print("   ✅ 服务正常停止")
                break
            
            if status['status'] == 'crashed':
                print("   ❌ 服务意外崩溃")
                break
            
            time.sleep(2)  # 每2秒检查一次
        
        # 获取重启信息
        final_status = skill.get_service_status("monitor_test")
        print(f"\n📊 最终服务状态:")
        print(f"   状态: {final_status['status']}")
        print(f"   重启次数: {final_status.get('restart_attempts', 0)}")
        print(f"   崩溃次数: {final_status.get('crash_count', 0)}")

def demo_multiple_services():
    """演示多服务管理"""
    print("\n=== 多服务管理演示 ===")
    
    skill = SystemLauncherSkill()
    
    # 注册多个服务
    services_config = [
        ("web_server", "python3 -m http.server 8080", "/Users/galthran2027/.openclaw/workspace", "always"),
        ("api_server", "python3 -m http.server 8081", "/Users/galthran2027/.openclaw/workspace", "always"),
        ("test_worker", "sleep 10", "/tmp", "on-failure")
    ]
    
    print("\n📝 注册多个服务...")
    registered_services = []
    for service_name, command, working_dir, restart_policy in services_config:
        success = skill.register_service(
            service_name, command, working_dir,
            auto_start=False, restart_policy=restart_policy
        )
        if success:
            registered_services.append(service_name)
            print(f"   ✅ {service_name} 注册成功")
        else:
            print(f"   ❌ {service_name} 注册失败")
    
    # 批量启动服务
    if registered_services:
        print(f"\n🚀 启动 {len(registered_services)} 个服务...")
        for service_name in registered_services:
            success = skill.start_service(service_name)
            if success:
                print(f"   ✅ {service_name} 启动成功")
            else:
                print(f"   ❌ {service_name} 启动失败")
        
        # 列出所有服务
        print(f"\n📊 列出所有服务...")
        all_services = skill.list_services()
        print(f"   总计: {len(all_services)} 个服务")
        for service in all_services:
            print(f"   - {service['name']}: {service['status']} "
                  f"({'运行中' if service.get('is_running') else '已停止'})")
        
        # 批量重启服务
        print(f"\n🔄 批量重启服务...")
        for service_name in registered_services:
            success = skill.restart_service(service_name)
            if success:
                print(f"   ✅ {service_name} 重启成功")
            else:
                print(f"   ❌ {service_name} 重启失败")
        
        # 停止所有服务
        print(f"\n🛑 停止所有服务...")
        for service_name in registered_services:
            success = skill.stop_service(service_name)
            if success:
                print(f"   ✅ {service_name} 停止成功")
            else:
                print(f"   ❌ {service_name} 停止失败")

def demo_service_logs():
    """演示服务日志功能"""
    print("\n=== 服务日志演示 ===")
    
    skill = SystemLauncherSkill()
    
    # 注册一个会输出日志的服务
    print("\n📝 注册日志服务...")
    success = skill.register_service(
        "log_test",
        "echo '服务启动于 $(date)' && echo '正在处理请求...' && echo '服务完成处理'",
        auto_start=False,
        restart_policy="always"
    )
    
    if success:
        print("✅ 日志服务注册成功")
        
        # 启动服务
        skill.start_service("log_test")
        
        # 等待服务完成
        time.sleep(2)
        
        # 获取服务日志
        print("\n📜 获取服务日志...")
        logs = skill.get_service_logs("log_test", 20)
        print("   服务日志:")
        for i, log in enumerate(logs, 1):
            print(f"   {i}. {log}")
        
        # 停止服务
        skill.stop_service("log_test")

def demo_error_handling():
    """演示错误处理"""
    print("\n=== 错误处理演示 ===")
    
    skill = SystemLauncherSkill()
    
    # 测试不存在的服务
    print("\n❌ 测试不存在的服务...")
    status = skill.get_service_status("nonexistent_service")
    if "error" in status:
        print(f"   错误处理: {status['error']}")
    
    # 测试无效命令
    print("\n❌ 测试无效命令...")
    success = skill.register_service(
        "invalid_command",
        "invalid_command_not_exist",
        auto_start=False
    )
    print(f"   注册结果: {success}")
    
    # 测试权限问题
    print("\n❌ 测试权限问题...")
    success = skill.register_service(
        "root_command",
        "sudo echo 'test'",
        auto_start=False
    )
    print(f"   注册结果: {success}")
    
    # 测试超时停止
    print("\n❌ 测试超时停止...")
    skill.config["general"]["service_timeout_seconds"] = 2
    
    success = skill.register_service(
        "timeout_test",
        "sleep 10",  # 服务会运行10秒
        auto_start=False
    )
    
    if success:
        skill.start_service("timeout_test")
        print("   服务已启动，等待2秒...")
        time.sleep(3)  # 等待超过超时时间
        
        status = skill.get_service_status("timeout_test")
        print(f"   服务状态: {status['status']}")

def demo_system_monitoring():
    """演示系统监控"""
    print("\n=== 系统监控演示 ===")
    
    skill = SystemLauncherSkill()
    
    # 启动一个资源消耗较大的服务
    print("\n📝 启动资源监控服务...")
    success = skill.register_service(
        "resource_test",
        "python3 -c \"import time; import random; time.sleep(30)\"",
        auto_start=False
    )
    
    if success:
        skill.start_service("resource_test")
        
        # 监控资源使用
        print("\n🔍 监控系统资源...")
        for i in range(5):  # 监控5次
            status = skill.get_service_status("resource_test")
            if status.get('is_running'):
                print(f"   循环 {i+1}:")
                print(f"     CPU: {status.get('cpu_percent', 0):.1f}%")
                print(f"     内存: {status.get('memory_mb', 0):.1f}MB")
                
                # 检查系统资源
                launcher_status = skill.get_launcher_status()
                print(f"     系统状态: {launcher_status['system_status']}")
            else:
                print(f"   循环 {i+1}: 服务已停止")
                break
            
            time.sleep(2)  # 每2秒检查一次
        
        # 停止服务
        skill.stop_service("resource_test")

def demo_auto_restart():
    """演示自动重启功能"""
    print("\n=== 自动重启演示 ===")
    
    skill = SystemLauncherSkill()
    
    # 启用自动重启
    skill.config["general"]["auto_restart_enabled"] = True
    skill.config["general"]["max_restart_attempts"] = 3
    skill.config["general"]["restart_delay_seconds"] = 2
    
    # 注册会快速崩溃的服务
    print("\n📝 注册自动重启测试服务...")
    success = skill.register_service(
        "crash_test",
        "python3 -c \"import time; time.sleep(1); print('崩溃前'); exit(1)\"",
        auto_start=True,
        restart_policy="always"
    )
    
    if success:
        print("✅ 自动重启测试服务注册成功")
        
        # 监控重启过程
        print("\n🔍 监控重启过程...")
        start_time = time.time()
        max_wait = 20  # 最多等待20秒
        
        restart_count = 0
        while time.time() - start_time < max_wait:
            status = skill.get_service_status("crash_test")
            print(f"   {time.strftime('%H:%M:%S')} - {status['status']} "
                  f"(重启次数: {status.get('restart_attempts', 0)})")
            
            if status['status'] == 'stopped' and status.get('restart_attempts', 0) >= 3:
                print("   ✅ 已达到最大重启次数，服务停止")
                break
            
            time.sleep(1)  # 每秒检查一次
        
        # 最终统计
        final_status = skill.get_service_status("crash_test")
        print(f"\n📊 重启统计:")
        print(f"   最终状态: {final_status['status']}")
        print(f"   重启次数: {final_status.get('restart_attempts', 0)}")
        print(f"   崩溃次数: {final_status.get('crash_count', 0)}")

def main():
    """主演示函数"""
    print("🚀 system-launcher-skill 演示")
    print("=" * 50)
    
    try:
        # 基本使用演示
        demo_basic_usage()
        
        # 服务监控演示
        demo_service_monitoring()
        
        # 多服务管理演示
        demo_multiple_services()
        
        # 服务日志演示
        demo_service_logs()
        
        # 错误处理演示
        demo_error_handling()
        
        # 系统监控演示
        demo_system_monitoring()
        
        # 自动重启演示
        demo_auto_restart()
        
        print("\n🎉 所有演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()