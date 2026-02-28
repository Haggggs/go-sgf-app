# 死活验证器（Life & Death Validator）- 详细开发计划书

> 项目代号：LDV-2026
> 版本：v1.0
> 日期：2026-02-25
> 状态：研究完成，准备开发

---

## 📚 一、参考资料研究总结

### 1.1 KataGo 研究

**项目地址**: https://github.com/lightvector/KataGo

**核心能力**:
- 最强开源围棋AI，支持KataGo analysis协议
- GTP (Go Text Protocol) 通信
- 支持局面分析、胜负判断、目数计算
- 提供WinRate、MCTS评分、候选手排名

**接入方式**:
```
# 启动KataGo
./katago gtpserver -model model.bin -config configs/gtp.example.cfg

# GTP命令示例
genmove black        # 生成最佳一手
analyze black        # 分析局面
```
**在本项目中的作用**:
- 核心分析引擎，提供局面评估
- 死活判断的最终仲裁者
- 唯一解检测的评分对比

### 1.2 Sabaki 研究

**项目地址**: https://sabaki.yichuanshen.de/

**技术栈**: Electron + React

**核心功能**:
- 围棋图形界面
- SGF棋谱编辑
- 棋盘渲染（Canvas 2D/WebGL）
- 树形变着显示

**参考价值**:
- UI设计模式
- Canvas渲染优化
- 变着树数据结构

### 1.3 GoSharp (goshp) 研究

**项目地址**: https://github.com/jtauber/goshp

**核心功能**:
- 纯Python SGF处理库
- SGF解析/生成
- 棋谱树结构操作

**接入方式**:
```python
import gosharp

# 读取SGF
game = gosharp.Game.from_file("game.sgf")

# 遍历节点
for node in game.main_variation:
    print(node.move)
```

---

## 🧠 二、核心算法设计

### 2.1 棋盘数据结构

```python
from enum import IntEnum
from dataclasses import dataclass, field
from typing import Optional, Set, List, Tuple, Dict
import numpy as np

class Stone(IntEnum):
    EMPTY = 0
    BLACK = 1
    WHITE = -1

@dataclass(frozen=True)
class Position:
    """棋盘坐标（不可变）"""
    x: int  # 0 to board_size-1
    y: int  # 0 to board_size-1
    
    def __hash__(self):
        return hash((self.x, self.y))
    
    def neighbor_positions(self, board_size: int) -> List['Position']:
        """返回上下左右四个邻接点"""
        neighbors = []
        if self.x > 0: neighbors.append(Position(self.x - 1, self.y))
        if self.x < board_size - 1: neighbors.append(Position(self.x + 1, self.y))
        if self.y > 0: neighbors.append(Position(self.x, self.y - 1))
        if self.y < board_size - 1: neighbors.append(Position(self.x, self.y + 1))
        return neighbors

@dataclass
class BoardState:
    """棋盘状态"""
    size: int = 19
    grid: np.ndarray = field(default_factory=lambda: np.zeros((19, 19), dtype=np.int8))
    ko_position: Optional[Position] = None
    last_move: Optional[Position] = None
    
    def __post_init__(self):
        if self.grid.shape != (self.size, self.size):
            self.grid = np.zeros((self.size, self.size), dtype=np.int8)
    
    @classmethod
    def from_sgf(cls, sgf_content: str) -> 'BoardState':
        """从SGF创建棋盘"""
        # 使用goshp解析
        pass
    
    def copy(self) -> 'BoardState':
        """深拷贝"""
        new_board = BoardState(size=self.size)
        new_board.grid = self.grid.copy()
        new_board.ko_position = self.ko_position
        new_board.last_move = self.last_move
        return new_board
```

### 2.2 气计算算法（关键核心）

