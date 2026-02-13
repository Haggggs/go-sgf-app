import React from 'react';
import { useGameTimer, TimerConfig } from './useGameTimer';
import { TimerUtils } from './useGameTimer';

// 计时器显示组件的属性类型
interface TimerDisplayProps {
  className?: string;
  blackPlayerName?: string;
  whitePlayerName?: string;
  showSeconds?: boolean;
  compact?: boolean;
}

/**
 * 游戏计时器显示组件
 * 显示黑方和白方的计时信息
 */
export const TimerDisplay: React.FC<TimerDisplayProps> = ({
  className = '',
  blackPlayerName = '黑方',
  whitePlayerName = '白方',
  showSeconds = true,
  compact = false,
}) => {
  // 默认计时器配置（5分钟每方）
  const defaultConfig: TimerConfig = {
    initialTime: 5, // 5分钟
    increment: 0,   // 无增量
  };

  const { state, getFormattedTimes, getTimerInfo } = useGameTimer(defaultConfig);

  const formattedTimes = getFormattedTimes();
  const timerInfo = getTimerInfo();

  // 判断哪一方当前在计时
  const isBlackActive = timerInfo.currentPlayer === 'black' && timerInfo.isRunning && !timerInfo.isPaused;
  const isWhiteActive = timerInfo.currentPlayer === 'white' && timerInfo.isRunning && !timerInfo.isPaused;

  // 时间用完的样式
  const getTimeUpClass = (isTimeUp: boolean) => {
    return isTimeUp ? 'text-red-600 font-bold animate-pulse' : '';
  };

  // 当前活动玩家的样式
  const getActiveClass = (isActive: boolean) => {
    return isActive ? 'bg-blue-100 border-blue-500 shadow-md' : '';
  };

  // 紧急时间样式（最后30秒）
  const getUrgentClass = (time: number) => {
    const seconds = Math.floor(time / 1000);
    return seconds <= 30 && seconds > 0 ? 'text-orange-600' : '';
  };

  if (compact) {
    return (
      <div className={`timer-display compact ${className}`}>
        <div className="flex justify-center space-x-4">
          {/* 黑方计时器 */}
          <div className={`text-center ${isBlackActive ? 'scale-110' : ''} transition-transform`}>
            <div className="text-sm font-medium text-gray-600">{blackPlayerName}</div>
            <div className={`text-lg font-mono ${getTimeUpClass(timerInfo.blackTimeUp)} ${getUrgentClass(state.blackTime)}`}>
              {formattedTimes.blackShortTime}
            </div>
          </div>
          
          {/* 分隔符 */}
          <div className="flex items-center text-gray-400">
            <span className="text-2xl">●</span>
          </div>
          
          {/* 白方计时器 */}
          <div className={`text-center ${isWhiteActive ? 'scale-110' : ''} transition-transform`}>
            <div className="text-sm font-medium text-gray-600">{whitePlayerName}</div>
            <div className={`text-lg font-mono ${getTimeUpClass(timerInfo.whiteTimeUp)} ${getUrgentClass(state.whiteTime)}`}>
              {formattedTimes.whiteShortTime}
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className={`timer-display ${className}`}>
      <div className="grid grid-cols-2 gap-4">
        {/* 黑方计时器 */}
        <div 
          className={`p-4 rounded-lg border-2 transition-all duration-200 ${getActiveClass(isBlackActive)}`}
        >
          <div className="flex items-center justify-between mb-2">
            <h3 className={`text-lg font-semibold ${isBlackActive ? 'text-blue-700' : 'text-gray-700'}`}>
              {blackPlayerName}
            </h3>
            {isBlackActive && (
              <div className="flex items-center">
                <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
                <span className="ml-1 text-sm text-green-600">计时中</span>
              </div>
            )}
          </div>
          
          <div className="text-3xl font-mono font-bold text-center mb-1">
            <span className={getTimeUpClass(timerInfo.blackTimeUp)}>
              {showSeconds ? formattedTimes.blackTime : formattedTimes.blackShortTime}
            </span>
          </div>
          
          <div className="text-center text-sm text-gray-500">
            {state.blackTime > 0 ? `剩余: ${TimerUtils.formatShortTime(state.blackTime)}` : '时间用完!'}
          </div>
        </div>

        {/* 白方计时器 */}
        <div 
          className={`p-4 rounded-lg border-2 transition-all duration-200 ${getActiveClass(isWhiteActive)}`}
        >
          <div className="flex items-center justify-between mb-2">
            <h3 className={`text-lg font-semibold ${isWhiteActive ? 'text-blue-700' : 'text-gray-700'}`}>
              {whitePlayerName}
            </h3>
            {isWhiteActive && (
              <div className="flex items-center">
                <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
                <span className="ml-1 text-sm text-green-600">计时中</span>
              </div>
            )}
          </div>
          
          <div className="text-3xl font-mono font-bold text-center mb-1">
            <span className={getTimeUpClass(timerInfo.whiteTimeUp)}>
              {showSeconds ? formattedTimes.whiteTime : formattedTimes.whiteShortTime}
            </span>
          </div>
          
          <div className="text-center text-sm text-gray-500">
            {state.whiteTime > 0 ? `剩余: ${TimerUtils.formatShortTime(state.whiteTime)}` : '时间用完!'}
          </div>
        </div>
      </div>
      
      {/* 游戏状态提示 */}
      {timerInfo.isGameOver && (
        <div className="mt-4 p-3 bg-red-100 border border-red-300 rounded-lg text-center">
          <div className="text-red-700 font-bold">
            ⚠️ 游戏结束！{timerInfo.blackTimeUp ? '黑方' : '白方'}时间用完！
          </div>
        </div>
      )}
      
      {timerInfo.isPaused && !timerInfo.isGameOver && (
        <div className="mt-4 p-3 bg-yellow-100 border border-yellow-300 rounded-lg text-center">
          <div className="text-yellow-700 font-bold">
            ⏸️ 游戏暂停中
          </div>
        </div>
      )}
    </div>
  );
};

export default TimerDisplay;