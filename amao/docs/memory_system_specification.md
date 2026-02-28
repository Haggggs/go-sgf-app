# OpenClaw持久化记忆系统规范 v2.0

## 一、设计原则

### 最小加载原则
- 系统重启时，只允许读取一个文件（状态核心）
- 其余信息必须按需索取
- 状态核心文件体积控制在极小范围（<10KB）

### 写后即固原则  
- 任何状态变更必须在5秒内完成磁盘写入
- 使用原子操作：先写临时文件，再替换
- 每次写入后执行系统级落盘指令

### 人可审、机可读
- 所有文件保持纯文本格式
- 人类可直接阅读编辑
- 机器解析的严格性（JSON/YAML格式）

### 分层隔离
- 瞬时状态、会话上下文、历史日志、长期知识四者物理分离
- 互不污染，独立管理

## 二、物理结构

### 根目录
```
~/.openclaw/memory/           # 所有持久化数据的唯一根路径
├── system/                   # 系统核心
│   ├── state_core.json       # 状态核心文件（唯一强制加载）
│   ├── config.json           # 用户偏好配置档案
│   ├── index.json            # 全局索引
│   └── backups/              # 关键文件备份
├── sessions/                 # 会话存档
│   ├── 2026-02-10_01/         # 日期+序号格式
│   │   ├── meta.json          # 会话元信息
│   │   ├── tasks.json         # 任务执行记录
│   │   └── recovery.json      # 中断恢复点
│   └── 2026-02-10_02/
├── journal/                  # 每日流水
│   ├── 2026-02-10.json       # 当日日志册
│   ├── 2026-02-09.json       # 历史日志
│   └── archive/              # 30天以上归档
└── memory/                   # 长期知识
    ├── lessons.json          # 教训录
    ├── profile.json          # 用户志
    └── secure/               # 密档（加密存储）
        └── secrets.enc       # 敏感信息加密文件
```

## 三、状态核心规范

### 状态核心文件结构
```json
{
  "session_id": "2026-02-10_01",
  "session_state": "active",
  "active_tasks": [
    {
      "task_id": "task_001",
      "title": "API密钥管理",
      "priority": "high",
      "session_path": "sessions/2026-02-10_01",
      "last_checkpoint": "2026-02-10T20:59:00Z",
      "context_summary": "保存和配置Tavily、NewsAPI、Gmail密钥"
    }
  ],
  "today_log_path": "journal/2026-02-10.json",
  "interruption_info": {
    "is_abnormal": false,
    "interrupt_time": null,
    "recovery_hint": null
  },
  "last_updated": "2026-02-10T20:59:44Z",
  "system_timezone": "Asia/Shanghai"
}
```

### 状态核心更新时机
- 任何任务状态变更（开始、暂停、完成、阻塞）
- 会话切换或结束
- 系统即将关闭（正常或异常）
- 日期跨越（检测到系统日期变化）

## 四、会话系统规范

### 会话册结构
```json
// meta.json
{
  "session_id": "2026-02-10_01",
  "created_at": "2026-02-10T20:00:00Z",
  "ended_at": null,
  "duration_seconds": 3584,
  "trigger_reason": "API密钥管理任务",
  "parent_session": null,
  "state": "active",
  "tags": ["api", "configuration", "security"]
}

// tasks.json
[
  {
    "timestamp": "2026-02-10T20:00:15Z",
    "event_type": "start",
    "task_id": "task_001", 
    "description": "开始Tavily API密钥保存任务",
    "context": "用户提供了Tavily API key: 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"
  },
  {
    "timestamp": "2026-02-10T20:23:30Z", 
    "event_type": "complete",
    "task_id": "task_001",
    "description": "Tavily密钥保存完成，创建完整文档",
    "outcome": "成功创建tavily_api_key_complete.md (3.6KB)",
    "lesson_id": null
  }
]

// recovery.json (仅在异常中断时存在)
{
  "uncompleted_tasks": ["task_003"],
  "context_summary": "正在创建NewsAPI记忆系统规范",
  "working_directory": "/Users/galthran2027/.openclaw/workspace",
  "environment_state": {
    "apis_configured": ["tavily", "newsapi"],
    "email_configured": true,
    "voice_system_ready": true
  },
  "user_notes": [
    "用户确认API密钥不会丢失",
    "需要创建持久化记忆系统"
  ]
}
```

