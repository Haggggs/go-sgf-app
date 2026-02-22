/**
 * T014 - 抓取管理器
 * 提供用户友好的抓取功能界面
 */

import { GameRecord, PlayerInfo, GameQueryParams } from '../types/game';
import { IntegratedOnlineScrapingService } from './integratedScraping';

export interface ScrapingTask {
  id: string;
  type: 'search' | 'detail' | 'player' | 'url';
  params: any;
  status: 'pending' | 'running' | 'completed' | 'failed';
  result?: any;
  error?: string;
  createdAt: Date;
  completedAt?: Date;
  progress: number;
}

export interface ScrapingConfig {
  autoRetry: boolean;
  maxRetries: number;
  timeout: number;
  batchSize: number;
  enableCache: boolean;
  cacheTimeout: number;
  rateLimit: number;
}

/**
 * T014 - 抓取管理器
 * 提供完整的抓取任务管理功能
 */
export class ScrapingManager {
  private scrapingService: IntegratedOnlineScrapingService;
  private tasks: Map<string, ScrapingTask> = new Map();
  private config: ScrapingConfig;
  private taskCallbacks: Map<string, (task: ScrapingTask) => void> = new Map();

  constructor(config: Partial<ScrapingConfig> = {}) {
    this.scrapingService = new IntegratedOnlineScrapingService();
    this.config = {
      autoRetry: true,
      maxRetries: 3,
      timeout: 30000,
      batchSize: 10,
      enableCache: true,
      cacheTimeout: 3600000, // 1小时
      rateLimit: 60, // 每分钟60次请求
      ...config
    };
  }

  /**
   * 创建搜索任务
   */
  async createSearchTask(params: GameQueryParams): Promise<string> {
    const taskId = this.generateTaskId('search');
    const task: ScrapingTask = {
      id: taskId,
      type: 'search',
      params,
      status: 'pending',
      createdAt: new Date(),
      progress: 0
    };

    this.tasks.set(taskId, task);
    this.executeTask(taskId);

    return taskId;
  }

  /**
   * 创建详情获取任务
   */
  async createDetailTask(gameId: string, source?: string): Promise<string> {
    const taskId = this.generateTaskId('detail');
    const task: ScrapingTask = {
      id: taskId,
      type: 'detail',
      params: { gameId, source },
      status: 'pending',
      createdAt: new Date(),
      progress: 0
    };

    this.tasks.set(taskId, task);
    this.executeTask(taskId);

    return taskId;
  }

  /**
   * 创建玩家搜索任务
   */
  async createPlayerTask(query: string, source?: string): Promise<string> {
    const taskId = this.generateTaskId('player');
    const task: ScrapingTask = {
      id: taskId,
      type: 'player',
      params: { query, source },
      status: 'pending',
      createdAt: new Date(),
      progress: 0
    };

    this.tasks.set(taskId, task);
    this.executeTask(taskId);

    return taskId;
  }

  /**
   * 创建URL抓取任务
   */
  async createUrlTask(url: string): Promise<string> {
    const taskId = this.generateTaskId('url');
    const task: ScrapingTask = {
      id: taskId,
      type: 'url',
      params: { url },
      status: 'pending',
      createdAt: new Date(),
      progress: 0
    };

    this.tasks.set(taskId, task);
    this.executeTask(taskId);

    return taskId;
  }

  /**
   * 批量创建任务
   */
  async createBatchSearchTasks(paramsList: GameQueryParams[]): Promise<string[]> {
    const taskIds: string[] = [];
    
    for (const params of paramsList) {
      const taskId = await this.createSearchTask(params);
      taskIds.push(taskId);
    }

    return taskIds;
  }

  /**
   * 获取任务状态
   */
  getTask(taskId: string): ScrapingTask | undefined {
    return this.tasks.get(taskId);
  }

  /**
   * 获取所有任务
   */
  getAllTasks(): ScrapingTask[] {
    return Array.from(this.tasks.values()).sort((a, b) => 
      b.createdAt.getTime() - a.createdAt.getTime()
    );
  }

  /**
   * 获取任务结果
   */
  getTaskResult(taskId: string): any | undefined {
    const task = this.tasks.get(taskId);
    return task?.result;
  }

