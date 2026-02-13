import React, { useState } from 'react';
import { useGameTimer, TimerConfig } from './useGameTimer';
import { TimerDisplay } from './TimerDisplay';
import { TimerControl } from './TimerControl';
import { TimerUtils } from './useGameTimer';

// 游戏计时器主组件的属性类型
interface GameTimerProps {
  className?: string;
  initialTime?: number; // 初始时间（分钟）
  increment?: number;   // 增量时间（秒）
  byoyomi?: number;     // 读秒时间（秒）
  byoyomiPeriods?: number; // 读秒次数
  compact?: boolean;
  showControls?: boolean;
  onTimerEvent?: (event: string, data?: any) => void;
}

/**
 * 游戏计时器主组件
 * 集成计时器显示和控制功能
 */
export const GameTimer: React.FC<GameTimerProps> = ({
  className = '',
  initialTime = 5, // 默认5分钟
  increment = 0,   // 默认无增量
  byoyomi,
  byoyomiPeriods,
  compact = false,
  showControls = true,
  onTimerEvent,
}) => {
  // 计时器配置
  const timerConfig: TimerConfig = {
    initialTime,
    increment,
    byoyomi,
    byoyomiPeriods,
  };

  const { state, dispatch, getFormattedTimes, getTimerInfo } = useGameTimer(timerConfig);
  const [customTime, setCustomTime] = useState(initialTime);

  // 格式化时间显示
  const formattedTimes = getFormattedTimes();
  const timerInfo = getTimerInfo();

  // 处理配置变更
  const handleConfigChange = (newInitialTime: number) => {
    setCustomTime(newInitialTime);
    dispatch({
      type: 'UPDATE_CONFIG',
      config: {
        ...timerConfig,
        initialTime: newInitialTime,
      },
    });
    onTimerEvent?.('config_change', { initialTime: newInitialTime });
  };

  // 处理计时器事件
  const handleTimerEvent = (action: string) => {
    switch (action) {
      case 'start':
        onTimerEvent?.('timer_start', { currentPlayer: state.currentPlayer });
        break;
      case 'pause':
        onTimerEvent?.('timer_pause', { remainingTime: state.blackTime });
        break;
      case 'resume':
        onTimerEvent?.('timer_resume', { currentPlayer: state.currentPlayer });
        break;
      case 'stop':
        onTimerEvent?.('timer_stop', { finalTime: { black: state.blackTime, white: state.whiteTime } });
        break;
      case 'reset':
        onTimerEvent?.('timer_reset');
        break;
    }
  };

  // 时间快速选择
  const quickTimeOptions = [1, 3, 5, 10, 15, 30]; // 1, 3, 5, 10, 15, 30分钟

  return (
    <div className={`game-timer ${className}`}>
      {/* 计时器显示 */}
      <div className="mb-4">
        <TimerDisplay
          compact={compact}
          blackPlayerName="黑方"
          whitePlayerName="白方"
          showSeconds={!compact}
        />
      </div>

      {/* 当前玩家指示器 */}
      <div className="mb-4 text-center">
        <div className="inline-flex items-center px-4 py-2 rounded-lg font-medium transition-all duration-300"
             style={{
               backgroundColor: timerInfo.currentPlayer === 'black' ? '#1f2937' : '#f3f4f6',
               color: timerInfo.currentPlayer === 'black' ? '#ffffff' : '#1f2937',
               border: timerInfo.isRunning ? '2px solid #3b82f6' : '2px solid transparent'
             }}>
          <span className="text-lg font-bold mr-2">
            {timerInfo.currentPlayer === 'black' ? '●' : '○'}
          </span>
          当前回合: {timerInfo.currentPlayer === 'black' ? '黑方' : '白方'}
        </div>
      </div>

      {/* 时间配置 */}
      {!compact && (
        <div className="mb-4 p-3 bg-gray-50 rounded-lg">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            初始时间配置（分钟）:
          </label>
          <div className="flex items-center space-x-2">
            <input
              type="number"
              min="1"
              max="180"
              value={customTime}
              onChange={(e) => handleConfigChange(parseInt(e.target.value) || 1)}
              className="w-20 px-2 py-1 border border-gray-300 rounded text-center"
            />
            <span className="text-gray-500">分钟</span>
            
            <div className="flex space-x-1 ml-4">
              {quickTimeOptions.map((time) => (
                <button
                  key={time}
                  onClick={() => handleConfigChange(time)}
                  className={`px-2 py-1 text-xs rounded transition-colors ${
                    customTime === time
                      ? 'bg-blue-600 text-white'
                      : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                  }`}
                >
                  {time}分
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* 增量时间配置 */}
      {increment > 0 && !compact && (
        <div className="mb-4 p-3 bg-green-50 rounded-lg border border-green-200">
          <div className="text-sm text-green-800">
            <strong>增量规则:</strong> 每步 {increment} 秒
          </div>
        </div>
      )}

      {/* 读秒配置 */}
      {byoyomi && !compact && (
        <div className="mb-4 p-3 bg-orange-50 rounded-lg border border-orange-200">
          <div className="text-sm text-orange-800">
            <strong>读秒规则:</strong> 最后 {byoyomi} 秒读秒，{byoyomiPeriods} 次机会
          </div>
        </div>
      )}

      {/* 控制按钮 */}
      {showControls && (
        <div className="mb-4">
          <TimerControl onTimerEvent={handleTimerEvent} />
        </div>
      )}

      {/* 状态信息 */}
      <div className="text-center text-sm text-gray-600">
        <div className="flex justify-center space-x-4">
          <div>
            <span className="text-gray-500">黑方用时:</span>
            <span className="font-mono ml-1">{formattedTimes.blackTime}</span>
          </div>
          <div>
            <span className="text-gray-500">白方用时:</span>
            <span className="font-mono ml-1">{formattedTimes.whiteTime}</span>
          </div>
        </div>
        
        {timerInfo.timeDiff > 100 && (
          <div className="mt-2 text-xs text-yellow-600">
            ⚠️ 计时精度检测到延迟，请检查系统性能
          </div>
        )}
      </div>

      {/* 紧急提醒 */}
      {timerInfo.isRunning && (
        <div className="mt-4 text-center">
          {(state.blackTime < 30000 || state.whiteTime < 30000) && (
            <div className="inline-flex items-center px-3 py-2 bg-red-100 border border-red-300 rounded-lg">
              <div className="w-2 h-2 bg-red-500 rounded-full mr-2 animate-pulse"></div>
              <span className="text-red-700 text-sm font-medium">
                ⚠️ 时间即将用完!
              </span>
            </div>
          )}
        </div>
      )}

      {/* 游戏结束提醒 */}
      {timerInfo.isGameOver && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg text-center">
          <div className="text-red-800 font-bold text-lg mb-2">
            🎯 游戏结束！
          </div>
          <div className="text-red-700">
            {timerInfo.blackTimeUp 
              ? '黑方时间用完，白方获胜！' 
              : '白方时间用完，黑方获胜！'
            }
          </div>
        </div>
      )}
    </div>
  );
};

export default GameTimer;