### 会话生命周期管理
- **创建**: 用户开始新任务且判断应新建会话时
- **延续**: 系统重启后恢复活跃会话  
- **结束**: 用户明确结束、所有任务完成、或超4小时/主题切换

## 五、日志系统规范

### 日志条目格式
```json
// journal/2026-02-10.json
[
  {
    "timestamp": "2026-02-10T20:00:00Z",
    "session_id": "2026-02-10_01", 
    "level": "system",
    "source": "memory_system",
    "content": "系统启动，加载状态核心",
    "lesson_id": null
  },
  {
    "timestamp": "2026-02-10T20:59:44Z",
    "session_id": "2026-02-10_01",
    "level": "user", 
    "source": "human_input",
    "content": "用户确认三个API密钥已保存，重启不会丢失",
    "lesson_id": null
  },
  {
    "timestamp": "2026-02-10T21:04:15Z",
    "session_id": "2026-02-10_01",
    "level": "warning",
    "source": "memory_system", 
    "content": "检测到新的持久化记忆系统规范需求",
    "lesson_id": "lesson_memory_001"
  }
]
```

### 日志管理规则
- 一日一册，永不修改历史内容，只追加新条目
- 重启不换册，跨日才换册
- 当日册保持文件句柄开放以便追加
- 检测到日期变化时，立即关闭旧册，创建新册
- 册满（50MB）时创建续册而非无限膨胀
- 旧册满30日自动移入档案子目录

## 六、知识系统规范

### 教训录结构
```json
// memory/lessons.json
{
  "lessons": {
    "lesson_api_001": {
      "id": "lesson_api_001",
      "domain": "api_integration", 
      "severity": "medium",
      "error_pattern": "API连接SSL错误",
      "description": "使用Tavily API时出现SSL连接失败",
      "scenarios": ["网络搜索", "实时数据获取"],
      "root_cause": "系统SSL/TLS配置与API服务器不兼容",
      "solution": "尝试不同的网络连接方式或更新SSL库",
      "first_occurrence": "2026-02-10T20:53:00Z",
      "last_occurrence": "2026-02-10T20:53:00Z", 
      "occurrence_count": 1,
      "related_sessions": ["2026-02-10_01"],
      "checkpoints": [
        "检查网络连接状态",
        "验证SSL/TLS版本兼容性", 
        "考虑使用代理或备用API"
      ],
      "resolved": false
    }
  }
}
```

### 用户志结构
```json
// memory/profile.json
{
  "user_info": {
    "name": "用户",
    "timezone": "Asia/Shanghai",
    "tech_background": "开发者",
    "preferred_tools": ["Python", "Mac", "OpenClaw"]
  },
  "communication_preferences": {
    "output_level": "detailed",
    "explanation_depth": "technical", 
    "error_handling": "confirm_before_action",
    "language": "chinese_for_human_english_for_work"
  },
  "learned_habits": {
    "likes_confirmation": true,
    "hates_repetitive_warnings": true,
    "prefers_structured_info": true,
    "values_security": true,
    "enforces_persistence": true
  },
  "common_paths": {
    "workspace": "/Users/galthran2027/.openclaw/workspace",
    "memory": "/Users/galthran2027/.openclaw/memory"
  }
}
```

### 密档规范
- 敏感信息必须存储在 `memory/secure/secrets.enc`
- 加密密钥由用户主密码或系统密钥环提供
- 内存中仅在必要时解密，用后立即清除
- 任何日志禁止记录密档内容

## 七、索引系统规范

