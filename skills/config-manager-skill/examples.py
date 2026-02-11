#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
config-manager-skill 使用示例
演示如何使用配置管理技能
"""

import sys
import os
from pathlib import Path
import json
import tempfile

# 添加技能目录到Python路径
sys.path.append(str(Path(__file__).parent.parent))

try:
    from skills.config_manager_skill import ConfigManagerSkill
except ImportError:
    print("错误: 无法导入技能模块")
    sys.exit(1)

def demo_basic_usage():
    """演示基本使用"""
    print("=== 基本使用演示 ===")
    
    # 创建技能实例
    skill = ConfigManagerSkill()
    
    # 显示技能状态
    print("\n📊 配置管理技能状态...")
    status = skill.get_config_status()
    print(f"   状态: {status.get('status', 'unknown')}")
    print(f"   配置文件数: {status.get('total_configs', 0)}")
    print(f"   备份数: {status.get('total_backups', 0)}")
    
    # 健康检查
    print("\n🔍 健康检查...")
    health = skill.health_check()
    print(f"   健康状态: {health['status']}")
    
    # 检查检查项
    for check_name, check_result in health.get('checks', {}).items():
        status_text = check_result.get('status', 'unknown')
        print(f"   {check_name}: {status_text}")

def demo_config_management():
    """演示配置管理"""
    print("\n=== 配置管理演示 ===")
    
    skill = ConfigManagerSkill()
    
    # 创建临时配置文件用于演示
    temp_config = {
        "smtp_server": "smtp.gmail.com",
        "smtp_port": 587,
        "sender_email": "test@example.com",
        "sender_password": "test_password",
        "use_tls": True,
        "timeout": 30
    }
    
    # 创建临时配置文件
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(temp_config, f, indent=2)
        temp_config_path = f.name
    
    try:
        print(f"\n📄 创建临时配置文件: {temp_config_path}")
        
        # 注册配置文件
        print("\n📝 注册配置文件...")
        success = skill.register_config("demo_smtp_config", temp_config_path)
        if success:
            print("✅ 配置文件注册成功")
            
            # 获取配置状态
            print("\n📊 获取配置状态...")
            config_status = skill.get_config_status("demo_smtp_config")
            print(f"   配置名称: {config_status['name']}")
            print(f"   文件路径: {config_status['path']}")
            print(f"   文件类型: {config_status['type']}")
            print(f"   大小: {config_status['size']} 字节")
            
            # 验证配置文件
            print("\n✅ 验证配置文件...")
            is_valid = skill.validate_config_file(temp_config_path)
            print(f"   验证结果: {'通过' if is_valid else '失败'}")
            
        else:
            print("❌ 配置文件注册失败")
    
    finally:
        # 清理临时文件
        if os.path.exists(temp_config_path):
            os.unlink(temp_config_path)

def demo_backup_management():
    """演示备份管理"""
    print("\n=== 备份管理演示 ===")
    
    skill = ConfigManagerSkill()
    
    # 创建临时配置文件
    temp_config = {
        "database": {
            "host": "localhost",
            "port": 5432,
            "username": "admin",
            "password": "secure_password",
            "database": "myapp"
        },
        "api": {
            "base_url": "https://api.example.com",
            "timeout": 30,
            "retries": 3
        }
    }
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(temp_config, f, indent=2)
        temp_config_path = f.name
    
    try:
        # 注册配置文件
        skill.register_config("demo_database_config", temp_config_path)
        
        print("\n💾 备份管理演示...")
        
        # 备份配置文件
        print("\n🔄 备份配置文件...")
        backup_success = skill.backup_config("demo_database_config", "demo_backup_v1")
        if backup_success:
            print("✅ 配置文件备份成功")
            
            # 查看备份列表
            backups = [b["name"] for b in skill.config_index["backups"] 
                      if b["config_name"] == "demo_database_config"]
            print(f"   可用备份: {backups}")
            
            # 恢复配置文件
            if backups:
                print(f"\n🔄 恢复配置文件...")
                restore_success = skill.restore_config("demo_database_config", backups[-1])
                print(f"   恢复结果: {'成功' if restore_success else '失败'}")
        
        # 自动备份演示
        print(f"\n🔄 自动备份演示...")
        auto_backup_count = skill.auto_backup_all()
        print(f"   自动备份完成: {auto_backup_count} 个配置文件")
    
    finally:
        # 清理临时文件
        if os.path.exists(temp_config_path):
            os.unlink(temp_config_path)

def demo_template_management():
    """演示模板管理"""
    print("\n=== 模板管理演示 ===")
    
    skill = ConfigManagerSkill()
    
    # 创建SMTP配置模板
    smtp_schema = {
        "type": {
            "smtp_server": "str",
            "smtp_port": "int", 
            "smtp_username": "str",
            "smtp_password": "str",
            "use_ssl": "bool",
            "timeout": "int"
        },
        "required": ["smtp_server", "smtp_port", "smtp_username", "smtp_password"],
        "description": "SMTP服务器配置模板",
        "example": {
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "smtp_username": "user@gmail.com", 
            "smtp_password": "password",
            "use_ssl": True,
            "timeout": 30
        }
    }
    
    print("\n📝 创建配置模板...")
    template_success = skill.create_config_template("smtp_template", smtp_schema)
    if template_success:
        print("✅ SMTP模板创建成功")
        
        # 显示模板列表
        templates = skill.config_index.get("templates", [])
        print(f"   可用模板: {[t['name'] for t in templates]}")
    
    # 创建API配置模板
    api_schema = {
        "type": {
            "base_url": "str",
            "api_key": "str",
            "timeout": "int",
            "retries": "int",
            "headers": "dict"
        },
        "required": ["base_url", "api_key"],
        "description": "API客户端配置模板",
        "example": {
            "base_url": "https://api.example.com",
            "api_key": "your_api_key_here",
            "timeout": 30,
            "retries": 3,
            "headers": {
                "Content-Type": "application/json",
                "Authorization": "Bearer token"
            }
        }
    }
    
    print("\n📝 创建API配置模板...")
    template_success = skill.create_config_template("api_template", api_schema)
    if template_success:
        print("✅ API模板创建成功")

def demo_import_export():
    """演示导入导出"""
    print("\n=== 导入导出演示 ===")
    
    skill = ConfigManagerSkill()
    
    # 创建临时配置文件用于导出
    temp_config = {
        "app_name": "MyApp",
        "version": "1.0.0",
        "debug": False,
        "features": ["user_auth", "data_export", "notifications"],
        "settings": {
            "theme": "dark",
            "language": "zh-CN",
            "notifications": True
        }
    }
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(temp_config, f, indent=2)
        temp_config_path = f.name
    
    try:
        # 注册配置文件
        skill.register_config("demo_app_config", temp_config_path)
        
        print("\n📤 导出演示...")
        
        # 导出配置
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            export_path = f.name
        
        export_success = skill.export_config("demo_app_config", export_path, include_backups=True)
        if export_success:
            print(f"✅ 配置文件导出成功: {export_path}")
            
            # 显示导出内容
            with open(export_path, 'r', encoding='utf-8') as f:
                export_data = json.load(f)
            print(f"   导出数据包含: {list(export_data.keys())}")
        
        print("\n📥 导入演示...")
        
        # 创建导入文件副本
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            import_path = f.name
            shutil.copy2(temp_config_path, import_path)
        
        # 修改导入文件
        modified_config = {
            "app_name": "MyApp Modified",
            "version": "1.1.0",
            "debug": True,
            "features": ["user_auth", "data_export"],
            "settings": {
                "theme": "light",
                "language": "en-US",
                "notifications": False
            }
        }
        
        with open(import_path, 'w', encoding='utf-8') as f:
            json.dump(modified_config, f, indent=2)
        
        # 导入配置
        import_success = skill.import_config(import_path, replace_existing=False)
        if import_success:
            print("✅ 配置文件导入成功")
        
        # 查看导入后的配置
        config_status = skill.get_config_status("demo_app_config")
        print(f"   配置状态: {config_status.get('is_modified', False)}")
    
    finally:
        # 清理临时文件
        for temp_file in [temp_config_path, export_path, import_path]:
            if os.path.exists(temp_file):
                os.unlink(temp_file)

def demo_error_handling():
    """演示错误处理"""
    print("\n=== 错误处理演示 ===")
    
    skill = ConfigManagerSkill()
    
    # 测试不存在的配置文件
    print("\n❌ 测试不存在的配置文件...")
    config_status = skill.get_config_status("nonexistent_config")
    if "error" in config_status:
        print(f"   错误处理: {config_status['error']}")
    
    # 测试无效的配置文件
    print("\n❌ 测试无效的JSON文件...")
    invalid_config_path = "/tmp/invalid.json"
    with open(invalid_config_path, 'w') as f:
        f.write("invalid json content {")
    
    is_valid = skill.validate_config_file(invalid_config_path)
    print(f"   验证结果: {'通过' if is_valid else '失败 (预期)'}")
    
    # 清理无效文件
    if os.path.exists(invalid_config_path):
        os.unlink(invalid_config_path)
    
    # 测试备份不存在的配置
    print("\n❌ 测试备份不存在的配置...")
    backup_success = skill.backup_config("nonexistent_config")
    print(f"   备份结果: {'成功' if backup_success else '失败 (预期)'}")

def main():
    """主演示函数"""
    print("🚀 config-manager-skill 演示")
    print("=" * 50)
    
    try:
        # 基本使用演示
        demo_basic_usage()
        
        # 配置管理演示
        demo_config_management()
        
        # 备份管理演示
        demo_backup_management()
        
        # 模板管理演示
        demo_template_management()
        
        # 导入导出演示
        demo_import_export()
        
        # 错误处理演示
        demo_error_handling()
        
        print("\n🎉 所有演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()