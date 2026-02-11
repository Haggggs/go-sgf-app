## 2026-02-11 - GitHub项目备份脚本

### 🎯 脚本目的
- **自动备份**: 将OpenClaw workspace自动备份到GitHub
- **版本控制**: 维护项目文件的完整历史记录
- **恢复机制**: 提供完整的项目恢复流程
- **安全保障**: 确保项目数据不会丢失

### 📝 脚本内容

```bash
#!/bin/bash
# github_backup.sh - OpenClaw workspace自动备份到GitHub
# 作者: VoiceBot
# 创建时间: 2026年2月11日
# 版本: 1.0.0

# 配置变量
WORKSPACE_DIR="/Users/galthran2027/.openclaw/workspace"
BACKUP_REPO_URL="https://github.com/Haggggs/openclaw-workspace.git"
LOG_FILE="/Users/galthran2027/.openclaw/logs/github_backup.log"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
BRANCH_NAME="main"

# 创建日志目录
mkdir -p "$(dirname "$LOG_FILE")"

# 日志函数
log_message() {
    local message="$1"
    echo "[$TIMESTAMP] $message" | tee -a "$LOG_FILE"
}

# 检查目录是否存在
if [ ! -d "$WORKSPACE_DIR" ]; then
    log_message "❌ 错误: 工作目录不存在: $WORKSPACE_DIR"
    exit 1
fi

# 进入工作目录
cd "$WORKSPACE_DIR" || {
    log_message "❌ 错误: 无法进入工作目录: $WORKSPACE_DIR"
    exit 1
}

log_message "🔄 开始备份OpenClaw workspace"

# 检查Git仓库状态
if [ ! -d ".git" ]; then
    log_message "📦 初始化Git仓库..."
    git init
    git remote add origin "$BACKUP_REPO_URL"
    git add .
    git commit -m "Initial backup: OpenClaw workspace setup - $TIMESTAMP"
    log_message "✅ Git仓库初始化完成"
fi

# 添加所有文件到Git
log_message "📁 添加文件到Git..."
git add .

# 检查是否有更改
if git diff --staged --quiet; then
    log_message "ℹ️  没有文件变更，跳过提交"
else
    # 提交更改
    log_message "💾 提交更改..."
    git commit -m "Auto backup: $TIMESTAMP"
    
    # 推送到GitHub
    log_message "🚀 推送到GitHub..."
    if git push -u origin "$BRANCH_NAME"; then
        log_message "✅ 备份成功完成!"
    else
        log_message "❌ 推送到GitHub失败"
        exit 1
    fi
fi

# 显示备份统计
COMMIT_COUNT=$(git log --oneline | wc -l)
FILE_COUNT=$(git ls-files | wc -l)
LAST_COMMIT=$(git log -1 --format="%h %s")

log_message "📊 备份统计:"
log_message "   提交总数: $COMMIT_COUNT"
log_message "   文件总数: $FILE_COUNT"
log_message "   最后提交: $LAST_COMMIT"

log_message "🎉 备份流程完成 - $TIMESTAMP"
```

### 🎯 使用方法