### 全局索引结构
```json
// system/index.json
{
  "sessions": {
    "total_count": 5,
    "by_date": {
      "2026-02-09": 2,
      "2026-02-10": 3
    },
    "by_tag": {
      "api": 3,
      "configuration": 2,
      "security": 1
    },
    "active_sessions": ["2026-02-10_01"]
  },
  "journal": {
    "current_date": "2026-02-10",
    "active_volume": "journal/2026-02-10.json",
    "total_volumes": 12,
    "archive_cutoff": "2025-01-10",
    "next_archive_check": "2026-02-10T23:59:59Z"
  },
  "lessons": {
    "total_count": 1,
    "by_domain": {
      "api_integration": 1
    },
    "unresolved_high_severity": [],
    "recent_updates": ["lesson_api_001"]
  },
  "last_updated": "2026-02-10T21:04:00Z"
}
```

### 索引更新时机
- 新建或结束会话
- 日志换册或归档  
- 新增或更新教训

## 八、核心操作流程

### 启动流程
```python
def startup():
    # 1. 读取状态核心（唯一强制加载文件）
    state_core = read_state_core()
    
    # 2. 检查中断状态
    if state_core.interruption_info.is_abnormal:
        recovery_point = load_recovery_point(state_core.session_id)
        notify_user("系统检测到异常中断，正在恢复...", recovery_point)
    
    # 3. 打开今日日志册准备追加
    today_log = open_journal_today()
    
    # 4. 记录系统启动事件
    log_event("system", "memory_system", "系统启动，加载状态核心")
    
    # 5. 进入工作状态
    return restore_active_session(state_core)
```

### 新建任务流程
```python
def create_new_task(title, description, priority="normal"):
    # 1. 判断是否需要新建会话
    if should_create_new_session():
        end_current_session()
        session_id = create_new_session()
    
    # 2. 创建新任务记录
    task = create_task_record(title, description, priority, session_id)
    
    # 3. 在任务录中创建条目
    add_task_event(session_id, "start", task.id, description)
    
    # 4. 更新状态核心中的活跃任务清单
    update_state_core_active_tasks(task)
    
    # 5. 原子写入并强制落盘
    atomic_write_and_sync()
```

### 错误记录流程
```python
def log_error(error_context, error_details):
    # 1. 提取错误特征
    error_pattern = extract_error_pattern(error_details)
    
    # 2. 检索教训录寻找相似模式
    lesson = find_similar_lesson(error_pattern)
    
    if lesson:
        # 更新现有教训
        lesson.update_occurrence()
        notify_user("此错曾犯: " + lesson.description)
    else:
        # 创建新教训
        lesson = create_new_lesson(error_context, error_details)
        notify_user("新教训记录: " + lesson.description)
    
    # 3. 写入任务录
    add_task_event(current_session_id, "error", current_task.id, error_details, lesson.id)
    
    # 4. 追加到日志
    log_journal_entry("error", "system", error_details, lesson.id)
    
    # 5. 若严重则立即创建恢复点
    if lesson.severity == "high":
        create_recovery_point()
```

### 日期跨越流程
```python
def check_date_change():
    current_date = get_current_date()
    state_core = read_state_core()
    
    if current_date != state_core.today_date:
        # 1. 关闭昨日日志册
        close_journal_volume(state_core.today_log_path)
        
        # 2. 检查容量和归档
        check_journal_archival()
        
        # 3. 创建今日日志册
        new_log_path = create_journal_volume(current_date)
        
        # 4. 更新状态核心
        update_state_core_today_log(new_log_path, current_date)
        
        # 5. 可选择延续或结束当前会话
        if should_continue_session():
            continue_session()
        else:
            end_current_session()
```

### 关闭流程
```python
def shutdown():
    active_tasks = get_active_tasks()
    
    if active_tasks:
        # 异常关闭：创建恢复点
        create_recovery_point()
        mark_abnormal_interruption()
        
    else:
        # 正常关闭：标记任务结束
        mark_session_completed()
        clear_active_tasks()
        mark_normal_shutdown()
    
    # 更新状态核心
    update_state_core_shutdown()
    
    # 强制写入所有文件
    force_write_all_files()
    
    # 记录系统关闭事件
    log_event("system", "memory_system", "系统关闭")
```

