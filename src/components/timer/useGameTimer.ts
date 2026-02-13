import { useState, useEffect, useCallback, useRef } from 'react';

// 计时器状态类型定义
export interface TimerState {
  isRunning: boolean;
  isPaused: boolean;
  blackTime: number; // 黑方用时（毫秒）
  whiteTime: number; // 白方用时（毫秒）
  currentPlayer: 'black' | 'white';
  lastUpdateTime: number;
}

// 计时器配置类型定义
export interface TimerConfig {
  initialTime: number; // 初始时间（分钟）
  increment: number;   // 增量时间（秒）
  byoyomi?: number;   // 读秒时间（秒，可选）
  byoyomiPeriods?: number; // 读秒次数，可选
}

// 计时器控制事件类型
export type TimerEvent = 
  | { type: 'START' }
  | { type: 'PAUSE' }
  | { type: 'RESUME' }
  | { type: 'STOP' }
  | { type: 'RESET' }
  | { type: 'SWITCH_PLAYER' }
  | { type: 'UPDATE_CONFIG'; config: TimerConfig };

// 计时器工具函数
export class TimerUtils {
  /**
   * 格式化时间为可读字符串
   */
  static formatTime(milliseconds: number): string {
    const totalSeconds = Math.floor(milliseconds / 1000);
    const minutes = Math.floor(totalSeconds / 60);
    const seconds = totalSeconds % 60;
    const ms = Math.floor((milliseconds % 1000) / 10);
    
    return `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}.${ms.toString().padStart(2, '0')}`;
  }

  /**
   * 格式化简短时间显示
   */
  static formatShortTime(milliseconds: number): string {
    const totalSeconds = Math.floor(milliseconds / 1000);
    const minutes = Math.floor(totalSeconds / 60);
    const seconds = totalSeconds % 60;
    
    return `${minutes}:${seconds.toString().padStart(2, '0')}`;
  }

  /**
   * 检查时间是否用完
   */
  static isTimeUp(time: number): boolean {
    return time <= 0;
  }

  /**
   * 检查是否进入读秒阶段
   */
  static isInByoyomi(time: number, byoyomiTime: number): boolean {
    return time > 0 && time <= byoyomiTime * 1000;
  }

  /**
   * 创建初始计时器状态
   */
  static createInitialState(config: TimerConfig): TimerState {
    const initialTimeMs = config.initialTime * 60 * 1000;
    
    return {
      isRunning: false,
      isPaused: false,
      blackTime: initialTimeMs,
      whiteTime: initialTimeMs,
      currentPlayer: 'black',
      lastUpdateTime: Date.now(),
    };
  }

  /**
   * 应用时间增量
   */
  static applyIncrement(time: number, increment: number): number {
    return time + (increment * 1000);
  }

  /**
   * 计算时间差
   */
  static calculateTimeDiff(lastUpdate: number, currentTime: number): number {
    return currentTime - lastUpdate;
  }
}

