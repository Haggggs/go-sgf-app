# exa-search API使用示例
# API密钥：1d85c212-e535-4606-a452-1625f85820e3

## 基本搜索
import requests

url = "https://api.exa.ai/v1/search"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer 1d85c212-e535-4606-a452-1625f85820e3"
}
data = {
    "query": "latest AI research",
    "numResults": 10
}

response = requests.post(url, headers=headers, json=data)
results = response.json()
print(results)

## 在新闻系统中使用
# exa-search会自动使用配置的API密钥进行语义搜索
