/**
 * 对弈界面布局组件
 * 实现三栏式布局：左侧黑方信息、中央棋盘、右侧白方信息
 */

import React, { useState, useCallback } from 'react';
import { PlayerInfoPanel, GameInfoPanel } from './PlayerInfoPanel';
import { GameBoard } from './GameBoard';
import { DrawingTools } from './DrawingTools';
import { GameMetadata, GameMode, Player, Stone, ToolType } from '../types/game';

interface GameLayoutProps {
  // 游戏状态
  gameState: any;
  board: Stone[][];
  currentPlayer: Player;
  moveHistory: any[];
  capturedStones: { black: number; white: number };
  
  // 元数据
  metadata: GameMetadata;
  currentMove: number;
  totalMoves: number;
  mode: GameMode;
  
  // 回调函数
  onMove: (x: number, y: number) => void;
  onPass: () => void;
  onUndo: () => void;
  onResign: () => void;
  onDraw: (tool: string, x: number, y: number) => void;
  onViewChange: (view: string) => void;
  onSettings: () => void;
}

export const GameLayout: React.FC<GameLayoutProps> = ({
  gameState,
  board,
  currentPlayer,
  moveHistory,
  capturedStones,
  metadata,
  currentMove,
  totalMoves,
  mode,
  onMove,
  onPass,
  onUndo,
  onResign,
  onDraw,
  onViewChange,
  onSettings
}) => {
  const [currentView, setCurrentView] = useState('classic'); // classic, analysis, broadcast, study
  const [showDrawingTools, setShowDrawingTools] = useState(false);
  const [selectedTool, setSelectedTool] = useState<ToolType>('none');
  const [currentView, setCurrentView] = useState('classic'); // classic, analysis, broadcast, study
  const [showDrawingTools, setShowDrawingTools] = useState(false);
  const [selectedTool, setSelectedTool] = useState('arrow');

  // 获取当前选手信息
  const blackPlayerInfo = {
    name: metadata.blackPlayer || '黑方',
    rank: metadata.blackRank,
    avatar: undefined, // 可以从props传入
    timeLeft: gameState?.timerState?.blackTime || 1800, // 30分钟
    capturedStones: capturedStones.black,
    isOnline: true,
    isActive: currentPlayer === 'black'
  };

  const whitePlayerInfo = {
    name: metadata.whitePlayer || '白方',
    rank: metadata.whiteRank,
    avatar: undefined, // 可以从props传入
    timeLeft: gameState?.timerState?.whiteTime || 1800, // 30分钟
    capturedStones: capturedStones.white,
    isOnline: true,
    isActive: currentPlayer === 'white'
  };

  // 工具栏按钮处理
  const handleToolClick = (tool: string) => {
    setSelectedTool(tool);
    if (tool === 'none') {
      setShowDrawingTools(false);
    } else {
      setShowDrawingTools(true);
    }
  };

  // 视图切换处理
  const handleViewChange = (view: string) => {
    setCurrentView(view);
    onViewChange(view);
  };

  // 渲染中央棋盘区域
  const renderBoardArea = () => {
    const boardClasses = [
      'board-container',
      currentView,
      showDrawingTools ? 'drawing-mode' : ''
    ].join(' ');

    return (
      <div className={boardClasses}>
        {/* 棋盘 */}
        <div className="board-wrapper">
          <GameBoard
            board={board}
            boardSize={19}
            showCoordinates={true}
            currentPlayer={currentPlayer}
            lastMove={gameState?.lastMove || null}
            selectedPosition={gameState?.selectedPosition || null}
            hoveredPosition={gameState?.hoveredPosition || null}
            selectedTool={selectedTool}
            showDrawingTools={showDrawingTools}
            drawingLayer={gameState?.drawingLayer || []}
            onMove={onMove}
            onDraw={onDraw}
            onHover={(x, y) => {}}
            onLeave={() => {}}
            onSelect={(x, y) => {}}
          />
        </div>

        {/* 手数导航条 */}
        <div className="move-navigation">
          <div className="move-controls">
            <button 
              className="move-btn"
              onClick={onUndo}
              disabled={currentMove <= 0}
              title="悔棋 (Ctrl+Z)"
            >
              ↶ 悔棋
            </button>
            <button 
              className="move-btn"
              onClick={onPass}
              title="虚手 (Space)"
            >
              ⏭️ 虚手
            </button>
            <button 
              className="move-btn"
              onClick={onResign}
              title="认输"
            >
              🏁 认输
            </button>
          </div>
          <div className="move-counter">
            第 <span className="current-move">{currentMove}</span> 手 
            {totalMoves > 0 && ` / 共 ${totalMoves} 手`}
          </div>
        </div>
      </div>
    );
  };

  // 渲染工具栏
  const renderToolbar = () => {
    const tools = [
      { id: 'none', icon: '🎯', label: '对弈' },
      { id: 'arrow', icon: '➡️', label: '箭头' },
      { id: 'circle', icon: '⭕', label: '圆圈' },
      { id: 'triangle', icon: '🔺', label: '三角' },
      { id: 'square', icon: '⬜', label: '方框' },
      { id: 'number', icon: '123', label: '数字' },
      { id: 'freehand', icon: '✏️', label: '手绘' }
    ];

    return (
      <div className="toolbar">
        <div className="tool-group">
          {tools.map((tool) => (
            <button
              key={tool.id}
              className={`tool-btn ${selectedTool === tool.id ? 'active' : ''}`}
              onClick={() => handleToolClick(tool.id)}
              title={tool.label}
            >
              <span className="tool-icon">{tool.icon}</span>
              <span className="tool-label">{tool.label}</span>
            </button>
          ))}
        </div>

        <div className="tool-group view-tools">
          <button
            className={`view-btn ${currentView === 'classic' ? 'active' : ''}`}
            onClick={() => handleViewChange('classic')}
            title="经典视图"
          >
            🏛️ 经典
          </button>
          <button
            className={`view-btn ${currentView === 'analysis' ? 'active' : ''}`}
            onClick={() => handleViewChange('analysis')}
            title="分析视图"
          >
            📊 分析
          </button>
          <button
            className={`view-btn ${currentView === 'broadcast' ? 'active' : ''}`}
            onClick={() => handleViewChange('broadcast')}
            title="直播视图"
          >
            📺 直播
          </button>
          <button
            className={`view-btn ${currentView === 'study' ? 'active' : ''}`}
            onClick={() => handleViewChange('study')}
            title="研究视图"
          >
            📚 研究
          </button>
        </div>

        <div className="tool-group">
          <button
            className="tool-btn"
            onClick={() => setShowDrawingTools(!showDrawingTools)}
            title="绘图工具"
          >
            🎨
          </button>
          <button
            className="tool-btn"
            onClick={onSettings}
            title="设置"
          >
            ⚙️
          </button>
        </div>
      </div>
    );
  };

  // 渲染绘图工具面板
  const renderDrawingTools = () => {
    if (!showDrawingTools) return null;

    return (
      <div className="drawing-tools-panel">
        <DrawingTools
          selectedTool={selectedTool}
          onToolChange={setSelectedTool}
          onClose={() => setShowDrawingTools(false)}
        />
      </div>
    );
  };

  // 根据模式调整布局
  const getLayoutClasses = () => {
    const baseClasses = 'game-layout';
    const viewClasses = `view-${currentView}`;
    const modeClasses = `mode-${mode}`;
    
    return `${baseClasses} ${viewClasses} ${modeClasses}`;
  };

  return (
    <div className={getLayoutClasses()}>
      {/* 顶部赛事信息条 */}
      <div className="top-bar">
        <div className="tournament-info">
          <h1 className="tournament-title">
            {metadata.title || '围棋对局'}
          </h1>
          <div className="tournament-meta">
            <span className="tournament-date">
              📅 {new Date(metadata.date).toLocaleDateString('zh-CN')}
            </span>
            {metadata.location && (
              <span className="tournament-location">
                📍 {metadata.location}
              </span>
            )}
            <span className="tournament-rules">
              📋 {metadata.rules === 'chinese' ? '中国规则' : '日本规则'} 
              {metadata.komi > 0 && `, 贴${metadata.komi}子`}
            </span>
          </div>
        </div>
      </div>

      {/* 主要内容区域 */}
      <div className="main-content">
        {/* 左侧栏 - 黑方信息 */}
        <div className="left-sidebar">
          <PlayerInfoPanel
            player="black"
            {...blackPlayerInfo}
            isActive={currentPlayer === 'black'}
            showTimer={true}
            onSettingsClick={onSettings}
          />
        </div>

        {/* 中央区域 - 棋盘 */}
        <div className="center-area">
          {renderBoardArea()}
          {renderToolbar()}
          {renderDrawingTools()}
        </div>

        {/* 右侧栏 - 白方信息 */}
        <div className="right-sidebar">
          <PlayerInfoPanel
            player="white"
            {...whitePlayerInfo}
            isActive={currentPlayer === 'white'}
            showTimer={true}
            onSettingsClick={onSettings}
          />
        </div>
      </div>

      {/* 底部信息条 */}
      <div className="bottom-bar">
        <div className="game-info">
          <GameInfoPanel
            metadata={metadata}
            currentMove={currentMove}
            totalMoves={totalMoves}
            mode={mode}
          />
        </div>
      </div>

      {/* 当前状态指示器 */}
      <div className="status-indicator">
        <div className={`current-player ${currentPlayer}`}>
          {currentPlayer === 'black' ? '⚫ 黑方回合' : '⚪ 白方回合'}
        </div>
        <div className="game-mode">
          {mode === 'play' && '🎯 对弈模式'}
          {mode === 'problem' && '📚 死活题模式'}
          {mode === 'study' && '🔍 研究模式'}
          {mode === 'analysis' && '📊 分析模式'}
        </div>
      </div>
    </div>
  );
};

