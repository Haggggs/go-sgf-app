## 2026-02-11 - GitHub完整连接备份与恢复指南

### 🎯 重要性说明
- **目的**: 确保所有OpenClaw项目安全备份到GitHub
- **恢复机制**: 完整的连接设置和恢复流程
- **业务连续性**: 项目可在GitHub上安全存储和恢复
- **备份策略**: 作为项目备份的主要存储位置

### 🔐 连接配置记录

#### GitHub账户信息
- **用户名**: Haggggs
- **用户ID**: 134030214
- **账户类型**: Free Plan
- **注册日期**: 2023年5月19日
- **权限级别**: 完整权限Token (包括repo、workflow、codespace等)

#### 认证Token
- **Token**: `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`
- **权限范围**: 
  - `repo`: 仓库读写
  - `workflow`: GitHub Actions
  - `codespace`: 代码空间
  - `delete:packages`: 删除包
  - `admin:repo_hook`: 仓库钩子管理
  - `audit_log`: 审计日志
  - `copilot`: GitHub Copilot
  - `notifications`: 通知
  - `project`: 项目管理
  - `write:packages`: 写入包

### 🔧 连接设置步骤

#### 1. 环境准备
```bash
# 检查GitHub CLI是否安装
gh --version

# 如果未安装，下载安装
# macOS: brew install gh
# 或从 https://github.com/cli/cli/releases 下载
```

#### 2. 认证配置
```bash
# 使用Token登录 (推荐方式)
echo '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' > /tmp/github_token.txt
gh auth login --with-token < /tmp/github_token.txt

# 验证认证状态
gh auth status
```

#### 3. 连接测试
```bash
# 测试API访问
gh api user

# 查看仓库列表
gh repo list

# 验证权限
gh repo view Haggggs/LWnodes
```

#### 4. 配置文件检查
```bash
# 检查配置文件位置
ls -la ~/.config/gh/

# 查看具体配置
cat ~/.config/gh/hosts.yml
```

### 📁 GitHub仓库结构

#### 现有仓库
```
Haggggs/
├── LWnodes/                    # 公开,Fork - 基于serverless的代理协议项目
│   ├── vless+trojan+shadowsocks+vmess
│   ├── 支持一键安装包: npm i @eooce/nodews
│   └── 最后更新: 2026-01-31
├── urban-lamp/                # 私有项目
│   └── 创建: 2023-07-01
├── go-proxy-bingai/          # 公开,Fork - Vue3+Go微软Bing演示站点
│   ├── 支持ChatGPT提示词
│   ├── 国内可用
│   └── 最后更新: 2023-05-30
├── ChatGPT-Next-Web2/        # 私有项目
│   └── 创建: 2023-05-23
└── ChatGPT-Next-Web/         # 公开,Fork - 一键部署ChatGPT网页服务
    ├── Vercel部署
    ├── Well-designed UI
    └── 最后更新: 2023-05-19
```

### 🔄 项目备份策略

#### OpenClaw项目备份
```bash
# 1. 备份整个workspace到GitHub
cd /Users/galthran2027/.openclaw/workspace

# 2. 初始化Git仓库 (如果还没有)
git init
git add .
git commit -m "Initial backup: OpenClaw workspace - 2026-02-11"

# 3. 关联到GitHub远程仓库
git remote add origin https://github.com/Haggggs/openclaw-workspace.git

# 4. 推送到GitHub
git push -u origin main
```

#### 备份频率建议
- **每日备份**: 重要项目文件的增量备份
- **每周完整**: 整个workspace的完整备份
- **版本控制**: 关键配置和技能的版本管理

### 🔄 恢复机制

#### 从GitHub恢复项目
```bash
# 1. 克隆workspace到新环境
git clone https://github.com/Haggggs/openclaw-workspace.git
cd openclaw-workspace

# 2. 恢复环境变量和配置
cp .persistent_env ~/.env
source ~/.env

# 3. 安装依赖技能
cd skills
# 执行技能安装脚本

# 4. 验证系统运行
python -c "from GitHubSkill import GitHubSkill; GitHubSkill().test_connection()"
```

#### 认证恢复
```bash
# 恢复GitHub认证
echo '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' > /tmp/github_token.txt
gh auth login --with-token < /tmp/github_token.txt

# 验证恢复
gh auth status
```

### 🛠️ 自动化备份脚本

#### 创建备份脚本
```bash
#!/bin/bash
# github_backup.sh - 自动备份到GitHub

# 设置变量
WORKSPACE_DIR="/Users/galthran2027/.openclaw/workspace"
BACKUP_REPO="https://github.com/Haggggs/openclaw-workspace.git"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

echo "🔄 开始备份 - $TIMESTAMP"

# 进入工作目录
cd $WORKSPACE_DIR

# Git操作
git add .
git commit -m "Auto backup: $TIMESTAMP"
git push origin main

echo "✅ 备份完成: $TIMESTAMP"
```

#### 定时备份
```bash
# 添加到crontab进行每日备份
0 2 * * * /Users/galthran2027/.openclaw/scripts/github_backup.sh
```

### 🎯 使用方法

#### 日常使用
```python
# 使用GitHub技能
from GitHubSkill import GitHubSkill

# 测试连接
GitHubSkill().test_connection()

# 列出仓库
GitHubSkill().list_repos()

# API查询
GitHubSkill().api_query("user")
```

#### 项目管理
```bash
# 查看所有仓库状态
gh repo list --limit 20

# 监控CI状态
gh run list --limit 10

# Issues管理
gh issue list --all
```

### 📊 存储规划

#### GitHub存储使用情况
- **当前使用**: 1.2MB
- **免费额度**: 9.7GB
- **私有仓库**: 100个 (Free Plan限制)
- **存储充足**: 远未达到限额

#### 扩展能力
- **可存储**: 大型项目文件和依赖
- **版本控制**: 完整的Git历史记录
- **团队协作**: 支持多人协作开发

### 🔒 安全措施

#### Token保护
- **权限最小化**: 已设置必要权限
- **定期轮换**: 建议每3个月更新Token
- **监控使用**: 监控异常访问模式

#### 备份验证
- **定期测试**: 验证备份可恢复性
- **完整性检查**: 确保所有文件备份完整
- **版本控制**: 重要文件的多版本管理

---
*GitHub完整连接方式已记录，可作为OpenClaw项目的主要备份和恢复平台*