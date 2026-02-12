/**
 * 计时器服务
 * 实现绝对时间、读秒制、费舍尔计时等多种计时模式
 */

import { GameState, Player, TimeLimit } from '../types/game';

export interface TimerService {
  // 计时控制
  startTimer(): void;
  pauseTimer(): void;
  resumeTimer(): void;
  stopTimer(): void;
  switchTurn(): void;
  
  // 时间管理
  getTimeLeft(player: Player): number;
  updateTime(player: Player, timeUsed: number): void;
  
  // 报时功能
  enableReporting(): void;
  disableReporting(): void;
  isReportingEnabled(): boolean;
  
  // 状态查询
  getTimerState(): TimerState;
  isTimeUp(player: Player): boolean;
  getTimePercentage(player: Player): number;
  
  // 设置
  setTimeLimit(limit: TimeLimit): void;
  setByoyomiSettings(seconds: number, stones: number): void;
  
  // 事件
  onTimeUp?: (player: Player) => void;
  onWarning?: (type: 'main' | 'byoyomi', timeLeft: number) => void;
  onByoyomiStart?: () => void;
  onReporting?: (type: 'minute' | 'warning' | 'byoyomi', timeLeft: number) => void;
}

export interface TimerState {
  isRunning: boolean;
  isPaused: boolean;
  currentPlayer: Player;
  blackTime: number;
  whiteTime: number;
  byoyomi: {
    black: ByoyomiState;
    white: ByoyomiState;
  };
  mode: 'absolute' | 'byoyomi' | 'fischer';
  lastUpdate: Date;
}

export interface ByoyomiState {
  timeLeft: number;
  stonesLeft: number;
  isActive: boolean;
}

export class GameTimer implements TimerService {
  private timer: NodeJS.Timeout | null = null;
  private interval: NodeJS.Timeout | null = null;
  private timeLimit: TimeLimit;
  private isReportingEnabled: boolean = true;
  private lastUpdateTime: Date;
  
  public blackTime: number = 0;
  public whiteTime: number = 0;
  public currentPlayer: Player = 'black';
  
  public byoyomi = {
    black: { timeLeft: 0, stonesLeft: 0, isActive: false },
    white: { timeLeft: 0, stonesLeft: 0, isActive: false }
  };
  
  public mode: 'absolute' | 'byoyomi' | 'fischer' = 'absolute';
  
  // 事件回调
  public onTimeUp?: (player: Player) => void;
  public onWarning?: (type: 'main' | 'byoyomi', timeLeft: number) => void;
  public onByoyomiStart?: () => void;
  public onReporting?: (type: 'minute' | 'warning' | 'byoyomi', timeLeft: number) => void;
  
  constructor(limit: TimeLimit, komi: number = 0) {
    this.timeLimit = limit;
    this.lastUpdateTime = new Date();
    
    // 初始化时间
    this.blackTime = limit.main * 60; // 转换为秒
    this.whiteTime = (limit.main * 60) + komi;
    
    // 如果有读秒设置
    if (limit.byoyomi && limit.byoyomiStones) {
      this.byoyomi.black = {
        timeLeft: limit.byoyomi,
        stonesLeft: limit.byoyomiStones,
        isActive: false
      };
      this.byoyomi.white = {
        timeLeft: limit.byoyomi,
        stonesLeft: limit.byoyomiStones,
        isActive: false
      };
    }
  }
  
  /**
   * 开始计时
   */
  startTimer(): void {
    if (this.timer) return;
    
    this.timer = setInterval(() => {
      this.updateTime();
    }, 1000);
    
    this.lastUpdateTime = new Date();
    this.triggerReporting('minute', this.getTimeLeft(this.currentPlayer));
  }
  
  /**
   * 暂停计时
   */
  pauseTimer(): void {
    if (this.timer) {
      clearInterval(this.timer);
      this.timer = null;
    }
    if (this.interval) {
      clearInterval(this.interval);
      this.interval = null;
    }
  }
  
  /**
   * 恢复计时
   */
  resumeTimer(): void {
    if (!this.timer) {
      this.startTimer();
    }
  }
  