// 样式定义
export const gameLayoutStyles = `
.game-layout {
  display: grid;
  grid-template-areas:
    "top-bar top-bar top-bar"
    "left-sidebar center-area right-sidebar"
    "bottom-bar bottom-bar bottom-bar";
  grid-template-columns: 250px 1fr 250px;
  grid-template-rows: auto 1fr auto;
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f5f5 0%, #e8e8e8 100%);
}

/* 顶部信息条 */
.top-bar {
  grid-area: top-bar;
  background: rgba(255, 255, 255, 0.95);
  border-bottom: 2px solid #ddd;
  padding: 15px 20px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.tournament-info {
  text-align: center;
}

.tournament-title {
  margin: 0 0 10px 0;
  font-size: 24px;
  font-weight: bold;
  color: #333;
}

.tournament-meta {
  display: flex;
  justify-content: center;
  gap: 20px;
  flex-wrap: wrap;
}

.tournament-date,
.tournament-location,
.tournament-rules {
  font-size: 14px;
  color: #666;
  padding: 4px 8px;
  background: rgba(0, 0, 0, 0.05);
  border-radius: 4px;
}

/* 主要内容区域 */
.main-content {
  grid-area: center-area;
  display: flex;
  position: relative;
}

.left-sidebar {
  grid-area: left-sidebar;
  background: rgba(255, 255, 255, 0.9);
  border-right: 1px solid #ddd;
  padding: 20px;
  overflow-y: auto;
}

.center-area {
  flex: 1;
  position: relative;
  background: rgba(255, 255, 255, 0.8);
}

.right-sidebar {
  grid-area: right-sidebar;
  background: rgba(255, 255, 255, 0.9);
  border-left: 1px solid #ddd;
  padding: 20px;
  overflow-y: auto;
}

/* 底部信息条 */
.bottom-bar {
  grid-area: bottom-bar;
  background: rgba(255, 255, 255, 0.95);
  border-top: 2px solid #ddd;
  padding: 15px 20px;
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.1);
}

.game-info {
  max-width: 600px;
  margin: 0 auto;
}

/* 状态指示器 */
.status-indicator {
  position: fixed;
  top: 20px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 15px;
  z-index: 1000;
  background: rgba(0, 0, 0, 0.8);
  padding: 8px 15px;
  border-radius: 20px;
  color: white;
  font-size: 14px;
  font-weight: bold;
}

.current-player {
  padding: 4px 8px;
  border-radius: 4px;
  background: rgba(255, 255, 255, 0.2);
}

.current-player.black {
  color: #ffffff;
}

.current-player.white {
  color: #000000;
  background: rgba(255, 255, 255, 0.8);
}

.game-mode {
  padding: 4px 8px;
  border-radius: 4px;
  background: rgba(76, 175, 80, 0.8);
}

/* 棋盘容器 */
.board-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px;
}

.board-wrapper {
  position: relative;
  display: inline-block;
}

/* 手数导航 */
.move-navigation {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  background: rgba(255, 255, 255, 0.9);
  border-top: 1px solid #ddd;
}

.move-controls {
  display: flex;
  gap: 10px;
}

.move-btn {
  padding: 8px 12px;
  background: #2196F3;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s;
}

.move-btn:hover {
  background: #1976D2;
  transform: translateY(-1px);
}

.move-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
  transform: none;
}

.move-counter {
  font-size: 14px;
  color: #666;
}

.current-move {
  font-weight: bold;
  color: #333;
}

/* 工具栏 */
.toolbar {
  position: absolute;
  bottom: 80px;
  left: 50%;
  transform: translateX(-50%);
  background: rgba(255, 255, 255, 0.95);
  border-radius: 12px;
  padding: 10px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  display: flex;
  gap: 15px;
  align-items: center;
}

.tool-group {
  display: flex;
  gap: 5px;
  padding: 5px;
  border-radius: 8px;
  background: rgba(0, 0, 0, 0.05);
}

.tool-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 8px;
  background: transparent;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 12px;
  transition: all 0.2s;
  min-width: 50px;
}

.tool-btn:hover {
  background: rgba(0, 0, 0, 0.1);
}

.tool-btn.active {
  background: #2196F3;
  color: white;
}

.tool-icon {
  font-size: 18px;
  margin-bottom: 2px;
}

.tool-label {
  font-size: 10px;
  opacity: 0.8;
}

.view-btn {
  padding: 6px 8px;
  background: transparent;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 12px;
  transition: all 0.2s;
}

.view-btn:hover {
  background: rgba(0, 0, 0, 0.1);
}

.view-btn.active {
  background: #4CAF50;
  color: white;
}

/* 绘图工具面板 */
.drawing-tools-panel {
  position: absolute;
  top: 20px;
  right: 20px;
  background: rgba(255, 255, 255, 0.95);
  border-radius: 12px;
  padding: 15px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  z-index: 1000;
}

/* 视图特定的样式 */
.view-classic .board-container {
  background: linear-gradient(45deg, #f0f0f0 0%, #e0e0e0 100%);
}

.view-analysis .board-container {
  background: linear-gradient(45deg, #e3f2fd 0%, #bbdefb 100%);
}

.view-broadcast .board-container {
  background: linear-gradient(45deg, #fce4ec 0%, #f8bbd0 100%);
}

.view-study .board-container {
  background: linear-gradient(45deg, #f3e5f5 0%, #e1bee7 100%);
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .game-layout {
    grid-template-columns: 200px 1fr 200px;
  }
}

@media (max-width: 768px) {
  .game-layout {
    grid-template-areas:
      "top-bar"
      "center-area"
      "bottom-bar";
    grid-template-columns: 1fr;
    grid-template-rows: auto auto auto;
  }
  
  .left-sidebar,
  .right-sidebar {
    display: none;
  }
  
  .main-content {
    flex-direction: column;
  }
  
  .toolbar {
    position: fixed;
    bottom: 10px;
    left: 10px;
    right: 10px;
    transform: none;
    flex-wrap: wrap;
    max-width: none;
  }
  
  .tool-group {
    flex-wrap: wrap;
  }
  
  .status-indicator {
    top: 10px;
    left: 10px;
    right: 10px;
    transform: none;
    justify-content: center;
  }
}

@media (max-width: 480px) {
  .top-bar .tournament-meta {
    flex-direction: column;
    gap: 5px;
  }
  
  .move-navigation {
    flex-direction: column;
    gap: 10px;
  }
  
  .move-controls {
    justify-content: center;
  }
  
  .tool-btn {
    min-width: 40px;
    padding: 6px;
  }
  
  .tool-label {
    display: none;
  }
}
`;