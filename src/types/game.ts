/**
 * 围棋游戏状态类型定义
 */

export interface Position {
  x: number;
  y: number;
}

export interface Stone {
  type: 'normal' | 'ko' | 'last';
  position: Position;
  player: Player;
}

export interface Move {
  x?: number;
  y?: number;
  pass?: boolean;
  player: Player;
}

export interface GameState {
  board: Stone[][];
  currentPlayer: Player;
  moveHistory: Move[];
  capturedStones: {
    black: number;
    white: number;
  };
  lastMove: Move | null;
  koPosition: Position | null;
  isEnded: boolean;
  startTime?: Date;
  endTime?: Date;
}

export interface GameMetadata {
  id?: string;
  title: string;
  blackPlayer: string;
  whitePlayer: string;
  blackRank?: string;
  whiteRank?: string;
  date: string;
  location?: string;
  rules: 'chinese' | 'japanese' | 'korean' | 'ing';
  result?: string;
  handicap?: number;
  komi: number;
  timeLimit?: TimeLimit;
}

export interface TimeLimit {
  main: number; // 主要时间（分钟）
  byoyomi?: number; // 读秒时间（秒）
  byoyomiStones?: number; // 读秒次数
}

export type Player = 'black' | 'white';
export type GameMode = 'play' | 'problem' | 'study' | 'analysis';
export type ToolType = 'arrow' | 'circle' | 'triangle' | 'square' | 'number' | 'freehand';

export interface GameSettings {
  boardSize: number;
  boardTheme: 'classic' | 'modern' | 'minimal' | 'paper';
  stoneTheme: 'classic' | 'modern' | '3d';
  showCoordinates: boolean;
  showHandNumbers: boolean;
  autoSave: boolean;
  soundEnabled: boolean;
  soundVolume: number;
}

export interface PlayerInfo {
  name: string;
  rank?: string;
  avatar?: string;
  timeLeft?: number;
  capturedStones: number;
  isOnline?: boolean;
}

export interface AISettings {
  engine: 'local' | 'cloud';
  difficulty: 'easy' | 'medium' | 'hard' | 'expert';
  analysisDepth: number;
  showHeatmap: boolean;
  showRecommendations: boolean;
}

export interface AudioSettings {
  moveSound: boolean;
  captureSound: boolean;
  timerSound: boolean;
  endGameSound: boolean;
  volume: number;
  moveSoundType: 'traditional' | 'modern' | 'none';
}

export interface UserSettings {
  theme: 'light' | 'dark' | 'auto';
  language: 'zh' | 'en' | 'ja' | 'ko';
  boardSize: number;
  gameMode: GameMode;
  lastUsedTools: ToolType[];
  shortcuts: Record<string, string>;
}

export interface DrawingTool {
  type: ToolType;
  color: string;
  size: number;
  data?: any; // 工具特定的数据
}

export interface DrawingLayer {
  tools: DrawingTool[];
  visible: boolean;
  locked: boolean;
}

export interface GameSession {
  id: string;
  gameId?: string;
  problemId?: string;
  mode: GameMode;
  state: GameState;
  metadata: Partial<GameMetadata>;
  drawingLayers: DrawingLayer[];
  createdAt: Date;
  lastModified: Date;
  autoSave: boolean;
}

// 导出类型别名
export type StoneColor = 'black' | 'white' | 'empty';
export type BoardSize = 9 | 13 | 19;
export type GameResult = 'black' | 'white' | 'draw' | 'invalid';

// 位置相关工具函数
export const getPositionKey = (pos: Position): string => `${pos.x},${pos.y}`;
export const parsePositionKey = (key: string): Position => {
  const [x, y] = key.split(',').map(Number);
  return { x, y };
};

// 棋盘尺寸相关
export const BOARD_SIZES: BoardSize[] = [9, 13, 19];
export const getBoardDimensions = (size: BoardSize): { width: number; height: number } => ({
  width: size,
  height: size
});

// 坐标转换
export const positionToCoordinate = (pos: Position, boardSize: BoardSize): string => {
  const letters = 'ABCDEFGHJKLMNOPQRST'; // 跳过I
  return `${letters[pos.x]}${pos.y + 1}`;
};

export const coordinateToPosition = (coord: string, boardSize: BoardSize): Position => {
  const letters = 'ABCDEFGHJKLMNOPQRST';
  const letter = coord[0].toUpperCase();
  const number = parseInt(coord.slice(1));
  
  return {
    x: letters.indexOf(letter),
    y: number - 1
  };
};// T014 - 在线抓取功能类型定义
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