  /**
   * 停止计时
   */
  stopTimer(): void {
    this.pauseTimer();
    this.resetTimes();
  }
  
  /**
   * 切换回合
   */
  switchTurn(): void {
    const oldPlayer = this.currentPlayer;
    this.currentPlayer = this.currentPlayer === 'black' ? 'white' : 'black';
    
    // 如果进入读秒模式
    if (this.timeLimit.byoyomi && this.byoyomi[oldPlayer].isActive) {
      this.byoyomi[oldPlayer].stonesLeft--;
      if (this.byoyomi[oldPlayer].stonesLeft <= 0) {
        // 读秒次数用完，进入下一分钟
        this.byoyomi[oldPlayer].isActive = false;
        this.byoyomi[oldPlayer].timeLeft = this.timeLimit.byoyomi!;
      }
    }
    
    // 触发报时
    this.triggerReporting('minute', this.getTimeLeft(this.currentPlayer));
  }
  
  /**
   * 更新时间
   */
  private updateTime(): void {
    const now = new Date();
    const elapsed = Math.floor((now.getTime() - this.lastUpdateTime.getTime()) / 1000);
    
    if (this.byoyomi[this.currentPlayer].isActive) {
      // 读秒模式
      this.byoyomi[this.currentPlayer].timeLeft -= elapsed;
      
      // 检查读秒是否超时
      if (this.byoyomi[this.currentPlayer].timeLeft <= 0) {
        this.handleTimeUp(this.currentPlayer);
        return;
      }
      
      // 读秒报时
      if (this.byoyomi[this.currentPlayer].timeLeft <= 10) {
        this.triggerReporting('byoyomi', this.byoyomi[this.currentPlayer].timeLeft);
      }
    } else {
      // 主要时间模式
      if (this.mode === 'absolute') {
        const timeLeft = this.getTimeLeft(this.currentPlayer);
        if (timeLeft > elapsed) {
          this.updateTimeByPlayer(this.currentPlayer, elapsed);
        } else {
          this.handleTimeUp(this.currentPlayer);
          return;
        }
      } else if (this.mode === 'fischer') {
        // 费舍尔计时：每步增加时间
        this.updateTimeByPlayer(this.currentPlayer, elapsed);
      }
    }
    
    this.lastUpdateTime = now;
    
    // 检查警告时间
    this.checkWarnings();
  }
  
  /**
   * 更新指定玩家的时间
   */
  private updateTimeByPlayer(player: Player, amount: number): void {
    if (player === 'black') {
      this.blackTime = Math.max(0, this.blackTime - amount);
    } else {
      this.whiteTime = Math.max(0, this.whiteTime - amount);
    }
  }
  
  /**
   * 处理超时
   */
  private handleTimeUp(player: Player): void {
    this.pauseTimer();
    
    if (this.onTimeUp) {
      this.onTimeUp(player);
    }
    
    // 重置状态
    this.byoyomi[player].isActive = false;
  }
  
  /**
   * 检查警告时间
   */
  private checkWarnings(): void {
    const currentPlayerTime = this.getTimeLeft(this.currentPlayer);
    
    // 主要时间警告
    if (currentPlayerTime <= 300) { // 5分钟
      if (currentPlayerTime <= 60) { // 1分钟
        this.triggerWarning('main', currentPlayerTime);
      }
    }
    
    // 读秒警告
    if (this.byoyomi[this.currentPlayer].isActive) {
      if (this.byoyomi[this.currentPlayer].timeLeft <= 10) {
        this.triggerWarning('byoyomi', this.byoyomi[this.currentPlayer].timeLeft);
      }
    }
  }
  
  /**
   * 触发警告事件
   */
  private triggerWarning(type: 'main' | 'byoyomi', timeLeft: number): void {
    if (this.onWarning) {
      this.onWarning(type, timeLeft);
    }
  }
  
  /**
   * 触发报时事件
   */
  private triggerReporting(type: 'minute' | 'warning' | 'byoyomi', timeLeft: number): void {
    if (this.isReportingEnabled && this.onReporting) {
      this.onReporting(type, timeLeft);
    }
  }
  
