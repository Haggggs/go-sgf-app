/**
 * 选手信息组件
 * 实现对弈界面侧边栏的选手信息和比赛元数据
 */

import React from 'react';
import { Player, GameMetadata } from '../types/game';

interface PlayerInfoPanelProps {
  player: Player;
  playerName: string;
  playerRank?: string;
  playerAvatar?: string;
  timeLeft: number;
  capturedStones: number;
  isOnline?: boolean;
  isActive: boolean;
  showTimer?: boolean;
  onSettingsClick?: () => void;
}

interface GameInfoPanelProps {
  metadata: GameMetadata;
  currentMove: number;
  totalMoves: number;
  mode: 'play' | 'problem' | 'study' | 'analysis';
}

export const PlayerInfoPanel: React.FC<PlayerInfoPanelProps> = ({
  player,
  playerName,
  playerRank,
  playerAvatar,
  timeLeft,
  capturedStones,
  isOnline = false,
  isActive,
  showTimer = true,
  onSettingsClick
}) => {
  const formatTime = (seconds: number): string => {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = seconds % 60;
    
    if (hours > 0) {
      return `${hours}:${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    } else {
      return `${minutes}:${secs.toString().padStart(2, '0')}`;
    }
  };

  const getTimeColor = (seconds: number): string => {
    if (seconds > 300) return '#4CAF50'; // 5分钟以上：绿色
    if (seconds > 60) return '#FFA726'; // 1-5分钟：橙色
    if (seconds > 0) return '#EF5350'; // 1分钟以下：红色
    return '#D32F2F'; // 超时：深红色
  };

  const getTimerPercentage = (seconds: number): number => {
    const totalMinutes = 30; // 默认30分钟
    const totalSeconds = totalMinutes * 60;
    return Math.max(0, (seconds / totalSeconds) * 100);
  };

  return (
    <div className={`player-panel ${player} ${isActive ? 'active' : ''} ${isOnline ? 'online' : ''}`}>
      {/* 选手头像 */}
      <div className="player-avatar">
        {playerAvatar ? (
          <img src={playerAvatar} alt={`${playerName}头像`} />
        ) : (
          <div className="avatar-placeholder">
            {player === 'black' ? '⚫' : '⚪'}
          </div>
        )}
        {isOnline && <div className="online-indicator" />}
      </div>

      {/* 选手信息 */}
      <div className="player-info">
        <div className="player-name">{playerName}</div>
        {playerRank && (
          <div className="player-rank">{playerRank}</div>
        )}
        <div className={`player-color ${player}`}>
          {player === 'black' ? '黑方' : '白方'}
        </div>
      </div>

      {/* 计时器 */}
      {showTimer && (
        <div className="player-timer">
          <div className="timer-display" style={{ color: getTimeColor(timeLeft) }}>
            {formatTime(timeLeft)}
          </div>
          <div className="timer-progress">
            <div 
              className="timer-bar"
              style={{ 
                width: `${getTimerPercentage(timeLeft)}%`,
                backgroundColor: getTimeColor(timeLeft)
              }}
            />
          </div>
        </div>
      )}

      {/* 提子数 */}
      <div className="captured-stones">
        <div className="stones-label">提子</div>
        <div className="stones-count">{capturedStones}</div>
      </div>

      {/* 状态指示器 */}
      <div className="player-status">
        {isActive && (
          <div className="current-turn">
            当前回合
          </div>
        )}
        {!isOnline && (
          <div className="offline-status">
            离线
          </div>
        )}
      </div>

      {/* 设置按钮 */}
      {onSettingsClick && (
        <button 
          className="settings-btn"
          onClick={onSettingsClick}
          title="设置"
        >
          ⚙️
        </button>
      )}
    </div>
  );
};

export const GameInfoPanel: React.FC<GameInfoPanelProps> = ({
  metadata,
  currentMove,
  totalMoves,
  mode
}) => {
  const formatDate = (dateString: string): string => {
    return new Date(dateString).toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    });
  };

  const getModeLabel = (mode: string): string => {
    switch (mode) {
      case 'play': return '对弈模式';
      case 'problem': return '死活题模式';
      case 'study': return '研究模式';
      case 'analysis': return '分析模式';
      default: return '未知模式';
    }
  };

  return (
    <div className="game-info-panel">
      {/* 比赛信息 */}
      <div className="game-title">
        <h3>{metadata.title || '未命名对局'}</h3>
      </div>

      <div className="game-details">
        <div className="game-meta">
          <div className="meta-item">
            <span className="meta-label">日期:</span>
            <span className="meta-value">{formatDate(metadata.date)}</span>
          </div>
          
          {metadata.location && (
            <div className="meta-item">
              <span className="meta-label">地点:</span>
              <span className="meta-value">{metadata.location}</span>
            </div>
          )}

          <div className="meta-item">
            <span className="meta-label">规则:</span>
            <span className="meta-value">
              {metadata.rules === 'chinese' ? '中国规则' : 
               metadata.rules === 'japanese' ? '日本规则' :
               metadata.rules === 'korean' ? '韩国规则' : '应氏规则'}
            </span>
          </div>

          <div className="meta-item">
            <span className="meta-label">贴子:</span>
            <span className="meta-value">{metadata.komi}子</span>
          </div>
        </div>

        {/* 手数信息 */}
        <div className="move-info">
          <div className="move-counter">
            <span className="current-move">第 {currentMove} 手</span>
            {totalMoves > 0 && (
              <span className="total-moves">共 {totalMoves} 手</span>
            )}
          </div>
          <div className="move-progress">
            <div 
              className="move-bar"
              style={{ 
                width: totalMoves > 0 ? `${(currentMove / totalMoves) * 100}%` : '0%'
              }}
            />
          </div>
        </div>

        {/* 模式指示器 */}
        <div className="mode-indicator">
          <span className="mode-label">模式:</span>
          <span className="mode-value">{getModeLabel(mode)}</span>
        </div>

        {/* 结果信息 */}
        {metadata.result && (
          <div className="game-result">
            <span className="result-label">结果:</span>
            <span className="result-value">{metadata.result}</span>
          </div>
        )}

        {/* 让子信息 */}
        {metadata.handicap && metadata.handicap > 0 && (
          <div className="handicap-info">
            <span className="handicap-label">让子:</span>
            <span className="handicap-value">{metadata.handicap}子</span>
          </div>
        )}
      </div>
    </div>
  );
};

// 样式定义（CSS模块或内联样式）
export const playerPanelStyles = `
.player-panel {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  border: 2px solid transparent;
  transition: all 0.3s ease;
  min-width: 200px;
}

.player-panel.active {
  border-color: #4CAF50;
  background: rgba(76, 175, 80, 0.1);
  box-shadow: 0 0 20px rgba(76, 175, 80, 0.3);
}

.player-panel.black {
  color: #000000;
}

.player-panel.white {
  color: #FFFFFF;
}

.player-avatar {
  position: relative;
  width: 60px;
  height: 60px;
  margin-bottom: 10px;
}

.player-avatar img {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  border: 3px solid;
}

.player-panel.black .player-avatar img {
  border-color: #000000;
}

.player-panel.white .player-avatar img {
  border-color: #FFFFFF;
}

.avatar-placeholder {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  font-weight: bold;
}

.online-indicator {
  position: absolute;
  top: -5px;
  right: -5px;
  width: 20px;
  height: 20px;
  background: #4CAF50;
  border-radius: 50%;
  border: 3px solid #FFF;
}

.player-info {
  text-align: center;
  margin-bottom: 15px;
}

.player-name {
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 5px;
}

.player-rank {
  font-size: 14px;
  opacity: 0.8;
  margin-bottom: 3px;
}

.player-color {
  font-size: 14px;
  font-weight: 500;
}

.player-timer {
  width: 100%;
  margin-bottom: 15px;
}

.timer-display {
  font-size: 20px;
  font-weight: bold;
  text-align: center;
  margin-bottom: 5px;
  font-family: monospace;
}

.timer-progress {
  width: 100%;
  height: 4px;
  background: rgba(255, 255, 255, 0.3);
  border-radius: 2px;
  overflow: hidden;
}

.timer-bar {
  height: 100%;
  transition: width 1s linear;
  border-radius: 2px;
}

.captured-stones {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 10px;
}

.stones-label {
  font-size: 12px;
  opacity: 0.8;
  margin-bottom: 2px;
}

.stones-count {
  font-size: 24px;
  font-weight: bold;
}

.player-status {
  width: 100%;
  text-align: center;
}

.current-turn {
  display: inline-block;
  padding: 4px 8px;
  background: #4CAF50;
  color: white;
  border-radius: 4px;
  font-size: 12px;
  font-weight: bold;
}

.offline-status {
  display: inline-block;
  padding: 4px 8px;
  background: #9E9E9E;
  color: white;
  border-radius: 4px;
  font-size: 12px;
}

.settings-btn {
  position: absolute;
  top: 10px;
  right: 10px;
  background: none;
  border: none;
  font-size: 16px;
  cursor: pointer;
  padding: 5px;
  border-radius: 4px;
  transition: background 0.2s;
}

.settings-btn:hover {
  background: rgba(255, 255, 255, 0.2);
}

.game-info-panel {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 12px;
  padding: 20px;
  min-width: 300px;
}

.game-title {
  text-align: center;
  margin-bottom: 20px;
}

.game-title h3 {
  margin: 0;
  font-size: 20px;
  font-weight: bold;
}

.game-details {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.meta-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 5px 0;
}

.meta-label {
  font-weight: 500;
  opacity: 0.8;
}

.meta-value {
  font-weight: bold;
}

.move-info {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin: 10px 0;
}

.move-counter {
  text-align: center;
  margin-bottom: 5px;
}

.current-move {
  font-size: 16px;
  font-weight: bold;
}

.total-moves {
  font-size: 12px;
  opacity: 0.8;
  margin-left: 5px;
}

.move-progress {
  width: 100%;
  height: 6px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 3px;
  overflow: hidden;
}

.move-bar {
  height: 100%;
  background: #4CAF50;
  border-radius: 3px;
  transition: width 0.3s ease;
}

.mode-indicator {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  background: rgba(76, 175, 80, 0.2);
  border-radius: 6px;
}

.mode-label {
  font-weight: 500;
}

.mode-value {
  font-weight: bold;
  background: #4CAF50;
  color: white;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.game-result {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  background: rgba(255, 193, 7, 0.2);
  border-radius: 6px;
}

.result-label {
  font-weight: 500;
}

.result-value {
  font-weight: bold;
  color: #FFC107;
}

.handicap-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  background: rgba(156, 39, 176, 0.2);
  border-radius: 6px;
}

.handicap-label {
  font-weight: 500;
}

.handicap-value {
  font-weight: bold;
  color: #9C27B0;
}

@media (max-width: 768px) {
  .player-panel {
    min-width: 150px;
    padding: 15px;
  }
  
  .player-info {
    margin-bottom: 10px;
  }
  
  .timer-display {
    font-size: 16px;
  }
  
  .game-info-panel {
    min-width: 250px;
    padding: 15px;
  }
}
`;