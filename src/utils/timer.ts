/**
 * 计时器工具函数集合
 * 提供计时器相关的通用功能
 */

import { TimerConfig } from './useGameTimer';

// 时间格式化选项
export interface TimeFormatOptions {
  showMilliseconds?: boolean;
  showHours?: boolean;
  separator?: string;
}

/**
 * 将毫秒时间格式化为可读字符串
 * @param milliseconds 时间（毫秒）
 * @param options 格式化选项
 * @returns 格式化后的时间字符串
 */
export const formatTime = (
  milliseconds: number, 
  options: TimeFormatOptions = {}
): string => {
  const {
    showMilliseconds = true,
    showHours = false,
    separator = ':'
  } = options;

  const totalSeconds = Math.floor(milliseconds / 1000);
  const hours = Math.floor(totalSeconds / 3600);
  const minutes = Math.floor((totalSeconds % 3600) / 60);
  const seconds = totalSeconds % 60;
  const ms = Math.floor((milliseconds % 1000) / 10);

  if (showHours) {
    return `${hours.toString().padStart(2, '0')}${separator}${minutes.toString().padStart(2, '0')}${separator}${seconds.toString().padStart(2, '0')}${showMilliseconds ? `.${ms.toString().padStart(2, '0')}` : ''}`;
  } else {
    return `${minutes.toString().padStart(2, '0')}${separator}${seconds.toString().padStart(2, '0')}${showMilliseconds ? `.${ms.toString().padStart(2, '0')}` : ''}`;
  }
};

/**
 * 格式化简短时间显示（用于棋盘显示）
 * @param milliseconds 时间（毫秒）
 * @returns 格式化后的简短时间字符串
 */
export const formatShortTime = (milliseconds: number): string => {
  const totalSeconds = Math.floor(milliseconds / 1000);
  const minutes = Math.floor(totalSeconds / 60);
  const seconds = totalSeconds % 60;
  
  return `${minutes}:${seconds.toString().padStart(2, '0')}`;
};

/**
 * 将时间字符串转换为毫秒
 * @param timeString 时间字符串（格式：mm:ss 或 mm:ss.SS）
 * @returns 毫秒数
 */
export const parseTimeToMilliseconds = (timeString: string): number => {
  const parts = timeString.split(':');
  if (parts.length !== 2) {
    throw new Error('Invalid time format. Expected format: mm:ss or mm:ss.SS');
  }

  const minutes = parseInt(parts[0]) || 0;
  const secondsPart = parts[1].split('.');
  const seconds = parseInt(secondsPart[0]) || 0;
  const milliseconds = secondsPart.length > 1 ? parseInt(secondsPart[1]) || 0 : 0;

  return (minutes * 60 + seconds) * 1000 + milliseconds * 10;
};

/**
 * 检查时间是否用完
 * @param time 时间（毫秒）
 * @returns 是否用完
 */
export const isTimeUp = (time: number): boolean => {
  return time <= 0;
};

/**
 * 检查是否进入读秒阶段
 * @param time 时间（毫秒）
 * @param byoyomiTime 读秒时间（秒）
 * @returns 是否在读秒阶段
 */
export const isInByoyomi = (time: number, byoyomiTime: number): boolean => {
  if (byoyomiTime <= 0) return false;
  return time > 0 && time <= byoyomiTime * 1000;
};

/**
 * 获取读秒状态
 * @param time 时间（毫秒）
 * @param byoyomiTime 读秒时间（秒）
 * @param byoyomiPeriods 读秒次数
 * @returns 读秒状态信息
 */
export const getByoyomiStatus = (
  time: number, 
  byoyomiTime: number, 
  byoyomiPeriods: number
): {
  isInByoyomi: boolean;
  remainingByoyomi: number;
  byoyomiPeriod: number;
} => {
  if (!isInByoyomi(time, byoyomiTime)) {
    return {
      isInByoyomi: false,
      remainingByoyomi: 0,
      byoyomiPeriod: 0,
    };
  }

  const remainingTime = Math.floor(time / 1000);
  const byoyomiPeriod = Math.ceil((byoyomiTime - remainingTime) / 10);
  
  return {
    isInByoyomi: true,
    remainingByoyomi: remainingTime,
    byoyomiPeriod: Math.min(byoyomiPeriod, byoyomiPeriods),
  };
};

