/**
 * T014 - 在线抓取工具函数
 * 提供各种工具函数来支持在线抓取功能
 */

import { GameRecord, GameData, PlayerInfo, ScrapingResult } from '../types/game';

/**
 * 棋谱数据处理工具
 */
export class ScrapingUtils {
  /**
   * 从URL中提取网站类型
   */
  static extractSourceType(url: string): string {
    if (url.includes('weiqi.sj.qq.com') || url.includes('qq.com')) {
      return '腾讯围棋';
    } else if (url.includes('weiqi.fox.aliyun.com') || url.includes('fox.aliyun.com')) {
      return '野狐围棋';
    } else if (url.includes('weiqi.sj.qq.com') || url.includes('sj.qq.com')) {
      return '弈城围棋';
    }
    return '未知网站';
  }

  /**
   * 验证棋谱数据的有效性
   */
  static validateGameRecord(record: GameRecord): boolean {
    const requiredFields = ['id', 'title', 'blackPlayer', 'whitePlayer', 'date'];
    
    for (const field of requiredFields) {
      if (!record[field as keyof GameRecord]) {
        return false;
      }
    }

    // 验证日期格式
    const date = new Date(record.date);
    if (isNaN(date.getTime())) {
      return false;
    }

    return true;
  }

  /**
   * 格式化棋谱标题
   */
  static formatGameTitle(black: string, white: string, tournament?: string): string {
    const players = `${black} vs ${white}`;
    return tournament ? `${tournament} - ${players}` : players;
  }

  /**
   * 计算棋谱复杂度
   */
  static calculateGameComplexity(gameData: GameData): number {
    if (!gameData.moves || gameData.moves.length === 0) {
      return 0;
    }

    const moveCount = gameData.moves.length;
    const uniqueMoves = new Set(gameData.moves.map(move => `${move.x},${move.y}`)).size;
    
    return Math.round((uniqueMoves / moveCount) * 100);
  }

  /**
   * 提取棋谱中的关键信息
   */
  static extractKeyInfo(gameData: GameData): {
    opening: string;
    middleGame: string;
    endGame: string;
    keyMoves: string[];
  } {
    const totalMoves = gameData.moves.length;
    const openingMoves = Math.floor(totalMoves * 0.2);
    const middleGameMoves = Math.floor(totalMoves * 0.6);
    
    const opening = this.getOpeningStyle(gameData.moves.slice(0, openingMoves));
    const middleGame = this.getMiddleGameStyle(gameData.moves.slice(openingMoves, openingMoves + middleGameMoves));
    const endGame = this.getEndGameStyle(gameData.moves.slice(openingMoves + middleGameMoves));
    const keyMoves = this.identifyKeyMoves(gameData.moves);

    return {
      opening,
      middleGame,
      endGame,
      keyMoves
    };
  }

  /**
   * 获取开局风格
   */
  private static getOpeningStyle(moves: any[]): string {
    if (moves.length === 0) return '无';
    
    const corners = moves.filter(move => this.isCorner(move.x, move.y));
    const center = moves.filter(move => this.isCenter(move.x, move.y));
    
    if (corners.length > center.length) {
      return '角部主导';
    } else if (center.length > corners.length) {
      return '中心主导';
    } else {
      return '均衡开局';
    }
  }

  /**
   * 获取中盘风格
   */
  private static getMiddleGameStyle(moves: any[]): string {
    const fightingMoves = moves.filter(move => 
      move.x >= 3 && move.x <= 15 && move.y >= 3 && move.y <= 15
    );
    
    if (fightingMoves.length > moves.length * 0.7) {
      return '战斗型';
    } else if (fightingMoves.length < moves.length * 0.3) {
      return '实地型';
    } else {
      '均衡型';
    }
  }

  /**
   * 获取官子风格
   */
  private static getEndGameStyle(moves: any[]): string {
    const preciseMoves = moves.filter(move => 
      move.x >= 6 && move.x <= 12 && move.y >= 6 && move.y <= 12
    );
    
    if (preciseMoves.length > moves.length * 0.8) {
      return '精细收官';
    } else if (preciseMoves.length < moves.length * 0.3) {
      return '粗略收官';
    } else {
      return '标准收官';
    }
  }

  /**
   * 识别关键手
   */
  private static identifyKeyMoves(moves: any[]): string[] {
    const keyMoves: string[] = [];
    
    // 简化的关键手识别逻辑
    for (let i = 0; i < moves.length; i++) {
      const move = moves[i];
      
      // 天元开局
      if (i === 0 && move.x === 9 && move.y === 9) {
        keyMoves.push(`第${i + 1}手: 天元开局`);
      }
      
      // 星位
      if ([3, 9, 15].includes(move.x) && [3, 9, 15].includes(move.y)) {
        keyMoves.push(`第${i + 1}手: 星位点 ${this.getCoordinate(move.x, move.y)}`);
      }
    }
    
    return keyMoves;
  }

  /**
   * 判断是否为角落
   */
  private static isCorner(x: number, y: number): boolean {
    return (x <= 3 || x >= 15) && (y <= 3 || y >= 15);
  }

