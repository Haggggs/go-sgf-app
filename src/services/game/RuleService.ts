/**
 * 围棋规则引擎服务
 * 实现中国规则、打劫处理、终局判定等核心逻辑
 */

import { GameMove, GameState, Player, Position, Stone, GameMetadata } from '../types/game';

export interface RuleEngine {
  // 基础规则判断
  isValidMove(gameState: GameState, player: Player, position: Position): boolean;
  applyMove(gameState: GameState, move: GameMove): GameState;
  captureStones(gameState: GameState, position: Position): Stone[];
  getLiberties(group: Stone[]): number;
  
  // 打劫处理
  isKo(gameState: GameState, position: Position): boolean;
  updateKoPosition(gameState: GameState, position: Position): void;
  
  // 终局判定
  isGameEnd(gameState: GameState): boolean;
  calculateScore(gameState: GameState): { black: number; white: number; result: string };
  
  // 提子计数
  countCapturedStones(gameState: GameState): { black: number; white: number };
}

export class ChineseRuleEngine implements RuleEngine {
  private koPosition: Position | null = null;
  private previousBoard: Stone[][] | null = null;

  /**
   * 判断落子是否合法
   */
  isValidMove(gameState: GameState, player: Player, position: Position): boolean {
    const { board, currentPlayer } = gameState;
    
    // 1. 检查是否当前玩家回合
    if (currentPlayer !== player) {
      return false;
    }
    
    // 2. 检查位置是否为空
    if (board[position.y][position.x] !== null) {
      return false;
    }
    
    // 3. 检查是否是打劫位置
    if (this.isKo(gameState, position)) {
      return false;
    }
    
    // 4. 临时落子，检查是否能提子或是否有气
    const tempBoard = this.copyBoard(board);
    tempBoard[position.y][position.x] = player;
    
    const capturedStones = this.getCapturedStones(tempBoard, position);
    const hasLiberties = this.getGroupLiberties(tempBoard, position, player) > 0;
    
    // 如果能提子或者自己有气，则是合法落子
    return capturedStones.length > 0 || hasLiberties;
  }

  /**
   * 执行落子动作
   */
  applyMove(gameState: GameState, move: GameMove): GameState {
    const { board, currentPlayer, moveHistory } = gameState;
    const { x, y, pass = false } = move;
    
    // 虚手处理
    if (pass) {
      return this.handlePass(gameState);
    }
    
    // 创建新的棋盘状态
    const newBoard = this.copyBoard(board);
    newBoard[y][x] = currentPlayer;
    
    // 提取被吃的子
    const capturedStones = this.getCapturedStones(newBoard, move);
    
    // 移除被吃的子
    capturedStones.forEach(stone => {
      newBoard[stone.y][stone.x] = null;
    });
    
    // 更新打劫位置
    this.updateKoPosition(gameState, move);
    
    // 创建新的游戏状态
    const newGameState: GameState = {
      board: newBoard,
      currentPlayer: currentPlayer === 'black' ? 'white' : 'black',
      moveHistory: [...moveHistory, move],
      capturedStones: {
        black: gameState.capturedStones.black + capturedStones.filter(s => s === 'black').length,
        white: gameState.capturedStones.white + capturedStones.filter(s => s === 'white').length
      },
      lastMove: move,
      koPosition: this.koPosition,
      isEnded: false
    };
    
    return newGameState;
  }

  /**
   * 获取指定位置会吃掉的对方棋子
   */
  private getCapturedStones(board: Stone[][], move: Position): Stone[] {
    const opponent = board[move.y][move.x] === 'black' ? 'white' : 'black';
    const captured: Stone[] = [];
    
    // 检查相邻的对方棋子群
    const neighbors = this.getNeighbors(board, move);
    
    for (const neighbor of neighbors) {
      if (neighbor.stone === opponent) {
        const liberties = this.getGroupLiberties(board, neighbor.position, opponent);
        if (liberties === 0) {
          // 棋子群被吃，添加所有棋子
          const group = this.getGroup(board, neighbor.position, opponent);
          captured.push(...group);
        }
      }
    }
    
    return captured;
  }