## 九、可靠性规范

### 写入原子性
```python
def atomic_write(file_path, content):
    temp_path = file_path + ".tmp"
    try:
        with open(temp_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # 强制落盘
        os.fsync(f.fileno())
        
        # 原子替换
        os.replace(temp_path, file_path)
        
        # 再次强制落盘
        fsync_file(file_path)
        
        return True
    except Exception as e:
        # 清理临时文件
        if os.path.exists(temp_path):
            os.remove(temp_path)
        return False
```

### 损坏恢复
```python
def recover_from_corruption():
    try:
        # 尝试恢复状态核心备份
        backup_core = load_latest_backup("state_core.json")
        if backup_core:
            restore_state_core(backup_core)
            return "从备份恢复成功"
        
        # 如果备份不可用，扫描会话目录重建
        active_session = find_latest_active_session()
        if active_session:
            rebuild_minimal_state_core(active_session)
            return "从会话重建成功"
            
        return "无法恢复，需要重新初始化"
        
    except Exception as e:
        log_error("恢复过程失败", str(e))
        return "恢复失败"
```

## 十、安全与隐私规范

### 敏感信息隔离
```python
class SecureStorage:
    def __init__(self, encryption_key):
        self.key = encryption_key
        self.cache = {}  # 内存缓存
    
    def store_secret(self, key, value):
        # 加密存储
        encrypted = encrypt(value, self.key)
        write_to_secure_file(key, encrypted)
        # 不在内存中缓存敏感值
        self.cache[key] = None
    
    def get_secret(self, key):
        if key not in self.cache or self.cache[key] is None:
            encrypted = read_from_secure_file(key)
            decrypted = decrypt(encrypted, self.key)
            # 用后立即清除
            self.cache[key] = None
            return decrypted
        return self.cache[key]
```

### 日志过滤
```python
def filter_sensitive_info(content):
    # 密钥模式过滤
    key_patterns = [
        r'[a-zA-Z0-9]{32,}',  # 长字符串密钥
        r'password\s*[:=]\s*\S+',
        r'api[_-]?key\s*[:=]\s*\S+',
        r'Bearer\s+[a-zA-Z0-9-_.+/=]+'
    ]
    
    filtered = content
    for pattern in key_patterns:
        filtered = re.sub(pattern, '***REDACTED***', filtered)
    
    return filtered
```

### 数据主权
```python
def export_all_data(output_path):
    # 导出所有数据为纯文本格式
    data = {
        'system': read_system_data(),
        'sessions': read_all_sessions(),
        'journal': read_all_journals(),
        'memory': read_memory_data(),
        'timestamp': datetime.now().isoformat()
    }
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    return output_path

def delete_all_personal_data():
    # 安全删除所有个人数据
    confirm = input("确认删除所有个人数据？(yes/no): ")
    if confirm.lower() == 'yes':
        secure_delete_directory(MEMORY_ROOT)
        initialize_minimal_system()
        return "个人数据已安全删除"
    return "操作已取消"
```

## 十一、首次初始化

```python
def initialize_memory_system():
    print("🎯 OpenClaw持久化记忆系统初始化")
    print("=" * 50)
    
    # 1. 询问用户配置
    config = ask_user_config()
    
    # 2. 创建目录结构
    create_directory_structure(config.memory_root)
    
    # 3. 生成初始状态核心
    state_core = create_initial_state_core(config)
    
    # 4. 创建今日日志册
    today_log = create_initial_journal()
    
    # 5. 初始化用户志
    user_profile = create_user_profile(config)
    
    # 6. 写入初始数据
    atomic_write_and_sync()
    
    # 7. 记录初始化完成事件
    log_event("system", "initialization", "持久化记忆系统初始化完成")
    
    print("✅ OpenClaw持久化记忆系统初始化完成！")
    return config
```

---

**规范版本**: v2.0  
**创建时间**: 2026年2月10日 21:04  
**状态**: 规范文档已完成  
**下一步**: 实现具体的记忆系统代码