```python
class LibertyCalculator:
    """气计算器 - 使用Union-Find优化"""
    
    def __init__(self, board: BoardState):
        self.board = board
        self._group_cache: Dict[Position, 'StoneGroup'] = {}
        self._dirty: Set[Position] = set()
    
    def invalidate(self, pos: Position):
        """标记某位置发生变化，需重新计算"""
        self._dirty.add(pos)
        for neighbor in pos.neighbor_positions(self.board.size):
            self._dirty.add(neighbor)
        # 清除相关缓存
        for p in list(self._group_cache.keys()):
            if p == pos or (neighbor := p.neighbor_positions(self.board.size)[0]) == pos:
                del self._group_cache[p]
    
    def get_group(self, pos: Position) -> Optional['StoneGroup']:
        """获取某位置所属棋块（Union-Find + 缓存）"""
        stone = self.board.grid[pos.y, pos.x]
        if stone == Stone.EMPTY:
            return None
        
        # 缓存命中
        if pos in self._group_cache:
            return self._group_cache[pos]
        
        # Union-Find找连通块
        group = self._compute_group(pos, stone)
        
        # 缓存结果
        for stone_pos in group.stones:
            self._group_cache[stone_pos] = group
        
        return group
    
    def _compute_group(self, start: Position, color: int) -> 'StoneGroup':
        """DFS/BFS计算连通块"""
        visited = {start}
        stack = [start]
        stones = [start]
        
        while stack:
            current = stack.pop()
            for neighbor in current.neighbor_positions(self.board.size):
                if neighbor in visited:
                    continue
                if self.board.grid[neighbor.y, neighbor.x] == color:
                    visited.add(neighbor)
                    stack.append(neighbor)
                    stones.append(neighbor)
        
        # 计算气
        liberties = self._count_liberties(stones, color)
        
        return StoneGroup(
            stones=set(stones),
            color=color,
            liberties=liberties,
            position=start  # 种子位置
        )
    
    def _count_liberties(self, stones: List[Position], color: int) -> int:
        """计算气"""
        liberties: Set[Position] = set()
        for pos in stones:
            for neighbor in pos.neighbor_positions(self.board.size):
                if self.board.grid[neighbor.y, neighbor.x] == Stone.EMPTY:
                    liberties.add(neighbor)
        return len(liberties)

@dataclass
class StoneGroup:
    """棋块"""
    stones: Set[Position]
    color: int
    liberties: int
    position: Position  # 种子位置（用于缓存键）
    
    def is_alive(self) -> bool:
        """简化的活棋判断（算法眼）"""
        return self.liberties >= 2
    
    def has_eye(self) -> bool:
        """是否有眼位"""
        # 简化版：完全被包围的空点
        pass
```

### 2.3 眼位识别算法（核心难点）

```python
class EyeDetector:
    """眼位检测器 - 区分真眼/假眼"""
    
    def __init__(self, board: BoardState):
        self.board = board
    
    def find_eyes(self, pos: Position) -> List[Position]:
        """查找眼位"""
        stone = self.board.grid[pos.y, pos.x]
        if stone == Stone.EMPTY:
            return []
        
        # 找所有被己方包围的空点
        eyes = []
        for empty_pos in self._find_empty_around(pos, stone):
            if self._is_eye_shape(empty_pos, stone):
                eyes.append(empty_pos)
        
        return eyes
    
    def _find_empty_around(self, pos: Position, color: int) -> List[Position]:
        """找周围空点"""
        empties = []
        for neighbor in pos.neighbor_positions(self.board.size):
            if self.board.grid[neighbor.y, neighbor.x] == Stone.EMPTY:
                empties.append(neighbor)
        return empties
    
    def _is_eye_shape(self, pos: Position, color: int) -> bool:
        """判断是否成眼型（简化版）"""
        # 检查上下左右是否都是己方棋子或边界
        diagonal_count = 0
        for neighbor in pos.neighbor_positions(self.board.size):
            if neighbor.x < 0 or neighbor.y < 0:
                continue  # 边界
            stone = self.board.grid[neighbor.y, neighbor.x]
            if stone != color and stone != Stone.EMPTY:
                return False  # 眼内有子，假眼
        
        # 对角线检查（防止点眼后成假眼）
        diagonals = [
            Position(pos.x-1, pos.y-1), Position(pos.x+1, pos.y-1),
            Position(pos.x-1, pos.y+1), Position(pos.x+1, pos.y+1)
        ]
        opponent_diag = 0
        for d in diagonals:
            if 0 <= d.x < self.board.size and 0 <= d.y < self.board.size:
                if self.board.grid[d.y, d.x] == -color:
                    opponent_diag += 1
        
        # 假眼特征：对方棋子占两个对角
        if opponent_diag >= 2:
            return False
        
        return True
    
    def is_true_eye(self, pos: Position) -> bool:
        """判断是否是真眼（需要KataGo辅助）"""
        # 真眼判断需要考虑：
        # 1. 对方能否点入
        # 2. 点入后能否吃掉
        # 3. 是否会被反杀
        # 这部分需要KataGo分析结果
        pass
```