  /**
   * 获取棋子群的气
   */
  private getGroupLiberties(board: Stone[][], position: Position, player: Player): number {
    const group = this.getGroup(board, position, player);
    const liberties = new Set<string>();
    
    for (const stone of group) {
      const neighbors = this.getNeighbors(board, stone.position);
      for (const neighbor of neighbors) {
        if (neighbor.stone === null) {
          liberties.add(`${neighbor.position.x},${neighbor.position.y}`);
        }
      }
    }
    
    return liberties.size;
  }

  /**
   * 获取相连的棋子群
   */
  private getGroup(board: Stone[][], position: Position, player: Player): Stone[] {
    const visited = new Set<string>();
    const group: Stone[] = [];
    const stack = [position];
    
    while (stack.length > 0) {
      const pos = stack.pop()!;
      const key = `${pos.x},${pos.y}`;
      
      if (visited.has(key)) continue;
      visited.add(key);
      
      if (board[pos.y][pos.x] === player) {
        group.push({
          type: 'normal',
          position: pos,
          player: player
        });
        
        // 添加相邻的同色棋子
        const neighbors = this.getNeighbors(board, pos);
        for (const neighbor of neighbors) {
          if (neighbor.stone === player && !visited.has(`${neighbor.position.x},${neighbor.position.y}`)) {
            stack.push(neighbor.position);
          }
        }
      }
    }
    
    return group;
  }

  /**
   * 获取相邻位置
   */
  private getNeighbors(board: Stone[][], position: Position): Array<{ position: Position; stone: Stone }> {
    const neighbors = [];
    const { x, y } = position;
    const directions = [[-1, 0], [1, 0], [0, -1], [0, 1]];
    
    for (const [dx, dy] of directions) {
      const nx = x + dx;
      const ny = y + dy;
      
      if (nx >= 0 && nx < 19 && ny >= 0 && ny < 19) {
        neighbors.push({
          position: { x: nx, y: ny },
          stone: board[ny][nx]
        });
      }
    }
    
    return neighbors;
  }

  /**
   * 判断是否是打劫
   */
  isKo(gameState: GameState, position: Position): boolean {
    // 如果没有前一步棋，不是打劫
    if (!gameState.lastMove || gameState.moveHistory.length < 2) {
      return false;
    }
    
    // 检查是否是上一步被提的位置
    return this.koPosition && 
           this.koPosition.x === position.x && 
           this.koPosition.y === position.y;
  }

  /**
   * 更新打劫位置
   */
  updateKoPosition(gameState: GameState, position: Position): void {
    // 如果这一步只提了一个子，可能是打劫
    const capturedStones = this.getCapturedStones(gameState.board, position);
    if (capturedStones.length === 1) {
      const captured = capturedStones[0];
      const group = this.getGroup(gameState.board, captured.position, captured.player);
      
      if (group.length === 1) {
        // 只提了一个单子，可能是打劫
        this.koPosition = captured.position;
      } else {
        this.koPosition = null;
      }
    } else {
      this.koPosition = null;
    }
  }

  /**
   * 处理虚手
   */
  private handlePass(gameState: GameState): GameState {
    const newGameState: GameState = {
      ...gameState,
      currentPlayer: gameState.currentPlayer === 'black' ? 'white' : 'black',
      moveHistory: [...gameState.moveHistory, { pass: true, player: gameState.currentPlayer }],
      lastMove: { pass: true, player: gameState.currentPlayer },
      capturedStones: gameState.capturedStones,
      koPosition: null
    };
    
    // 检查是否连续虚手（游戏结束）
    if (gameState.lastMove && gameState.lastMove.pass) {
      newGameState.isEnded = true;
    }
    
    return newGameState;
  }

  /**
   * 判断游戏是否结束
   */
  isGameEnd(gameState: GameState): boolean {
    // 检查是否连续虚手
    if (gameState.lastMove && gameState.lastMove.pass && 
        gameState.moveHistory.length >= 2 &&
        gameState.moveHistory[gameState.moveHistory.length - 2].pass) {
      return true;
    }
    
    // 检查是否还有合法落子点
    for (let y = 0; y < 19; y++) {
      for (let x = 0; x < 19; x++) {
        const position = { x, y };
        if (gameState.board[y][x] === null && 
            this.isValidMove(gameState, gameState.currentPlayer, position)) {
          return false;
        }
      }
    }
    
    return true;
  }

