/**
 * T014 - 集成在线抓取服务
 * 整合所有抓取功能到统一的接口
 */

import { GameRecord, PlayerInfo, GameData, GameQueryParams, ScrapingResult } from '../types/game';
import { OnlineScrapingService } from './onlineScraping';

/**
 * 集成抓取服务接口
 */
export interface IntegratedScrapingService {
  // 搜索功能
  searchGames(params: GameQueryParams): Promise<ScrapingResult<GameRecord[]>>;
  getGame(gameId: string, source?: string): Promise<ScrapingResult<GameData>>;
  searchPlayers(query: string, source?: string): Promise<ScrapingResult<PlayerInfo[]>>;
  
  // URL抓取
  scrapeGameFromUrl(url: string): Promise<ScrapingResult<GameData>>;
  
  // 批量处理
  batchSearchGames(paramsList: GameQueryParams[]): Promise<ScrapingResult<GameRecord[]>[]>;
  batchGetGames(gameIds: Array<{ id: string; source?: string }>): Promise<ScrapingResult<GameData>[]>;
  
  // 健康检查
  healthCheck(): Promise<boolean>;
  getServiceStatus(): ScrapingResult<any>;
}

/**
 * T014 - 集成在线抓取服务实现
 */
export class IntegratedOnlineScrapingService implements IntegratedScrapingService {
  private scrapingService: OnlineScrapingService;

  constructor() {
    this.scrapingService = new OnlineScrapingService({
      maxRetries: 3,
      timeout: 15000,
      maxConcurrent: 5,
      batchSize: 50
    });
  }

  /**
   * 搜索棋谱
   */
  async searchGames(params: GameQueryParams): Promise<ScrapingResult<GameRecord[]>> {
    try {
      // 首先尝试多源搜索
      const multiSourceResult = await this.scrapingService.searchGames(params);
      
      if (multiSourceResult.success) {
        return {
          success: true,
          data: this.deduplicateGames(multiSourceResult.data),
          timestamp: Date.now(),
          source: 'multi-source-search'
        };
      }

      // 如果多源搜索失败，尝试单源搜索
      return await this.fallbackSearch(params);

    } catch (error) {
      return {
        success: false,
        error: error instanceof Error ? error.message : 'Search failed',
        timestamp: Date.now(),
        source: 'integrated-search'
      };
    }
  }

  /**
   * 获取棋谱详情
   */
  async getGame(gameId: string, source?: string): Promise<ScrapingResult<GameData>> {
    if (!source) {
      // 如果没有指定来源，尝试从ID中推断
      const sourcePrefix = gameId.split('_')[0];
      source = this.inferSourceFromPrefix(sourcePrefix);
    }

    return this.scrapingService.getGame(gameId, source);
  }

  /**
   * 搜索玩家信息
   */
  async searchPlayers(query: string, source?: string): Promise<ScrapingResult<PlayerInfo[]>> {
    if (!source) {
      source = '弈城围棋'; // 默认来源
    }

    const result = await this.scrapingService.searchPlayers(query, source);
    
    if (!result.success) {
      // 如果默认搜索失败，尝试其他来源
      const fallbackSources = ['野狐围棋', '腾讯围棋'];
      for (const fallbackSource of fallbackSources) {
        const fallbackResult = await this.scrapingService.searchPlayers(query, fallbackSource);
        if (fallbackResult.success) {
          return fallbackResult;
        }
      }
    }

    return result;
  }

  /**
   * 从URL抓取棋谱
   */
  async scrapeGameFromUrl(url: string): Promise<ScrapingResult<GameData>> {
    return this.scrapingService.scrapeGameFromUrl(url);
  }

