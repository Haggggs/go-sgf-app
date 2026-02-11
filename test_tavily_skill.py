"""
测试Tavily Search技能导入
"""

import sys
from pathlib import Path

# 添加技能到路径
sys.path.append(str(Path(__file__).parent / "tavily-search-skill"))

try:
    from __init__ import TavilySearchSkill
    print("✅ Tavily Search Skill 导入成功")
    
    # 尝试创建技能实例（可能因为API密钥而失败）
    try:
        skill = TavilySearchSkill({
            "max_results": 5,
            "language": "zh"
        })
        print("✅ 技能实例创建成功")
        
        # 获取技能信息
        info = skill.get_skill_info()
        print(f"📊 技能名称: {info['name']}")
        print(f"📊 技能版本: {info['version']}")
        print(f"📊 支持语言: {len(info['supported_languages'])} 种")
        print(f"📊 支持功能: {info['capabilities']}")
        
    except Exception as e:
        print(f"⚠️ 技能实例创建失败（可能缺少API密钥）: {str(e)}")
        print("💡 请设置环境变量: export TAVILY_API_KEY='your-api-key'")
    
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")

# 检查文件结构
skill_dir = Path(__file__).parent / "tavily-search-skill"
files = list(skill_dir.glob("*"))
print(f"\n📁 技能文件数量: {len(files)}")
print("📁 包含文件:")
for file in sorted(files):
    if file.is_file():
        print(f"   {file.name} ({file.stat().st_size} bytes)")
    else:
        print(f"   {file.name}/")