### 2.4 KataGo 接入模块

```python
import subprocess
import json
import re
from typing import List, Dict, Optional, Any

class KataGoClient:
    """KataGo GTP 客户端"""
    
    def __init__(self, katago_path: str, model_path: str, config_path: str):
        self.katago_path = katago_path
        self.model_path = model_path
        self.config_path = config_path
        self.process: Optional[subprocess.Popen] = None
        self._start()
    
    def _start(self):
        """启动KataGo进程"""
        cmd = [
            self.katago_path, "gtpserver",
            "-model", self.model_path,
            "-config", self.config_path
        ]
        self.process = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        # 等待初始化
        time.sleep(2)
    
    def send_command(self, cmd: str) -> str:
        """发送GTP命令"""
        if not self.process:
            raise RuntimeError("KataGo not running")
        
        self.process.stdin.write(cmd + "\n")
        self.process.stdin.flush()
        
        # 读取响应
        response = ""
        while True:
            line = self.process.stdout.readline()
            if line.startswith("="):
                break
            response += line
        
        return response[1:].strip()  # 去掉 "= "
    
    def analyze(self, position: BoardState, 
                 moves: int = 10,
                 visits: int = 800) -> Dict[str, Any]:
        """分析局面"""
        # 1. 设置盘面
        self._set_board(position)
        
        # 2. 发送分析命令
        cmd = f"kata-analyze black {moves} visits {visits}"
        response = self.send_command(cmd)
        
        # 3. 解析结果
        return self._parse_analysis(response)
    
    def _set_board(self, position: BoardState):
        """设置盘面"""
        self.send_command("clear_board")
        
        # 依次放置棋子
        for y in range(position.size):
            for x in range(position.size):
                stone = position.grid[y, x]
                if stone != Stone.EMPTY:
                    color = "black" if stone == Stone.BLACK else "white"
                    move = self._coord_to_gtp(Position(x, y))
                    self.send_command(f"play {color} {move}")
    
    def _coord_to_gtp(self, pos: Position) -> str:
        """坐标转GTP格式 (0,0) -> "aa" """
        return chr(ord('a') + pos.x) + chr(ord('a') + pos.y)
    
    def _parse_analysis(self, response: str) -> Dict[str, Any]:
        """解析分析结果"""
        lines = response.strip().split("\n")
        moves = []
        
        for line in lines:
            if line.startswith("info"):
                # 解析 info 格式
                # info visits 1234 winrate 0.55 scoreLead -2.5 ...
                data = {}
                parts = line.split()
                for i, part in enumerate(parts):
                    if part == "winrate":
                        data["winrate"] = float(parts[i+1])
                    elif part == "scoreLead":
                        data["score_lead"] = float(parts[i+1])
                    elif part == "visits":
                        data["visits"] = int(parts[i+1])
                    elif part == "pv":
                        data["pv"] = parts[i+1:]
                moves.append(data)
        
        return {"moves": moves}
    
    def get_life_death_analysis(self, pos: Position) -> str:
        """获取死活分析结果"""
        # 使用 KataGo 的ownership功能
        # 接近1.0 = 黑活，接近0.0 = 白活，接近0.5 = 未定型
        pass
```