  /**
   * 获取剩余时间
   */
  getTimeLeft(player: Player): number {
    if (this.byoyomi[player].isActive) {
      return this.byoyomi[player].timeLeft;
    } else {
      return player === 'black' ? this.blackTime : this.whiteTime;
    }
  }
  
  /**
   * 更新指定玩家的时间
   */
  updateTime(player: Player, timeUsed: number): void {
    this.updateTimeByPlayer(player, timeUsed);
  }
  
  /**
   * 启用报时
   */
  enableReporting(): void {
    this.isReportingEnabled = true;
  }
  
  /**
   * 禁用报时
   */
  disableReporting(): void {
    this.isReportingEnabled = false;
  }
  
  /**
   * 检查报时是否启用
   */
  isReportingEnabled(): boolean {
    return this.isReportingEnabled;
  }
  
  /**
   * 获取计时器状态
   */
  getTimerState(): TimerState {
    return {
      isRunning: this.timer !== null,
      isPaused: this.timer === null && this.interval === null,
      currentPlayer: this.currentPlayer,
      blackTime: this.blackTime,
      whiteTime: this.whiteTime,
      byoyomi: this.byoyomi,
      mode: this.mode,
      lastUpdate: this.lastUpdateTime
    };
  }
  
  /**
   * 检查是否超时
   */
  isTimeUp(player: Player): boolean {
    return this.getTimeLeft(player) <= 0;
  }
  
  /**
   * 获取时间百分比
   */
  getTimePercentage(player: Player): number {
    const timeLeft = this.getTimeLeft(player);
    const totalTime = this.timeLimit.main * 60;
    return Math.max(0, (timeLeft / totalTime) * 100);
  }
  
  /**
   * 设置时间限制
   */
  setTimeLimit(limit: TimeLimit): void {
    this.timeLimit = limit;
    this.resetTimes();
  }
  
  /**
   * 设置读秒设置
   */
  setByoyomiSettings(seconds: number, stones: number): void {
    this.timeLimit.byoyomi = seconds;
    this.timeLimit.byoyomiStones = stones;
    
    this.byoyomi.black = {
      timeLeft: seconds,
      stonesLeft: stones,
      isActive: false
    };
    this.byoyomi.white = {
      timeLeft: seconds,
      stonesLeft: stones,
      isActive: false
    };
  }
  
  /**
   * 重置时间
   */
  private resetTimes(): void {
    this.blackTime = this.timeLimit.main * 60;
    this.whiteTime = this.timeLimit.main * 60;
    
    if (this.timeLimit.byoyomi && this.timeLimit.byoyomiStones) {
      this.byoyomi.black = {
        timeLeft: this.timeLimit.byoyomi,
        stonesLeft: this.timeLimit.byoyomiStones,
        isActive: false
      };
      this.byoyomi.white = {
        timeLeft: this.timeLimit.byoyomi,
        stonesLeft: this.timeLimit.byoyomiStones,
        isActive: false
      };
    }
  }
  
  /**
   * 切换计时模式
   */
  setMode(mode: 'absolute' | 'byoyomi' | 'fischer'): void {
    this.mode = mode;
    this.pauseTimer();
    this.resetTimes();
  }
  
  /**
   * 进入读秒模式
   */
  enterByoyomi(player: Player): void {
    if (this.timeLimit.byoyomi && this.timeLimit.byoyomiStones) {
      this.byoyomi[player].isActive = true;
      this.byoyomi[player].timeLeft = this.timeLimit.byoyomi;
      this.byoyomi[player].stonesLeft = this.timeLimit.byoyomiStones;
      
      if (this.onByoyomiStart) {
        this.onByoyomiStart();
      }
      
      this.triggerReporting('byoyomi', this.byoyomi[player].timeLeft);
    }
  }
  
  /**
   * 格式化时间显示
   */
  formatTime(seconds: number): string {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = seconds % 60;
    
    if (hours > 0) {
      return `${hours}:${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    } else {
      return `${minutes}:${secs.toString().padStart(2, '0')}`;
    }
  }
  
  /**
   * 格式化读秒时间
   */
  formatByoyomiTime(seconds: number, stonesLeft: number): string {
    const timeStr = this.formatTime(seconds);
    return `${timeStr} (${stonesLeft})`;
  }
}