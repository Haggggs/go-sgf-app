# 围棋开源项目调研报告

*调研时间: 2026-02-28*
*目的: 为未来围棋开发准备公共库*
*工具: OpenCode + GitHub API*

---

## 📊 核心项目排行榜 (OpenCode搜索)

### 🥇 1. Sabaki (⭐ 2,651)
- **仓库**: `SabakiHQ/Sabaki`
- **语言**: JavaScript
- **描述**: An elegant Go board and SGF editor for a more civilized age.
- **适合**: 棋盘UI、SGF编辑 ← **我们在用！**

---

### 🥈 2. KaTrain (⭐ 2,152)
- **仓库**: `sanderland/katrain`
- **语言**: Python
- **描述**: Improve your Baduk skills by training with KataGo!
- **适合**: AI陪练、复盘分析

---

### 🥉 3. online-go.com (⭐ 1,474)
- **仓库**: `online-go/online-go.com`
- **语言**: TypeScript
- **描述**: Source code for the Online-Go.com web interface
- **适合**: 在线围棋平台参考

---

### 4. pachi (⭐ 545)
- **仓库**: `pasky/pachi`
- **语言**: C
- **描述**: A fairly strong Go/Baduk/Weiqi playing program
- **适合**: 围棋引擎参考

---

### 5. goreviewpartner (⭐ 287)
- **仓库**: `pnprog/goreviewpartner`
- **语言**: Python
- **描述**: A tool to help analyse and review your game of go using strong bots.
- **适合**: AI复盘工具

---

### 6. lizgoban (⭐ 196)
- **仓库**: `kaorahi/lizgoban`
- **语言**: JavaScript
- **描述**: Leela Zero & KataGo visualizer
- **适合**: KataGo可视化

---

### 7. besogo (⭐ 131)
- **仓库**: `yewang/besogo`
- **语言**: JavaScript
- **描述**: Embeddable SGF editor/viewer for the game of Go
- **适合**: 轻量级SGF编辑器

---

### 8. tenuki (⭐ 128)
- **仓库**: `aprescott/tenuki`
- **语言**: JavaScript
- **描述**: A web-based go board and JavaScript library
- **适合**: Web棋盘组件

---

### 9. ogatak (⭐ 124)
- **仓库**: `rooklift/ogatak`
- **语言**: JavaScript
- **描述**: KataGo analysis GUI and SGF editor
- **适合**: KataGo分析GUI

---

### 10. Sayuri (⭐ 117)
- **仓库**: `CGLemon/Sayuri`
- **语言**: C++
- **描述**: AlphaZero based engine for the game of Go
- **适合**: AI引擎参考

---

## 💡 适合我们的项目

### 立即可用
| 项目 | 用途 | 状态 |
|------|------|------|
| Sabaki | 棋盘UI | ✅ 已fork |
| KataGo | AI引擎 | 🔄 接入中 |
| tenuki | Web棋盘库 | 📋 待评估 |
| lizgoban | KataGo可视化 | 📋 待评估 |

### 值得研究
- KaTrain (Python架构参考)
- online-go.com (全栈参考)
- goreviewpartner (复盘功能)

---

## 📁 建议保存到公共库

### 需要Clone的项目
```bash
# 棋盘UI
git clone https://github.com/SabakiHQ/Sabaki.git
git clone https://github.com/kaorahi/lizgoban.git
git clone https://github.com/aprescott/tenuki.git

# AI引擎
git clone https://github.com/lightvector/KataGo.git
git clone https://github.com/CGLemon/Sayuri.git
```

---

*持续更新中...*
