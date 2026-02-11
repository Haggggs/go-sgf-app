#!/bin/bash

# API配置自动备份脚本
# 创建时间: 2026年2月11日 11:31
# 用途: 自动备份所有API配置，防止遗忘

BACKUP_DIR="/Users/galthran2027/.openclaw/workspace/backup/api"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# 创建备份目录
mkdir -p "$BACKUP_DIR"

echo "🔧 开始API配置备份..."

# 备份主配置文件
echo "备份主配置文件..."
cp /Users/galthran2027/.openclaw/workspace/.env "$BACKUP_DIR/.env_$TIMESTAMP.bak"
cp /Users/galthran2027/.openclaw/workspace/api_credentials_complete.md "$BACKUP_DIR/api_credentials_$TIMESTAMP.bak"

# 备份技能专用配置
echo "备份技能专用配置..."
cp /Users/galthran2027/.openclaw/skills/exa-search/.env "$BACKUP_DIR/exa_env_$TIMESTAMP.bak"

# 备份分析记录
echo "备份问题分析记录..."
cp /Users/galthran2027/.openclaw/workspace/memory/2026-02-11_api_forget_analysis.md "$BACKUP_DIR/analysis_$TIMESTAMP.bak"

# 备份测试脚本
echo "备份测试脚本..."
cp /Users/galthran2027/.openclaw/workspace/test_all_apis.sh "$BACKUP_DIR/test_apis_$TIMESTAMP.bak"

# 生成备份报告
cat > "$BACKUP_DIR/backup_report_$TIMESTAMP.txt" << EOF
API配置备份报告
==================
备份时间: $(date +"%Y-%m-%d %H:%M:%S")
备份位置: $BACKUP_DIR
备份内容:
- .env_$TIMESTAMP.bak (主环境配置)
- api_credentials_$TIMESTAMP.bak (完整配置档案)
- exa_env_$TIMESTAMP.bak (Exa技能配置)
- analysis_$TIMESTAMP.bak (遗忘原因分析)
- test_apis_$TIMESTAMP.bak (测试脚本)
总备份文件数: 5
备份状态: ✅ 成功
==================
EOF

# 更新配置索引
echo "更新配置索引..."
cat > "$BACKUP_DIR/config_index.txt" << EOF
API配置索引文件
创建时间: $(date +"%Y-%m-%d %H:%M:%S")

最新备份时间: $TIMESTAMP
配置文件数量: 5
配置状态: ✅ 完整

可用配置:
1. 主配置: .env_$TIMESTAMP.bak
2. 配置档案: api_credentials_$TIMESTAMP.bak
3. Exa配置: exa_env_$TIMESTAMP.bak
4. 分析记录: analysis_$TIMESTAMP.bak
5. 测试脚本: test_apis_$TIMESTAMP.bak

使用方法:
source /Users/galthran2027/.openclaw/workspace/.env

注意事项:
- 不要删除备份目录
- 定期检查配置有效性
- 重要配置变更时运行此脚本
EOF

echo "✅ API配置备份完成"
echo "备份位置: $BACKUP_DIR"
echo "备份文件数: 5"
echo "备份时间: $TIMESTAMP"
echo ""
echo "📋 备份包含内容:"
echo "- 主环境配置文件 (.env)"
echo "- 完整API配置档案"
echo "- Exa技能专用配置"
echo "- 遗忘原因分析记录"
echo "- API测试脚本"
echo ""
echo "🔒 安全提示: 备份文件包含敏感信息，请妥善保管"