#### 1. 创建脚本文件
```bash
# 将脚本保存到指定位置
cat > /Users/galthran2027/.openclaw/scripts/github_backup.sh << 'EOF'
#!/bin/bash
# github_backup.sh - OpenClaw workspace自动备份到GitHub
# 作者: VoiceBot
# 创建时间: 2026年2月11日
# 版本: 1.0.0

# 配置变量
WORKSPACE_DIR="/Users/galthran2027/.openclaw/workspace"
BACKUP_REPO_URL="https://github.com/Haggggs/openclaw-workspace.git"
LOG_FILE="/Users/galthran2027/.openclaw/logs/github_backup.log"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
BRANCH_NAME="main"

# 创建日志目录
mkdir -p "$(dirname "$LOG_FILE")"

# 日志函数
log_message() {
    local message="$1"
    echo "[$TIMESTAMP] $message" | tee -a "$LOG_FILE"
}

# 检查目录是否存在
if [ ! -d "$WORKSPACE_DIR" ]; then
    log_message "❌ 错误: 工作目录不存在: $WORKSPACE_DIR"
    exit 1
fi

# 进入工作目录
cd "$WORKSPACE_DIR" || {
    log_message "❌ 错误: 无法进入工作目录: $WORKSPACE_DIR"
    exit 1
}

log_message "🔄 开始备份OpenClaw workspace"

# 检查Git仓库状态
if [ ! -d ".git" ]; then
    log_message "📦 初始化Git仓库..."
    git init
    git remote add origin "$BACKUP_REPO_URL"
    git add .
    git commit -m "Initial backup: OpenClaw workspace setup - $TIMESTAMP"
    log_message "✅ Git仓库初始化完成"
fi

# 添加所有文件到Git
log_message "📁 添加文件到Git..."
git add .

# 检查是否有更改
if git diff --staged --quiet; then
    log_message "ℹ️  没有文件变更，跳过提交"
else
    # 提交更改
    log_message "💾 提交更改..."
    git commit -m "Auto backup: $TIMESTAMP"
    
    # 推送到GitHub
    log_message "🚀 推送到GitHub..."
    if git push -u origin "$BRANCH_NAME"; then
        log_message "✅ 备份成功完成!"
    else
        log_message "❌ 推送到GitHub失败"
        exit 1
    fi
fi

# 显示备份统计
COMMIT_COUNT=$(git log --oneline | wc -l)
FILE_COUNT=$(git ls-files | wc -l)
LAST_COMMIT=$(git log -1 --format="%h %s")

log_message "📊 备份统计:"
log_message "   提交总数: $COMMIT_COUNT"
log_message "   文件总数: $FILE_COUNT"
log_message "   最后提交: $LAST_COMMIT"

log_message "🎉 备份流程完成 - $TIMESTAMP"
EOF
```

#### 2. 设置权限和定时任务
```bash
# 设置执行权限
chmod +x /Users/galthran2027/.openclaw/scripts/github_backup.sh

# 创建必要的目录
mkdir -p /Users/galthran2027/.openclaw/logs

# 首次运行测试
/Users/galthran2027/.openclaw/scripts/github_backup.sh

# 设置定时任务 (每日凌晨2点备份)
echo "0 2 * * * /Users/galthran2027/.openclaw/scripts/github_backup.sh" | crontab -
```

### 🔄 恢复流程

#### 从GitHub恢复项目
```bash
# 1. 克隆仓库到新环境
git clone https://github.com/Haggggs/openclaw-workspace.git
cd openclaw-workspace

# 2. 恢复环境变量
cp .persistent_env ~/.env
source ~/.env

# 3. 安装技能依赖
cd skills
pip install -r requirements.txt  # 如果有requirements文件

# 4. 验证系统
python -c "from GitHubSkill import GitHubSkill; GitHubSkill().test_connection()"
```

### 🎯 自动化集成

#### OpenClaw技能集成
```python
# 在GitHub技能中添加备份功能
class GitHubSkill:
    def backup_workspace(self):
        """备份workspace到GitHub"""
        try:
            subprocess.run([
                "/Users/galthran2027/.openclaw/scripts/github_backup.sh"
            ], check=True, capture_output=True, text=True)
            print("✅ workspace备份成功")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 备份失败: {e}")
            return False
    
    def restore_workspace(self, repo_url=None):
        """从GitHub恢复workspace"""
        if not repo_url:
            repo_url = "https://github.com/Haggggs/openclaw-workspace.git"
        
        try:
            # 克隆仓库
            subprocess.run(["git", "clone", repo_url], check=True)
            print("✅ workspace恢复成功")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 恢复失败: {e}")
            return False
```

### 📊 监控和维护

#### 备份状态检查
```bash
# 查看备份日志
tail -f /Users/galthran2027/.openclaw/logs/github_backup.log

# 检查Git状态
cd /Users/galthran2027/.openclaw/workspace
git status
git log --oneline -10
```

#### 定期维护
- **每周**: 检查备份完整性
- **每月**: 清理旧日志文件
- **每季度**: 测试恢复流程
- **每半年**: 检查GitHub存储使用情况

---
*GitHub备份脚本已创建，可自动备份OpenClaw workspace到GitHub*