/**
 * 应用时间增量
 * @param time 当前时间（毫秒）
 * @param increment 增量时间（秒）
 * @returns 应用增量后的时间
 */
export const applyIncrement = (time: number, increment: number): number => {
  return Math.max(0, time + (increment * 1000));
};

/**
 * 验证计时器配置
 * @param config 计时器配置
 * @returns 验证结果
 */
export const validateTimerConfig = (config: TimerConfig): {
  isValid: boolean;
  errors: string[];
} => {
  const errors: string[] = [];

  if (config.initialTime <= 0) {
    errors.push('初始时间必须大于0');
  }

  if (config.initialTime > 180) {
    errors.push('初始时间不能超过180分钟');
  }

  if (config.increment < 0) {
    errors.push('增量时间不能为负数');
  }

  if (config.byoyomi !== undefined && config.byoyomi < 0) {
    errors.push('读秒时间不能为负数');
  }

  if (config.byoyomiPeriods !== undefined && config.byoyomiPeriods < 1) {
    errors.push('读秒次数至少为1');
  }

  return {
    isValid: errors.length === 0,
    errors,
  };
};

/**
 * 生成计时器预设配置
 */
export const timerPresets = {
  // 快速对弈
  rapid: {
    initialTime: 3, // 3分钟
    increment: 0,  // 无增量
    name: '快速对弈'
  },
  
  // 标准对弈
  standard: {
    initialTime: 10, // 10分钟
    increment: 0,   // 无增量
    name: '标准对弈'
  },
  
  // 长时对弈
  long: {
    initialTime: 30, // 30分钟
    increment: 0,   // 无增量
    name: '长时对弈'
  },
  
  // 增量对弈
  Fischer: {
    initialTime: 5,  // 5分钟
    increment: 30,   // 每步30秒
    name: '增量对弈'
  },
  
  // 读秒对弈
  byoyomi: {
    initialTime: 10,  // 10分钟
    increment: 0,     // 无增量
    byoyomi: 30,     // 最后30秒读秒
    byoyomiPeriods: 5, // 5次读秒机会
    name: '读秒对弈'
  }
};

/**
 * 获取预设配置
 * @param presetName 预设名称
 * @returns 预设配置或默认配置
 */
export const getPresetConfig = (presetName: keyof typeof timerPresets): TimerConfig => {
  const preset = timerPresets[presetName];
  return {
    initialTime: preset.initialTime,
    increment: preset.increment,
    byoyomi: preset.byoyomi,
    byoyomiPeriods: preset.byoyomiPeriods,
  };
};

/**
 * 计算时间使用率
 * @param usedTime 已使用时间（毫秒）
 * @param totalTime 总时间（毫秒）
 * @returns 使用率（0-100）
 */
export const getTimeUsagePercentage = (usedTime: number, totalTime: number): number => {
  if (totalTime <= 0) return 0;
  return Math.min(100, Math.round((usedTime / totalTime) * 100));
};

/**
 * 获取时间状态样式类名
 * @param time 时间（毫秒）
 * @param totalTime 总时间（毫秒）
 * @returns 样式类名
 */
export const getTimeStatusClassName = (time: number, totalTime: number): string => {
  const usagePercentage = getTimeUsagePercentage(totalTime - time, totalTime);
  
  if (usagePercentage >= 100) {
    return 'text-red-600 font-bold';
  } else if (usagePercentage >= 90) {
    return 'text-orange-600 font-semibold';
  } else if (usagePercentage >= 75) {
    return 'text-yellow-600';
  } else {
    return 'text-green-600';
  }
};

export default {
  formatTime,
  formatShortTime,
  parseTimeToMilliseconds,
  isTimeUp,
  isInByoyomi,
  getByoyomiStatus,
  applyIncrement,
  validateTimerConfig,
  timerPresets,
  getPresetConfig,
  getTimeUsagePercentage,
  getTimeStatusClassName,
};