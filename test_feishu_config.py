"""
测试飞书配置和连接
"""

from feishu_doc import FeishuDocSkill
from feishu_wiki import FeishuWikiSkill

def test_feishu_connection():
    # 测试文档技能
    doc_skill = FeishuDocSkill(
        app_id="cli_a90f8a5e60f89bd6",
        app_secret="9zsSCblY6ywMGH4xyglXthLjtjutG3ju"
    )
    
    # 测试知识库技能
    wiki_skill = FeishuWikiSkill(
        app_id="cli_a90f8a5e60f89bd6", 
        app_secret="9zsSCblY6ywMGH4xyglXthLjtjutG3ju"
    )
    
    # 检查状态
    print("=== 飞书技能连接测试 ===")
    
    doc_status = doc_skill.get_skill_status()
    print(f"📄 文档技能状态: {doc_status}")
    
    wiki_status = wiki_skill.get_skill_status()
    print(f"📚 知识库技能状态: {wiki_status}")
    
    if doc_status.get("status") == "connected" and wiki_status.get("status") == "connected":
        print("✅ 飞书配置成功！可以正常使用")
        return True
    else:
        print("❌ 飞书配置失败，需要检查凭据")
        return False

if __name__ == "__main__":
    test_feishu_connection()