  /**
   * 取消任务
   */
  cancelTask(taskId: string): boolean {
    const task = this.tasks.get(taskId);
    if (task && (task.status === 'pending' || task.status === 'running')) {
      task.status = 'failed';
      task.error = 'Task cancelled by user';
      task.completedAt = new Date();
      this.notifyTaskUpdate(task);
      return true;
    }
    return false;
  }

  /**
   * 删除任务
   */
  deleteTask(taskId: string): boolean {
    return this.tasks.delete(taskId);
  }

  /**
   * 清理完成的任务
   */
  cleanupCompletedTasks(): number {
    let count = 0;
    for (const [taskId, task] of this.tasks) {
      if (task.status === 'completed' || task.status === 'failed') {
        const taskAge = Date.now() - task.createdAt.getTime();
        if (taskAge > 24 * 60 * 60 * 1000) { // 24小时
          this.tasks.delete(taskId);
          count++;
        }
      }
    }
    return count;
  }

  /**
   * 获取统计信息
   */
  getStats(): {
    total: number;
    pending: number;
    running: number;
    completed: number;
    failed: number;
    successRate: number;
  } {
    const tasks = Array.from(this.tasks.values());
    const completed = tasks.filter(t => t.status === 'completed').length;
    const failed = tasks.filter(t => t.status === 'failed').length;
    const running = tasks.filter(t => t.status === 'running').length;
    const pending = tasks.filter(t => t.status === 'pending').length;
    const total = tasks.length;

    return {
      total,
      pending,
      running,
      completed,
      failed,
      successRate: total > 0 ? (completed / total) * 100 : 0
    };
  }

  /**
   * 注册任务回调
   */
  onTaskUpdate(taskId: string, callback: (task: ScrapingTask) => void): void {
    this.taskCallbacks.set(taskId, callback);
  }

  /**
   * 注册全局任务回调
   */
  onAnyTaskUpdate(callback: (task: ScrapingTask) => void): void {
    // 实现全局回调逻辑
  }

  /**
   * 执行任务
   */
  private async executeTask(taskId: string): Promise<void> {
    const task = this.tasks.get(taskId);
    if (!task || task.status !== 'pending') return;

    task.status = 'running';
    task.progress = 10;
    this.notifyTaskUpdate(task);

    try {
      let result: any;
      
      switch (task.type) {
        case 'search':
          result = await this.scrapingService.searchGames(task.params);
          break;
        case 'detail':
          result = await this.scrapingService.getGame(task.params.gameId, task.params.source);
          break;
        case 'player':
          result = await this.scrapingService.searchPlayers(task.params.query, task.params.source);
          break;
        case 'url':
          result = await this.scrapingService.scrapeGameFromUrl(task.params.url);
          break;
        default:
          throw new Error(`Unknown task type: ${task.type}`);
      }

      task.status = 'completed';
      task.result = result;
      task.completedAt = new Date();
      task.progress = 100;

    } catch (error) {
      task.status = 'failed';
      task.error = error instanceof Error ? error.message : 'Unknown error';
      task.completedAt = new Date();
      task.progress = 0;

      // 自动重试
      if (this.config.autoRetry) {
        await this.handleTaskRetry(task);
      }
    }

    this.notifyTaskUpdate(task);
  }

  /**
   * 处理任务重试
   */
  private async handleTaskRetry(task: ScrapingTask): Promise<void> {
    if (!this.config.autoRetry || task.status !== 'failed') return;

    const retryDelay = 1000; // 1秒后重试
    await new Promise(resolve => setTimeout(resolve, retryDelay));

    if (task.status === 'failed') {
      task.status = 'pending';
      task.error = undefined;
      task.progress = 0;
      this.notifyTaskUpdate(task);
      
      setTimeout(() => this.executeTask(task.id), retryDelay);
    }
  }

  /**
   * 通知任务更新
   */
  private notifyTaskUpdate(task: ScrapingTask): void {
    const callback = this.taskCallbacks.get(task.id);
    if (callback) {
      callback(task);
    }
  }

  /**
   * 生成任务ID
   */
  private generateTaskId(type: string): string {
    const timestamp = Date.now();
    const random = Math.floor(Math.random() * 10000);
    return `${type}_${timestamp}_${random}`;
  }
}

// 创建默认实例
export const scrapingManager = new ScrapingManager();

export default ScrapingManager;