  /**
   * 计算分数（中国规则）
   */
  calculateScore(gameState: GameState): { black: number; white: number; result: string } {
    if (!gameState.isEnded) {
      throw new Error('Game is not ended yet');
    }
    
    // 1. 计算提子数
    const captured = gameState.capturedStones;
    
    // 2. 计算领地（简化版本）
    const territory = this.calculateTerritory(gameState.board);
    
    // 3. 计算总分数
    const blackScore = territory.black + captured.black;
    const whiteScore = territory.white + captured.white + 4; // 黑贴3¾子，白加4分
    
    // 4. 判断胜负
    const result = blackScore > whiteScore ? 
      `黑胜 ${blackScore - whiteScore} 子` : 
      `白胜 ${whiteScore - blackScore} 子`;
    
    return {
      black: blackScore,
      white: whiteScore,
      result
    };
  }

  /**
   * 计算领地（简化算法）
   */
  private calculateTerritory(board: Stone[][]): { black: number; white: number } {
    const territory = { black: 0, white: 0 };
    const visited = new Set<string>();
    
    for (let y = 0; y < 19; y++) {
      for (let x = 0; x < 19; x++) {
        if (board[y][x] === null && !visited.has(`${x},${y}`)) {
          const area = this.getEmptyArea(board, { x, y }, visited);
          const owner = this.getAreaOwner(board, area);
          
          if (owner === 'black') {
            territory.black += area.length;
          } else if (owner === 'white') {
            territory.white += area.length;
          }
        }
      }
    }
    
    return territory;
  }

  /**
   * 获取空的区域
   */
  private getEmptyArea(board: Stone[][], start: Position, visited: Set<string>): Position[] {
    const area: Position[] = [];
    const stack = [start];
    
    while (stack.length > 0) {
      const pos = stack.pop()!;
      const key = `${pos.x},${pos.y}`;
      
      if (visited.has(key)) continue;
      visited.add(key);
      
      if (board[pos.y][pos.x] === null) {
        area.push(pos);
        
        // 添加相邻的空点
        const neighbors = this.getNeighbors(board, pos);
        for (const neighbor of neighbors) {
          if (neighbor.stone === null && !visited.has(`${neighbor.position.x},${neighbor.position.y}`)) {
            stack.push(neighbor.position);
          }
        }
      }
    }
    
    return area;
  }

  /**
   * 判断区域归属
   */
  private getAreaOwner(board: Stone[][], area: Position[]): Player | null {
    const borders = new Set<Player>();
    
    for (const pos of area) {
      const neighbors = this.getNeighbors(board, pos);
      for (const neighbor of neighbors) {
        if (neighbor.stone !== null) {
          borders.add(neighbor.stone);
        }
      }
    }
    
    // 如果只有一个边颜色，则属于该方
    if (borders.size === 1) {
      return Array.from(borders)[0];
    }
    
    return null; // 中立区域
  }

  /**
   * 获取提子数
   */
  countCapturedStones(gameState: GameState): { black: number; white: number } {
    return gameState.capturedStones;
  }

  /**
   * 深拷贝棋盘
   */
  private copyBoard(board: Stone[][]): Stone[][] {
    return board.map(row => [...row]);
  }

  /**
   * 获取单个棋子的气（兼容方法）
   */
  getLiberties(group: Stone[]): number {
    // 这里简化实现，实际应该基于棋盘计算
    return group.length > 0 ? this.getGroupLiberties(
      Array(19).fill(null).map(() => Array(19).fill(null)),
      group[0].position,
      group[0].player
    ) : 0;
  }
}
/**
 * T014 - 在线抓取功能集成
 * 集成在线抓取服务到规则引擎
 */

import { IntegratedOnlineScrapingService } from './integratedScraping';
import { ScrapingResult, GameRecord, GameData, PlayerInfo } from '../types/game';

/**
 * 集成在线抓取到规则引擎
 */
export class IntegratedRuleService extends RuleEngine {
  private scrapingService: IntegratedOnlineScrapingService;

  constructor() {
    super();
    this.scrapingService = new IntegratedOnlineScrapingService();
  }

  /**
   * 通过在线抓取补充规则引擎数据
   */
  async enhanceGameData(gameId: string, source?: string): Promise<GameData | null> {
    try {
      const scrapingResult = await this.scrapingService.getGame(gameId, source);
      
      if (scrapingResult.success && scrapingResult.data) {
        return {
          ...scrapingResult.data,
          enhanced: true,
          enhancementTime: new Date().toISOString(),
          source: 'online-scraping'
        };
      }
      
      return null;
    } catch (error) {
      console.warn('Failed to enhance game data from online sources:', error);
      return null;
    }
  }

