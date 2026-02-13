import React from 'react';
import { useGameTimer, TimerConfig } from './useGameTimer';

// 计时器控制组件的属性类型
interface TimerControlProps {
  className?: string;
  onTimerEvent?: (type: string) => void;
}

/**
 * 游戏计时器控制组件
 * 提供开始、暂停、继续、停止、重置等控制功能
 */
export const TimerControl: React.FC<TimerControlProps> = ({
  className = '',
  onTimerEvent,
}) => {
  const { state, dispatch } = useGameTimer({
    initialTime: 5, // 5分钟
    increment: 0,   // 无增量
  });

  // 按钮点击处理
  const handleButtonClick = (action: string) => {
    dispatch({ type: action.toUpperCase() as any });
    onTimerEvent?.(action);
  };

  // 按钮状态
  const getButtonState = (action: string) => {
    switch (action) {
      case 'start':
        return state.isRunning && !state.isPaused ? 'disabled' : '';
      case 'pause':
        return !state.isRunning || state.isPaused ? 'disabled' : '';
      case 'resume':
        return !state.isPaused ? 'disabled' : '';
      case 'stop':
        return !state.isRunning ? 'disabled' : '';
      case 'reset':
        return '';
      default:
        return '';
    }
  };

  // 按钮样式
  const getButtonClass = (action: string, baseClass = '') => {
    const stateClass = getButtonState(action);
    const isDisabled = stateClass === 'disabled';
    
    return `
      ${baseClass}
      ${stateClass}
      px-4 py-2 rounded-md font-medium transition-all duration-200
      ${isDisabled 
        ? 'bg-gray-300 text-gray-500 cursor-not-allowed' 
        : 'bg-blue-600 text-white hover:bg-blue-700 active:bg-blue-800'
      }
    `;
  };

  return (
    <div className={`timer-control ${className}`}>
      <div className="flex flex-wrap gap-3 justify-center">
        {/* 开始按钮 */}
        <button
          onClick={() => handleButtonClick('start')}
          className={getButtonClass('start', 'min-w-[80px]')}
        >
          开始
        </button>

        {/* 暂停按钮 */}
        <button
          onClick={() => handleButtonClick('pause')}
          className={getButtonClass('pause', 'min-w-[80px]')}
        >
          暂停
        </button>

        {/* 继续按钮 */}
        <button
          onClick={() => handleButtonClick('resume')}
          className={getButtonClass('resume', 'min-w-[80px]')}
        >
          继续
        </button>

        {/* 停止按钮 */}
        <button
          onClick={() => handleButtonClick('stop')}
          className={getButtonClass('stop', 'min-w-[80px] bg-red-600 hover:bg-red-700')}
        >
          停止
        </button>

        {/* 重置按钮 */}
        <button
          onClick={() => handleButtonClick('reset')}
          className="px-4 py-2 min-w-[80px] bg-gray-600 text-white rounded-md font-medium 
                    hover:bg-gray-700 active:bg-gray-800 transition-all duration-200"
        >
          重置
        </button>
      </div>

      {/* 状态显示 */}
      <div className="mt-4 text-center">
        <div className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-gray-100 text-gray-700">
          <div className={`w-2 h-2 rounded-full mr-2 ${
            state.isRunning && !state.isPaused 
              ? 'bg-green-500 animate-pulse' 
              : state.isPaused 
                ? 'bg-yellow-500' 
                : 'bg-gray-400'
          }`}></div>
          {state.isRunning && !state.isPaused && '计时中'}
          {state.isPaused && '已暂停'}
          {!state.isRunning && !state.isPaused && '已停止'}
        </div>
      </div>
    </div>
  );
};

export default TimerControl;