  /**
   * 批量搜索棋谱
   */
  async batchSearchGames(paramsList: GameQueryParams[]): Promise<ScrapingResult<GameRecord[]>[]> {
    const batchSize = 3; // 限制并发数
    const results: ScrapingResult<GameRecord[]>[] = [];

    for (let i = 0; i < paramsList.length; i += batchSize) {
      const batch = paramsList.slice(i, i + batchSize);
      const batchPromises = batch.map(params => this.searchGames(params));
      
      const batchResults = await Promise.allSettled(batchPromises);
      batchResults.forEach(result => {
        if (result.status === 'fulfilled') {
          results.push(result.value);
        } else {
          results.push({
            success: false,
            error: result.reason instanceof Error ? result.reason.message : 'Batch search failed',
            timestamp: Date.now(),
            source: 'batch-search'
          });
        }
      });

      // 批次间延迟
      if (i + batchSize < paramsList.length) {
        await new Promise(resolve => setTimeout(resolve, 1000));
      }
    }

    return results;
  }

  /**
   * 批量获取棋谱
   */
  async batchGetGames(gameIds: Array<{ id: string; source?: string }>): Promise<ScrapingResult<GameData>[]> {
    const batchSize = 3;
    const results: ScrapingResult<GameData>[] = [];

    for (let i = 0; i < gameIds.length; i += batchSize) {
      const batch = gameIds.slice(i, i + batchSize);
      const batchPromises = batch.map(({ id, source }) => this.getGame(id, source));
      
      const batchResults = await Promise.allSettled(batchPromises);
      batchResults.forEach(result => {
        if (result.status === 'fulfilled') {
          results.push(result.value);
        } else {
          results.push({
            success: false,
            error: result.reason instanceof Error ? result.reason.message : 'Batch get failed',
            timestamp: Date.now(),
            source: 'batch-get'
          });
        }
      });

      if (i + batchSize < gameIds.length) {
        await new Promise(resolve => setTimeout(resolve, 1000));
      }
    }

    return results;
  }

  /**
   * 健康检查
   */
  async healthCheck(): Promise<boolean> {
    return this.scrapingService.healthCheck();
  }

  /**
   * 获取服务状态
   */
  async getServiceStatus(): ScrapingResult<any> {
    try {
      const health = await this.healthCheck();
      const version = await this.scrapingService.getVersion();
      
      return {
        success: true,
        data: {
          service: 'integrated-online-scraping',
          version: version.data,
          health: health ? 'healthy' : 'unhealthy',
          supportedSources: ['弈城围棋', '野狐围棋', '腾讯围棋'],
          features: [
            'multi-source-search',
            'game-detail-retrieval',
            'player-search',
            'url-scraping',
            'batch-processing',
            'duplicate-deduplication'
          ]
        },
        timestamp: Date.now(),
        source: 'service-status'
      };
    } catch (error) {
      return {
        success: false,
        error: error instanceof Error ? error.message : 'Failed to get service status',
        timestamp: Date.now(),
        source: 'service-status'
      };
    }
  }

  /**
   * 从前缀推断数据源
   */
  private inferSourceFromPrefix(prefix: string): string {
    const sourceMap: Record<string, string> = {
      'yx': '弈城围棋',
      'yh': '野狐围棋',
      'tx': '腾讯围棋'
    };

    return sourceMap[prefix] || '弈城围棋';
  }

  /**
   * 去重游戏数据
   */
  private deduplicateGames(games: GameRecord[]): GameRecord[] {
    const seen = new Set();
    return games.filter(game => {
      const key = `${game.blackPlayer}_${game.whitePlayer}_${game.date}`;
      if (seen.has(key)) {
        return false;
      }
      seen.add(key);
      return true;
    });
  }

  /**
   * 回退搜索策略
   */
  private async fallbackSearch(params: GameQueryParams): Promise<ScrapingResult<GameRecord[]>> {
    const sources = ['弈城围棋', '野狐围棋', '腾讯围棋'];
    const allResults: GameRecord[] = [];

    for (const source of sources) {
      try {
        const result = await this.scrapingService.searchGames(params, [source]);
        if (result.success && result.data.length > 0) {
          allResults.push(...result.data);
        }
      } catch (error) {
        console.warn(`Fallback search failed for ${source}:`, error);
      }
    }

    return {
      success: allResults.length > 0,
      data: this.deduplicateGames(allResults),
      timestamp: Date.now(),
      source: 'fallback-search'
    };
  }
}

// 创建默认实例
export const integratedScrapingService = new IntegratedOnlineScrapingService();

export default IntegratedOnlineScrapingService;