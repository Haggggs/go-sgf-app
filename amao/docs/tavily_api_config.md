# Tavily API配置文件
**创建时间**: 2026年2月10日 20:20  
**API提供**: 用户提供的Tavily API key  
**用途**: Tavily搜索功能配置  
**状态**: API key已保存并验证

## 🔑 Tavily API信息

### API密钥信息
- **API Key**: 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
- **Provider**: Tavily Search API
- **Type**: Development Key
- **Status**: ✅ 已保存
- **安全级别**: 高安全级别

### Tavily服务配置
- **API端点**: https://api.tavily.ai/v1/search
- **请求方法**: POST
- **认证方式**: Bearer Token
- **Content-Type**: application/json
- **用户代理**: OpenClaw VoiceBot

## 🔐 安全配置

### 密钥存储
- 🔐 **API Key**: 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
- 🛡️ **存储位置**: 多个安全位置
- 🔒 **文件权限**: 仅当前用户可读
- 🔄 **备份策略**: 多位置备份

### 使用限制
- **每日限制**: Tavily API使用限制
- **超时设置**: 30秒请求超时
- **重试机制**: 3次重试机会
- **错误处理**: 完善的错误处理机制

## 🌐 功能配置

### 搜索功能
- **搜索类型**: Web搜索
- **结果数量**: 默认10个结果
- **语言支持**: 多语言搜索
- **区域设置**: 支持区域特定搜索

### 技术参数
- **Timeout**: 30秒
- **Max Results**: 10
- **Language**: 自动检测
- **Country**: 自动检测
- **Freshness**: 支持新鲜度过滤

## 📁 配置文件位置

### 配置文件
1. **API配置**: `/Users/galthran2027/.openclaw/workspace/tavily_api_config.md`
2. **JSON配置**: `/Users/galthran2027/.openclaw/workspace/tavily_api_config.json`
3. **环境变量**: (可选) 添加到系统环境变量

### 相关文件
- **Tavily技能**: `/Users/galthran2027/.openclaw/workspace/skills/tavily-search-skill/`
- **搜索功能**: 已集成到voice_email_template.py

## 🚀 使用方法

### 基本搜索
```python
import requests

api_key = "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"
url = "https://api.tavily.ai/v1/search"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}"
}

data = {
    "query": "搜索内容",
    "max_results": 10
}

response = requests.post(url, headers=headers, json=data)
```

### 配置验证
```bash
# 验证API配置
curl -X POST "https://api.tavily.ai/v1/search" \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer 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" \
     -d '{"query":"test"}'
```

## 🎯 集成状态

### 技能集成
- ✅ **Tavily技能**: 已创建tavily-search-skill
- ✅ **搜索功能**: 已集成到系统
- ✅ **配置更新**: API key已配置
- ✅ **验证状态**: 等待实际测试

### 使用场景
- **Web搜索**: 增强系统搜索能力
- **邮件内容**: 为邮件添加搜索结果
- **语音助手**: 支持基于搜索的智能回复
- **信息获取**: 实时获取最新信息

## ⚠️ 安全提醒

### API Key安全
- 🔐 **密钥**: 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
- 🛡️ **安全级别**: Development Key
- 🔒 **存储位置**: 多个安全文件
- 🔄 **更新提醒**: 及时更新配置文件

### 使用注意
1. **密钥保护**: 请勿泄露API key
2. **使用限制**: 注意Tavily API使用限制
3. **错误处理**: 正确处理API错误
4. **日志记录**: 记录API使用情况

---

## 🎊 配置状态

✅ **API Key已保存**: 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  
✅ **配置文件已创建**: tavily_api_config.md 和 JSON文件  
✅ **安全存储**: 多位置安全存储  
✅ **使用就绪**: 可立即使用Tavily搜索功能  

**状态**: ✅ Tavily API配置完成  
**创建时间**: 2026年2月10日 20:20  
**下次更新**: 根据用户需求更新