  /**
   * 判断是否为中心
   */
  private static isCenter(x: number, y: number): boolean {
    return x >= 6 && x <= 12 && y >= 6 && y <= 12;
  }

  /**
   * 获取坐标字母
   */
  private static getCoordinate(x: number, y: number): string {
    const letters = 'ABCDEFGHJKLMNOPQRST';
    return `${letters[x]}${y + 1}`;
  }
}

/**
 * 数据过滤和排序工具
 */
export class DataFilterUtils {
  /**
   * 按日期范围过滤棋谱
   */
  static filterByDateRange(games: GameRecord[], startDate: string, endDate: string): GameRecord[] {
    const start = new Date(startDate);
    const end = new Date(endDate);
    
    return games.filter(game => {
      const gameDate = new Date(game.date);
      return gameDate >= start && gameDate <= end;
    });
  }

  /**
   * 按选手姓名过滤
   */
  static filterByPlayer(games: GameRecord[], playerName: string): GameRecord[] {
    const lowerName = playerName.toLowerCase();
    
    return games.filter(game => 
      game.blackPlayer.toLowerCase().includes(lowerName) ||
      game.whitePlayer.toLowerCase().includes(lowerName)
    );
  }

  /**
   * 按赛事名称过滤
   */
  static filterByTournament(games: GameRecord[], tournament: string): GameRecord[] {
    const lowerTournament = tournament.toLowerCase();
    
    return games.filter(game => 
      game.metadata.tournament?.toLowerCase().includes(lowerTournament)
    );
  }

  /**
   * 按结果过滤
   */
  static filterByResult(games: GameRecord[], result: string): GameRecord[] {
    return games.filter(game => 
      game.result.toLowerCase().includes(result.toLowerCase())
    );
  }

  /**
   * 多条件组合过滤
   */
  static filterGames(games: GameRecord[], filters: {
    playerName?: string;
    startDate?: string;
    endDate?: string;
    tournament?: string;
    result?: string;
  }): GameRecord[] {
    let filteredGames = [...games];

    if (filters.playerName) {
      filteredGames = this.filterByPlayer(filteredGames, filters.playerName);
    }

    if (filters.startDate && filters.endDate) {
      filteredGames = this.filterByDateRange(filteredGames, filters.startDate, filters.endDate);
    }

    if (filters.tournament) {
      filteredGames = this.filterByTournament(filteredGames, filters.tournament);
    }

    if (filters.result) {
      filteredGames = this.filterByResult(filteredGames, filters.result);
    }

    return filteredGames;
  }

  /**
   * 按日期排序
   */
  static sortByDate(games: GameRecord[], ascending = false): GameRecord[] {
    return [...games].sort((a, b) => {
      const dateA = new Date(a.date);
      const dateB = new Date(b.date);
      return ascending ? dateA.getTime() - dateB.getTime() : dateB.getTime() - dateA.getTime();
    });
  }

  /**
   * 按标题排序
   */
  static sortByTitle(games: GameRecord[], ascending = false): GameRecord[] {
    return [...games].sort((a, b) => {
      return ascending ? 
        a.title.localeCompare(b.title) : 
        b.title.localeCompare(a.title);
    });
  }

  /**
   * 去重棋谱
   */
  static deduplicateGames(games: GameRecord[]): GameRecord[] {
    const seen = new Map();
    
    return games.filter(game => {
      const key = `${game.blackPlayer}_${game.whitePlayer}_${game.date}`;
      
      if (seen.has(key)) {
        return false;
      }
      
      seen.set(key, true);
      return true;
    });
  }
}

/**
 * 性能监控工具
 */
export class PerformanceMonitor {
  private static timings: Map<string, number[]> = new Map();

  /**
   * 记录开始时间
   */
  static start(key: string): void {
    const timings = this.timings.get(key) || [];
    timings.push(Date.now());
    this.timings.set(key, timings);
  }

  /**
   * 记录结束时间并返回耗时
   */
  static end(key: string): number {
    const timings = this.timings.get(key) || [];
    if (timings.length === 0) return 0;

    const startTime = timings.pop();
    this.timings.set(key, timings);
    
    return Date.now() - (startTime || 0);
  }

  /**
   * 获取平均耗时
   */
  static getAverageTime(key: string): number {
    const timings = this.timings.get(key) || [];
    if (timings.length === 0) return 0;

    const sum = timings.reduce((acc, time) => acc + time, 0);
    return sum / timings.length;
  }

  /**
   * 获取性能统计
   */
  static getStats(key: string): {
    count: number;
    average: number;
    min: number;
    max: number;
  } {
    const timings = this.timings.get(key) || [];
    
    if (timings.length === 0) {
      return { count: 0, average: 0, min: 0, max: 0 };
    }

    const average = timings.reduce((acc, time) => acc + time, 0) / timings.length;
    const min = Math.min(...timings);
    const max = Math.max(...timings);

    return {
      count: timings.length,
      average,
      min,
      max
    };
  }
}

export default ScrapingUtils;