  /**
   * 搜索历史对局数据
   */
  async searchHistoricalGames(params: {
    player?: string;
    dateRange?: { start: string; end: string };
    tournament?: string;
  }): Promise<GameRecord[]> {
    try {
      const query: any = {};
      if (params.player) {
        query.playerName = params.player;
      }
      if (params.dateRange) {
        query.dateFrom = params.dateRange.start;
        query.dateTo = params.dateRange.end;
      }
      if (params.tournament) {
        query.tournament = params.tournament;
      }

      const result = await this.scrapingService.searchGames(query);
      
      if (result.success) {
        return result.data;
      }
      
      return [];
    } catch (error) {
      console.warn('Failed to search historical games:', error);
      return [];
    }
  }

  /**
   * 获取玩家统计数据
   */
  async getPlayerStatistics(playerName: string): Promise<{
    wins: number;
    losses: number;
    draws: number;
    winRate: number;
    recentGames: GameRecord[];
  }> {
    try {
      // 搜索玩家的历史对局
      const playerGames = await this.searchHistoricalGames({ player: playerName });
      
      // 统计胜负
      let wins = 0;
      let losses = 0;
      let draws = 0;
      
      playerGames.forEach(game => {
        if (game.result.includes('黑')) {
          wins++;
        } else if (game.result.includes('白')) {
          losses++;
        } else if (game.result.includes('和')) {
          draws++;
        }
      });

      const total = wins + losses + draws;
      const winRate = total > 0 ? (wins / total) * 100 : 0;

      return {
        wins,
        losses,
        draws,
        winRate,
        recentGames: playerGames.slice(0, 10)
      };
    } catch (error) {
      console.warn('Failed to get player statistics:', error);
      return {
        wins: 0,
        losses: 0,
        draws: 0,
        winRate: 0,
        recentGames: []
      };
    }
  }

  /**
   * 验证棋谱数据的完整性
   */
  async validateGameIntegrity(gameData: GameData): Promise<{
    isValid: boolean;
    warnings: string[];
    suggestions: string[];
  }> {
    const warnings: string[] = [];
    const suggestions: string[] = [];

    try {
      // 基础验证
      if (!gameData.sgf || gameData.sgf.length < 100) {
        warnings.push('SGF数据可能不完整');
        suggestions.push('尝试从其他来源获取完整的SGF数据');
      }

      // 棋谱长度验证
      if (gameData.moves.length < 10) {
        warnings.push('棋谱可能太短');
        suggestions.push('验证是否包含完整的对局过程');
      }

      // 重复对局检查
      const similarGames = await this.searchHistoricalGames({
        player: gameData.metadata.title.split(' vs ')[0]
      });

      const isDuplicate = similarGames.some(similarGame => 
        similarGame.title === gameData.metadata.title
      );

      if (isDuplicate) {
        warnings.push('检测到可能的重复对局');
        suggestions.push('使用唯一的游戏ID或日期来区分');
      }

      return {
        isValid: warnings.length === 0,
        warnings,
        suggestions
      };
    } catch (error) {
      return {
        isValid: false,
        warnings: ['验证过程中发生错误'],
        suggestions: ['请检查网络连接后重试']
      };
    }
  }

  /**
   * 从URL获取并验证棋谱
   */
  async getAndValidateGameFromUrl(url: string): Promise<GameData | null> {
    try {
      const scrapingResult = await this.scrapingService.scrapeGameFromUrl(url);
      
      if (scrapingResult.success && scrapingResult.data) {
        const validation = await this.validateGameIntegrity(scrapingResult.data);
        
        if (validation.isValid) {
          return {
            ...scrapingResult.data,
            validated: true,
            validation: validation
          };
        } else {
          console.warn('Game validation failed:', validation.warnings);
          return {
            ...scrapingResult.data,
            validated: false,
            validation: validation
          };
        }
      }
      
      return null;
    } catch (error) {
      console.warn('Failed to get and validate game from URL:', error);
      return null;
    }
  }
}

// 导出集成规则服务
export const integratedRuleService = new IntegratedRuleService();
