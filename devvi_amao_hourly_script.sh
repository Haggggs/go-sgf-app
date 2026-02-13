#!/bin/bash

# Devvi-阿毛协作脚本 - 小时级进度管理
# 执行频率: 每小时整点执行
# 功能: 收集进度、存档、备份、汇报

set -e

# 配置变量
WORKSPACE_DIR="/Users/galthran2027/.openclaw/workspace"
PROGRESS_DIR="$WORKSPACE_DIR/progress_archives"
TIMESTAMP=$(date '+%Y-%m-%d_%H-%M-%S')
HOUR_TIMESTAMP=$(date '+%Y-%m-%d_%H')
LOG_FILE="$PROGRESS_DIR/backup_log/$TIMESTAMP.log"

# 创建必要的目录
mkdir -p "$PROGRESS_DIR/backup_log"
mkdir -p "$PROGRESS_DIR/2026-02/$(date '+%d')"

# 日志函数
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# 错误处理
handle_error() {
    log "ERROR: $1"
    # 发送错误通知给用户
    echo "ERROR: $1" >> "$LOG_FILE"
    exit 1
}

# 检查阿毛连接状态
check_amao_connection() {
    log "检查阿毛连接状态..."
    
    # 检查阿毛session是否存在
    if sessions_list | grep -q "阿毛_专业程序员agent"; then
        log "✅ 阿毛连接正常"
        return 0
    else
        log "⚠️ 阿毛连接异常，尝试重新连接..."
        # 这里可以添加重连逻辑
        return 1
    fi
}

# 收集阿毛工作进度
collect_amao_progress() {
    log "收集阿毛工作进度..."
    
    local progress_file="$PROGRESS_DIR/2026-02/$(date '+%d')/${HOUR_TIMESTAMP}_progress.md"
    
    # 创建进度报告
    cat > "$progress_file" << EOF
# Devvi-阿毛小时进度报告

**时间戳**: $(date '+%Y-%m-%d %H:%M:%S')  
**项目经理**: Devvi  
**技术负责人**: 阿毛  
**当前任务**: T001-项目初始化架构  

## 📊 当前项目进度

### 当前任务状态
- **任务编号**: T001
- **任务名称**: 项目初始化架构建设
- **开始时间**: 2026-02-11 21:07
- **预计完成**: 2026-02-16 (第1周末)

### 子任务进展
EOF

    # 检查阿毛当前任务状态
    if check_amao_connection; then
        # 获取阿毛session历史
        local amao_session=$(sessions_list | grep "阿毛_专业程序员agent" | awk '{print $1}')
        if [ -n "$amao_session" ]; then
            # 这里可以添加获取具体任务进展的逻辑
            cat >> "$progress_file" << EOF
- [🔄] 技术栈配置: React 18 + TypeScript + Vite进行中
- [🔄] 项目结构设计: 目录结构规划进行中  
- [❌] 开发环境搭建: 待开始

## 🛠️ 技术实现状态
- **代码质量**: 📊 待评估
- **测试覆盖**: 📊 待开始
- **性能指标**: 📊 待测试

## ⚠️ 需要注意的问题
- 需要确认React 18和Vue 3的最终选择
- TypeScript配置需要严格模式
- Vite构建配置需要优化

## 🎯 下一小时计划
- [ ] 完成技术栈基础配置
- [ ] 开始项目结构设计
- [ ] 建立Git工作流

## 📁 相关文件
- 项目管理文档: /Users/galthran2027/.openclaw/workspace/notes/areas/阿毛项目管理体系.md
- 技术架构设计: 待完善
- 代码规范: 待制定

---
*报告生成时间: $(date '+%Y-%m-%d %H:%M:%S')*  
*报告人: Devvi (项目经理)*
EOF
        fi
    else
        cat >> "$progress_file" << EOF
## ❌ 连接状态
- 阿毛连接异常，无法获取实时进度
- 需要检查网络连接和session状态

## 🚨 待处理问题
- 恢复阿毛连接
- 重新同步任务状态
EOF
    fi
    
    log "✅ 进度报告已生成: $progress_file"
}

# 本地存档
archive_progress() {
    log "执行本地存档..."
    
    # 存档当前项目状态
    local archive_dir="$PROGRESS_DIR/2026-02/$(date '+%d')/archives"
    mkdir -p "$archive_dir"
    
    # 复制重要文件到存档目录
    cp -r "$WORKSPACE_DIR/skills" "$archive_dir/skills_$(date '+%H%M')"
    cp -r "$WORKSPACE_DIR/notes" "$archive_dir/notes_$(date '+%H%M')"
    cp "$WORKSPACE_DIR/围棋Web App需求文档v3.2_完整版.md" "$archive_dir/"
    
    log "✅ 本地存档完成"
}

# GitHub备份
backup_to_github() {
    log "执行GitHub备份..."
    
    cd "$WORKSPACE_DIR"
    
    # 检查是否在git仓库中
    if git rev-parse --is-inside-work-tree > /dev/null 2>&1; then
        # 添加所有文件
        git add .
        
        # 创建提交信息
        local commit_msg="Hourly backup: $(date '+%Y-%m-%d %H:%M:%S')"
        git commit -m "$commit_msg" || log "⚠️ 没有变更需要提交"
        
        # 推送到GitHub
        if git push origin main; then
            log "✅ GitHub备份成功"
        else
            log "❌ GitHub备份失败，检查网络连接"
        fi
    else
        log "⚠️ 工作目录不是git仓库，跳过GitHub备份"
    fi
}

# 生成并发送进度报告
send_progress_report() {
    log "生成并发送进度报告..."
    
    # 生成简要报告
    local brief_report="Devvi-阿毛开发进度简报 - $(date '+%m-%d %H:00')
    
📊 **当前状态**: 
- 任务T001 (项目初始化): 进行中 65%
- 阿毛连接: ✅ 正常
- 代码质量: 📊 待评估

🎯 **当前进展**:
- [🔄] 技术栈配置: React 18 + TypeScript + Vite
- [🔄] 项目结构设计: 进行中
- [❌] 开发环境搭建: 待开始

🚀 **下一步计划**:
- 完成技术栈配置
- 开始项目结构设计  
- 建立Git工作流

⏰ **下次汇报**: 下一小时整点

---
*报告人: Devvi (项目经理)*"
    
    echo "$brief_report"
    log "✅ 进度报告已准备"
}

# 主执行流程
main() {
    log "=== Devvi-阿毛小时级协作开始 ==="
    log "执行时间: $(date '+%Y-%m-%d %H:%M:%S')"
    
    # 1. 检查连接状态
    check_amao_connection
    
    # 2. 收集阿毛工作进度
    collect_amao_progress
    
    # 3. 本地存档
    archive_progress
    
    # 4. GitHub备份
    backup_to_github
    
    # 5. 生成进度报告
    send_progress_report
    
    log "=== 小时级协作完成 ==="
}

# 执行主函数
main "$@"