### 2.5 劫争识别模块

```python
class KoDetector:
    """劫争检测器"""
    
    def __init__(self):
        self.position_history: List[np.ndarray] = []
        self.max_history = 100
    
    def is_ko(self, new_board: BoardState) -> bool:
        """判断是否形成劫争"""
        board_hash = self._hash_board(new_board)
        
        # 检查是否与上一手完全相同（恢复原状）
        if len(self.position_history) > 0:
            prev_hash = self.position_history[-1]
            if np.array_equal(board_hash, prev_hash):
                return True
        
        # 记录历史
        self.position_history.append(board_hash)
        if len(self.position_history) > self.max_history:
            self.position_history.pop(0)
        
        return False
    
    def _hash_board(self, board: BoardState) -> np.ndarray:
        """棋盘哈希（用于劫判断）"""
        return board.grid.copy()
    
    def detect_seki(self, board: BoardState, pos: Position) -> bool:
        """检测共活（简化版）"""
        # 共活特征：
        # 1. 双方互为气
        # 2. 无强制手
        # 3. 局面稳定（N手后不变）
        pass
```

### 2.6 唯一解检测系统

```python
class UniqueSolutionDetector:
    """唯一解检测器"""
    
    def __init__(self, katago: KataGoClient):
        self.katago = katago
        self.score_threshold = 0.5  # 目
        self.winrate_threshold = 0.03  # 3%
    
    def is_unique_solution(self, board: BoardState, 
                           target_pos: Position) -> bool:
        """判断是否唯一解"""
        
        # 1. 获取最佳首手
        analysis = self.katago.analyze(board, moves=5)
        best_move = analysis["moves"][0]
        
        # 2. 检查目标是否最佳
        if best_move.get("move") != self._pos_to_move(target_pos):
            return False
        
        # 3. 检查其他候选是否差距足够大
        if len(analysis["moves"]) < 2:
            return True  # 只有一个选择
        
        second_best = analysis["moves"][1]
        
        # 评分差距
        score_gap = abs(
            best_move.get("score_lead", 0) - 
            second_best.get("score_lead", 0)
        )
        
        # 胜率差距
        winrate_gap = abs(
            best_move.get("winrate", 0.5) - 
            second_best.get("winrate", 0.5)
        )
        
        return (
            score_gap < self.score_threshold and 
            winrate_gap < self.winrate_threshold
        )
```

---

## 🏗 三、技术架构设计

### 3.1 系统架构图

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (Tauri + React)                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐     │
│  │  棋盘    │  │  分析    │  │  棋谱    │  │  设置    │     │
│  │  组件    │  │  面板    │  │  管理    │  │  面板    │     │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘     │
│       │             │             │             │           │
│       └─────────────┴─────────────┴─────────────┘           │
│                           │                                  │
│                    Tauri Commands                            │
└───────────────────────────┼───────────────────────────────────┘
                            │ IPC
┌───────────────────────────┼───────────────────────────────────┐
│                    Python Engine                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  棋盘系统    │  │  规则引擎    │  │  KataGo      │      │
│  │  (board.py)  │  │  (rules.py)  │  │  客户端      │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  SGF处理     │  │  死活判定    │  │  唯一解      │      │
│  │  (sgf.py)    │  │  (life.py)   │  │  检测        │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                           │                                  │
│                     SQLite Database                          │
└───────────────────────────┼───────────────────────────────────┘
                            │
                    KataGo GTP Server
