// T014 - 在线抓取功能类型定义
export interface ScrapingConfig {
  maxRetries?: number;
  timeout?: number;
  maxConcurrent?: number;
  batchSize?: number;
  retryDelay?: number;
  userAgent?: string;
  rateLimit?: number;
  cacheTimeout?: number;
  headers?: Record<string, string>;
}

export interface ScrapingResult<T = any> {
  success: boolean;
  data?: T;
  error?: string;
  timestamp: number;
  source: string;
  rawData?: any;
}

export interface GameQueryParams {
  playerName?: string;
  dateFrom?: string;
  dateTo?: string;
  tournament?: string;
  result?: string;
  handicap?: number;
  komi?: number;
  page?: number;
  limit?: number;
  [key: string]: any;
}

export interface PlayerInfo {
  name: string;
  rank?: string;
  avatar?: string;
  rating: number;
  gamesPlayed: number;
  winRate: number;
  source: string;
}

export interface GameData {
  id: string;
  sgf: string;
  moves: Array<{
    x: number;
    y: number;
    color: 'black' | 'white';
    moveNumber: number;
  }>;
  metadata: {
    title: string;
    date: string;
    result: string;
    handicap: number;
    komi: number;
    [key: string]: any;
  };
  source: string;
}

export interface GameRecord {
  id: string;
  title: string;
  blackPlayer: string;
  whitePlayer: string;
  date: string;
  result: string;
  handicap: number;
  komi: number;
  url?: string;
  source: string;
  metadata: {
    [key: string]: any;
  };
}