// 计时器Hook
export const useGameTimer = (initialConfig: TimerConfig) => {
  const [state, setState] = useState<TimerState>(() => 
    TimerUtils.createInitialState(initialConfig)
  );
  
  const [config, setConfig] = useState<TimerConfig>(initialConfig);
  const animationRef = useRef<number>();
  const lastUpdateRef = useRef<number>(Date.now());

  // 更新计时器状态的通用函数
  const updateTimerState = useCallback((newState: Partial<TimerState>) => {
    setState(prev => ({ ...prev, ...newState }));
  }, []);

  // 处理计时器事件
  const dispatch = useCallback((event: TimerEvent) => {
    switch (event.type) {
      case 'START':
        if (!state.isRunning && !state.isPaused) {
          lastUpdateRef.current = Date.now();
          updateTimerState({
            isRunning: true,
            isPaused: false,
            lastUpdateTime: Date.now(),
          });
          
          // 启动动画循环
          const updateLoop = () => {
            if (state.isRunning && !state.isPaused) {
              const now = Date.now();
              const timeDiff = TimerUtils.calculateTimeDiff(lastUpdateRef.current, now);
              
              // 更新当前玩家时间
              setState(prev => {
                const currentPlayerTime = prev.currentPlayer === 'black' 
                  ? prev.blackTime - timeDiff 
                  : prev.whiteTime - timeDiff;
                
                return {
                  ...prev,
                  [prev.currentPlayer === 'black' ? 'blackTime' : 'whiteTime']: currentPlayerTime,
                  lastUpdateTime: now,
                };
              });
              
              lastUpdateRef.current = now;
            }
            
            animationRef.current = requestAnimationFrame(updateLoop);
          };
          
          animationRef.current = requestAnimationFrame(updateLoop);
        }
        break;

      case 'PAUSE':
        if (state.isRunning && !state.isPaused) {
          cancelAnimationFrame(animationRef.current!);
          updateTimerState({
            isPaused: true,
            isRunning: false,
          });
        }
        break;

      case 'RESUME':
        if (state.isPaused) {
          lastUpdateRef.current = Date.now();
          updateTimerState({
            isPaused: false,
            isRunning: true,
          });
          
          // 重新启动动画循环
          const updateLoop = () => {
            if (state.isRunning && !state.isPaused) {
              const now = Date.now();
              const timeDiff = TimerUtils.calculateTimeDiff(lastUpdateRef.current, now);
              
              setState(prev => {
                const currentPlayerTime = prev.currentPlayer === 'black' 
                  ? prev.blackTime - timeDiff 
                  : prev.whiteTime - timeDiff;
                
                return {
                  ...prev,
                  [prev.currentPlayer === 'black' ? 'blackTime' : 'whiteTime']: currentPlayerTime,
                  lastUpdateTime: now,
                };
              });
              
              lastUpdateRef.current = now;
            }
            
            animationRef.current = requestAnimationFrame(updateLoop);
          };
          
          animationRef.current = requestAnimationFrame(updateLoop);
        }
        break;

      case 'STOP':
        cancelAnimationFrame(animationRef.current!);
        updateTimerState({
          isRunning: false,
          isPaused: false,
        });
        break;

      case 'RESET':
        cancelAnimationFrame(animationRef.current!);
        setState(TimerUtils.createInitialState(config));
        break;

      case 'SWITCH_PLAYER':
        setState(prev => ({
          ...prev,
          currentPlayer: prev.currentPlayer === 'black' ? 'white' : 'black',
          lastUpdateTime: Date.now(),
        }));
        break;

      case 'UPDATE_CONFIG':
        setConfig(event.config);
        setState(TimerUtils.createInitialState(event.config));
        break;
    }
  }, [state, config, updateTimerState]);

  // 清理动画帧
  useEffect(() => {
    return () => {
      if (animationRef.current) {
        cancelAnimationFrame(animationRef.current);
      }
    };
  }, []);

  // 获取格式化的时间显示
  const getFormattedTimes = useCallback(() => {
    return {
      blackTime: TimerUtils.formatTime(state.blackTime),
      whiteTime: TimerUtils.formatTime(state.whiteTime),
      blackShortTime: TimerUtils.formatShortTime(state.blackTime),
      whiteShortTime: TimerUtils.formatShortTime(state.whiteTime),
    };
  }, [state.blackTime, state.whiteTime]);

  // 获取计时器状态信息
  const getTimerInfo = useCallback(() => {
    const isBlackTimeUp = TimerUtils.isTimeUp(state.blackTime);
    const isWhiteTimeUp = TimerUtils.isTimeUp(state.whiteTime);
    
    return {
      isRunning: state.isRunning,
      isPaused: state.isPaused,
      currentPlayer: state.currentPlayer,
      blackTimeUp: isBlackTimeUp,
      whiteTimeUp: isWhiteTimeUp,
      isGameOver: isBlackTimeUp || isWhiteTimeUp,
      timeDiff: TimerUtils.calculateTimeDiff(state.lastUpdateTime, Date.now()),
    };
  }, [state]);

  return {
    state,
    dispatch,
    config,
    getFormattedTimes,
    getTimerInfo,
  };
};

export default useGameTimer;