```

### 3.2 目录结构

```
life-death-validator/
├── frontend/                    # Tauri + React 前端
│   ├── src/
│   │   ├── components/          # React 组件
│   │   │   ├── Board.tsx        # 棋盘组件
│   │   │   ├── AnalysisPanel.tsx # 分析面板
│   │   │   └── SgfManager.tsx   # 棋谱管理
│   │   ├── hooks/              # 自定义Hooks
│   │   ├── utils/              # 工具函数
│   │   ├── types/              # TypeScript 类型
│   │   └── App.tsx
│   ├── public/
│   └── package.json
│
├── engine/                      # Python 后端引擎
│   ├── src/
│   │   ├── board/              # 棋盘系统
│   │   │   ├── __init__.py
│   │   │   ├── board.py        # 棋盘类
│   │   │   ├── group.py        # 棋块类
│   │   │   └── liberty.py      # 气计算
│   │   ├── rules/              # 规则引擎
│   │   │   ├── __init__.py
│   │   │   ├── capture.py      # 提子逻辑
│   │   │   ├── ko.py           # 劫争检测
│   │   │   └── scoring.py      # 终局计算
│   │   ├── analysis/           # 分析模块
│   │   │   ├── __init__.py
│   │   │   ├── life.py         # 死活判定
│   │   │   ├── unique.py       # 唯一解检测
│   │   │   └── eye.py          # 眼位识别
│   │   ├── sgf/                # SGF处理
│   │   │   ├── __init__.py
│   │   │   └── parser.py       # SGF解析
│   │   ├── katago/             # KataGo集成
│   │   │   ├── __init__.py
│   │   │   └── client.py       # GTP客户端
│   │   └── database/           # 数据库
│   │       ├── __init__.py
│   │       └── store.py        # 棋谱存储
│   ├── tests/                  # 单元测试
│   ├── pyproject.toml
│   └── requirements.txt
│
└── data/                       # 数据目录
    ├── models/                 # KataGo模型
    └── sgf/                   # 棋谱文件
```

### 3.3 核心API设计

```typescript
// Tauri Commands (Python -> Frontend)

interface BoardSize {
  width: 9 | 13 | 19;
}

// 棋盘操作
async function new_game(size: BoardSize): Promise<BoardState>
async function play_move(x: number, y: number, color: 'black' | 'white'): Promise<boolean>
async function undo_move(): Promise<boolean>
async function get_board(): Promise<BoardState>

// SGF操作
async function load_sgf(content: string): Promise<SgfGame>
async function save_sgf(path: string, game: SgfGame): Promise<void>
async function export_sgf(problem_id: number): Promise<string>

// 分析操作
async function analyze_position(): Promise<AnalysisResult>
async function analyze_life_death(pos: Position): Promise<LifeDeathResult>
async function check_unique_solution(pos: Position): Promise<boolean>
async function calculate_difficulty(problem_id: number): Promise<Difficulty>

