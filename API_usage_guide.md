## API配置使用指南 - 防遗忘版

### 📅 创建时间
- **时间**: 2026年2月11日 11:37 GMT+8
- **目的**: 防止API配置再次遗忘
- **状态**: ✅ 完整就绪

### 🔑 快速访问API密钥

#### 方法1: 环境变量 (推荐)
```bash
source /Users/galthran2027/.openclaw/workspace/.env
```

#### 方法2: 独立配置文件
```bash
source /Users/galthran2027/.openclaw/workspace/.env_api_keys
```

### 📋 API清单

| API名称 | 密钥 | 用途 | 状态 |
|---------|------|------|------|
| **Tavily** | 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 | 网络搜索 | ✅ |
| **NewsAPI** | 509cf83cad714347a2c319ff227b16fe | 专业新闻 | ✅ |
| **Exa** | 1d85c212-e535-4606-a452-1625f85820e3 | 语义搜索 | ✅ |

### 🚀 快速使用示例

#### 1. Tavily搜索
```bash
source /Users/galthran2027/.openclaw/workspace/.env
curl -s "https://api.tavily.com/search" \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"今日新闻\", \"api_key\":\"$TAVILY_API_KEY\"}"
```

#### 2. NewsAPI新闻
```bash
source /Users/galthran2027/.openclaw/workspace/.env
curl -s "https://newsapi.org/v2/top-headlines?country=cn&apiKey=$NEWS_API_KEY&language=zh"
```

#### 3. Exa搜索
```bash
source /Users/galthran2027/.openclaw/workspace/.env
echo '{"query":"今日新闻", "numResults": 5}' | node /Users/galthran2027/.openclaw/skills/exa-search/exa-api.cjs search
```

### 📁 重要文件位置

#### 配置文件
- **主配置**: `/Users/galthran2027/.openclaw/workspace/.env`
- **配置档案**: `/Users/galthran2027/.openclaw/workspace/api_credentials_complete.md`
- **Exa配置**: `/Users/galthran2027/.openclaw/skills/exa-search/.env`

#### 备份文件
- **备份目录**: `/Users/galthran2027/.openclaw/workspace/backup/api/`
- **备份脚本**: `/Users/galthran2027/.openclaw/workspace/backup_api_config.sh`
- **最新备份**: 20260211_113731

### 🔧 验证配置有效性

#### 快速测试
```bash
# 测试所有API
/Users/galthran2027/.openclaw/workspace/test_all_apis.sh
```

#### 单独测试
```bash
# 测试Tavily
source /Users/galthran2027/.openclaw/workspace/.env && curl -s "https://api.tavily.com/search" -H "Content-Type: application/json" -d "{\"query\":\"test\", \"api_key\":\"$TAVILY_API_KEY\"}"

# 测试NewsAPI  
source /Users/galthran2027/.openclaw/workspace/.env && curl -s "https://newsapi.org/v2/top-headlines?country=cn&pageSize=1&apiKey=$NEWS_API_KEY&language=zh"

# 测试Exa
source /Users/galthran2027/.openclaw/workspace/.env && echo '{"query":"test", "numResults": 1}' | node /Users/galthran2027/.openclaw/skills/exa-search/exa-api.cjs search
```

### 🔄 维护更新

#### 添加新API
1. 更新 `.env` 文件
2. 更新配置档案 `api_credentials_complete.md`
3. 运行备份脚本: `./backup_api_config.sh`

#### 定期检查
```bash
# 每周检查配置有效性
./test_all_apis.sh
```

#### 重要提示
- 🔒 **安全**: API密钥敏感，不要分享
- 🔄 **备份**: 定期运行备份脚本
- 📝 **记录**: 配置变更要记录
- ✅ **验证**: 配置后要验证可用性

### 🎯 使用建议

1. **优先使用**: 根据需求选择最合适的API
   - 新闻搜索 → NewsAPI
   - 网络搜索 → Tavily  
   - 语义搜索 → Exa

2. **组合使用**: 复杂搜索可以组合多个API
3. **性能考虑**: 注意API配额和响应时间
4. **内容去重**: 多API结果可能重复，需要去重

---
*此指南专门为防止API配置遗忘而创建，请定期查看和更新*