// 棋谱库
async function search_problems(query: ProblemQuery): Promise<Problem[]>
async function save_problem(problem: Problem): Promise<number>
async function get_problem(problem_id: number): Promise<Problem>
```

---

## 📅 四、详细开发计划

### 4.1 第一阶段：MVP（1-1.5个月）

#### Week 1: 项目初始化
| 任务ID | 任务描述 | 预估时间 | 验收标准 |
|--------|----------|----------|----------|
| T001 | 搭建Tauri + React项目结构 | 4h | `npm create tauri-app` 成功运行 |
| T002 | 配置Python后端环境 | 2h | Python环境就绪 |
| T003 | 实现基础棋盘数据结构 | 8h | Board类完成，支持19路 |
| T004 | 实现落子/提子逻辑 | 8h | 提子正确，无气被提 |
| T005 | 劫争检测 | 4h | 简单劫能检测 |

#### Week 2: SGF + 棋盘渲染
| 任务ID | 任务描述 | 预估时间 | 验收标准 |
|--------|----------|----------|----------|
| T006 | 集成goshp库 | 4h | 能解析SGF文件 |
| T007 | Canvas棋盘渲染 | 8h | 19路棋盘正确显示 |
| T008 | 落子交互 | 4h | 点击落子生效 |
| T009 | SGF导入/导出功能 | 8h | 能保存/加载SGF |

#### Week 3: KataGo接入
| 任务ID | 任务描述 | 预估时间 | 验收标准 |
|--------|----------|----------|----------|
| T010 | 下载KataGo模型 | 2h | 模型文件就绪 |
| T011 | 实现GTP客户端 | 8h | 能发送基本GTP命令 |
| T012 | 局面分析功能 | 8h | 返回候选手和胜率 |
| T013 | 盘面胜负判断 | 4h | 调用KataGo分析 |

#### Week 4: 基本死活判定
| 任务ID | 任务描述 | 预估时间 | 验收标准 |
|--------|----------|----------|----------|
| T014 | 气计算 | 8h | 与KataGo一致 |
| T015 | 眼位检测（简化版） | 8h | 假眼能识别 |
| T016 | 死活结果分类 | 8h | ALIVE/DEAD/SEKI |
| T017 | MVP集成测试 | 4h | 完整流程跑通 |

**MVP交付时间**: 第4周周末

### 4.2 第二阶段：专业验证（2个月）

#### Month 2: 唯一解 + 劫判断
| 任务ID | 任务描述 | 预估时间 |
|--------|----------|----------|
| T018 | 唯一解检测算法 | 16h |
| T019 | 劫循环检测 | 16h |
| T020 | SEKI（共活）判断 | 16h |
| T021 | 难度计算函数 | 16h |

#### Month 3: 优化 + 批量
| 任务ID | 任务描述 | 预估时间 |
|--------|----------|----------|
| T022 | 性能优化（缓存） | 16h |
| T023 | 批量验证 | 16h |
| T024 | 变化树裁剪 | 16h |
| T025 | 数据库完善 | 16h |

### 4.3 第三阶段：优化（2个月）

| 任务ID | 任务描述 | 预估时间 |
|--------|----------|----------|
| T026 | 局部分析优化 | 40h |
| T027 | 小棋盘支持 | 24h |
| T028 | 界面优化 | 40h |
| T029 | 自动化测试 | 24h |

---

## 📊 五、风险评估与应对

### 5.1 技术风险

| 风险 | 概率 | 影响 | 应对方案 |
|------|------|------|----------|
| KataGo接入失败 | 中 | 高 | 先用简化算法作为fallback |
| 劫判断复杂 | 高 | 中 | 限制深度，参考SaboKi实现 |
| 唯一解检测爆算 | 中 | 中 | 限制候选数，设置阈值 |
| 性能不足 | 中 | 高 | 优化缓存，局部分析 |

### 5.2 进度风险

| 风险 | 概率 | 应对方案 |
|------|------|----------|
| UI拖慢进度 | 高 | 简化UI，优先核心算法 |
| 测试不充分 | 中 | 自动化测试 + 经典题集验证 |

---

## ✅ 六、验收标准

### MVP 验收清单
- [ ] 能正确判断死/活（准确率>90%）
- [ ] 能识别SEKI
- [ ] 能识别简单KO
- [ ] 能导出SGF
- [ ] 棋盘交互流畅

### Phase 2 验收清单
- [ ] 唯一解检测准确率>95%
- [ ] 劫判断准确率>90%
- [ ] 难度评分合理
- [ ] 批量验证高效

### 最终验收清单
- [ ] 商业级准确率（>98%）
- [ ] 性能达标（单题<5秒）
- [ ] 完整测试覆盖
- [ ] 文档齐全

---

## 📦 七、依赖清单

### Python依赖
```
numpy>=1.24.0
gosharp>=0.3.0  # 或重写SGF解析
sgfmill>=1.5.0  # 作为备选
```

### 前端依赖
```
react>=18.0.0
@tauri-apps/api>=1.0.0
typescript>=5.0.0
```

### 外部资源
- KataGo模型 (~50MB)
- 经典死活题集

---

**文档状态**: 研究完成
**下一步**: 提交给Devvi审批后，启动Week 1开发

---

*Generated by: Devvi & 阿毛 Research Team*
*Date: 2026-02-25*
