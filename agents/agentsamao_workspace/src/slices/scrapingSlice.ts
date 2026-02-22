import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { 
  GameRecord, 
  PlayerInfo, 
  GameData, 
  ScrapingResult, 
  GameQueryParams 
} from '../services/types'
import { weiqiApiService } from '../services/weiqiApi'

// 异步操作定义

// 搜索棋谱
export const searchGames = createAsyncThunk(
  'scraping/searchGames',
  async (params: GameQueryParams, { rejectWithValue }) => {
    try {
      const result: ScrapingResult<GameRecord[]> = await weiqiApiService.searchGames(params)
      if (result.success && result.data) {
        return result.data
      }
      return rejectWithValue(result.error || '搜索棋谱失败')
    } catch (error) {
      return rejectWithValue(error instanceof Error ? error.message : 'Unknown error')
    }
  }
)

// 获取棋谱详情
export const getGame = createAsyncThunk(
  'scraping/getGame',
  async (gameId: string, { rejectWithValue }) => {
    try {
      const result: ScrapingResult<GameRecord> = await weiqiApiService.getGame(gameId)
      if (result.success && result.data) {
        return result.data
      }
      return rejectWithValue(result.error || '获取棋谱失败')
    } catch (error) {
      return rejectWithValue(error instanceof Error ? error.message : 'Unknown error')
    }
  }
)

// 搜索玩家
export const searchPlayers = createAsyncThunk(
  'scraping/searchPlayers',
  async (query: string, { rejectWithValue }) => {
    try {
      const result: ScrapingResult<PlayerInfo[]> = await weiqiApiService.searchPlayers(query)
      if (result.success && result.data) {
        return result.data
      }
      return rejectWithValue(result.error || '搜索玩家失败')
    } catch (error) {
      return rejectWithValue(error instanceof Error ? error.message : 'Unknown error')
    }
  }
)

// 从URL抓取棋谱
export const scrapeGameFromUrl = createAsyncThunk(
  'scraping/scrapeGameFromUrl',
  async (url: string, { rejectWithValue }) => {
    try {
      const result: ScrapingResult<GameData> = await weiqiApiService.scrapeGameFromUrl(url)
      if (result.success && result.data) {
        return result.data
      }
      return rejectWithValue(result.error || 'URL抓取失败')
    } catch (error) {
      return rejectWithValue(error instanceof Error ? error.message : 'Unknown error')
    }
  }
)

// 导出棋谱为SGF
export const exportToSgf = createAsyncThunk(
  'scraping/exportToSgf',
  async (gameId: string, { rejectWithValue }) => {
    try {
      const result: ScrapingResult<string> = await weiqiApiService.exportToSgf(gameId)
      if (result.success && result.data) {
        return result.data
      }
      return rejectWithValue(result.error || '导出SGF失败')
    } catch (error) {
      return rejectWithValue(error instanceof Error ? error.message : 'Unknown error')
    }
  }
)

// 状态接口定义
export interface ScrapingState {
  // 棋谱相关
  games: GameRecord[]
  currentGame: GameRecord | null
  gameLoading: boolean
  gameError: string | null
  
  // 玩家相关
  players: PlayerInfo[]
  playersLoading: boolean
  playersError: string | null
  
  // 搜索相关
  searchQuery: GameQueryParams
  searchResults: GameRecord[]
  searchLoading: boolean
  searchError: string | null
  
  // 导入相关
  importedGames: GameData[]
  importLoading: boolean
  importError: string | null
  
  // 当前导入
  currentImport: GameData | null
  currentImportLoading: boolean
  currentImportError: string | null
  
  // 导出相关
  exportedSgf: string | null
  exportLoading: boolean
  exportError: string | null
  
  // 批量操作
  batchOperations: {
    importing: boolean
    progress: number
    total: number
    completed: number
    errors: string[]
  }
  
  // API状态
  apiHealth: boolean | null
  apiVersion: string | null
}

// 初始状态
const initialState: ScrapingState = {
  games: [],
  currentGame: null,
  gameLoading: false,
  gameError: null,
  
  players: [],
  playersLoading: false,
  playersError: null,
  
  searchQuery: {},
  searchResults: [],
  searchLoading: false,
  searchError: null,
  
  importedGames: [],
  importLoading: false,
  importError: null,
  
  currentImport: null,
  currentImportLoading: false,
  currentImportError: null,
  
  exportedSgf: null,
  exportLoading: false,
  exportError: null,
  
  batchOperations: {
    importing: false,
    progress: 0,
    total: 0,
    completed: 0,
    errors: []
  },
  
  apiHealth: null,
  apiVersion: null
}

// 创建Slice
const scrapingSlice = createSlice({
  name: 'scraping',
  initialState,
  reducers: {
    // 清空搜索结果
    clearSearchResults: (state) => {
      state.searchResults = []
      state.searchQuery = {}
      state.searchError = null
    },
    
    // 清空当前棋谱
    clearCurrentGame: (state) => {
      state.currentGame = null
      state.gameError = null
    },
    
    // 清空玩家列表
    clearPlayers: (state) => {
      state.players = []
      state.playersError = null
    },
    
    // 清空导入的游戏
    clearImportedGames: (state) => {
      state.importedGames = []
      state.importError = null
    },
    
    // 清空导出数据
    clearExportData: (state) => {
      state.exportedSgf = null
      state.exportError = null
    },
    
    // 清空批量操作状态
    clearBatchOperations: (state) => {
      state.batchOperations = {
        importing: false,
        progress: 0,
        total: 0,
        completed: 0,
        errors: []
      }
    },
    
    // 更新搜索查询
    updateSearchQuery: (state, action: PayloadAction<GameQueryParams>) => {
      state.searchQuery = { ...state.searchQuery, ...action.payload }
    },
    
    // 添加导入的游戏
    addImportedGame: (state, action: PayloadAction<GameData>) => {
      state.importedGames.unshift(action.payload)
    },
    
    // 移除导入的游戏
    removeImportedGame: (state, action: PayloadAction<string>) => {
      state.importedGames = state.importedGames.filter(game => game.gameId !== action.payload)
    },
    
    // 开始批量导入
    startBatchImport: (state, action: PayloadAction<{ total: number }>) => {
      state.batchOperations = {
        importing: true,
        progress: 0,
        total: action.payload.total,
        completed: 0,
        errors: []
      }
    },
    
    // 更新批量导入进度
    updateBatchImportProgress: (state, action: PayloadAction<{ completed: number; error?: string }>) => {
      state.batchOperations.completed = action.payload.completed
      state.batchOperations.progress = Math.round((action.payload.completed / state.batchOperations.total) * 100)
      
      if (action.payload.error) {
        state.batchOperations.errors.push(action.payload.error)
      }
    },
    
    // 完成批量导入
    finishBatchImport: (state) => {
      state.batchOperations.importing = false
    },
    
    // 更新API健康状态
    updateApiHealth: (state, action: PayloadAction<boolean>) => {
      state.apiHealth = action.payload
    },
    
    // 更新API版本
    updateApiVersion: (state, action: PayloadAction<string>) => {
      state.apiVersion = action.payload
    }
  },
  
  extraReducers: (builder) => {
    // 搜索棋谱
    builder
      .addCase(searchGames.pending, (state) => {
        state.searchLoading = true
        state.searchError = null
      })
      .addCase(searchGames.fulfilled, (state, action) => {
        state.searchLoading = false
        state.searchResults = action.payload
      })
      .addCase(searchGames.rejected, (state, action) => {
        state.searchLoading = false
        state.searchError = action.payload as string
      })
    
    // 获取棋谱详情
    builder
      .addCase(getGame.pending, (state) => {
        state.gameLoading = true
        state.gameError = null
      })
      .addCase(getGame.fulfilled, (state, action) => {
        state.gameLoading = false
        state.currentGame = action.payload
      })
      .addCase(getGame.rejected, (state, action) => {
        state.gameLoading = false
        state.gameError = action.payload as string
      })
    
    // 搜索玩家
    builder
      .addCase(searchPlayers.pending, (state) => {
        state.playersLoading = true
        state.playersError = null
      })
      .addCase(searchPlayers.fulfilled, (state, action) => {
        state.playersLoading = false
        state.players = action.payload
      })
      .addCase(searchPlayers.rejected, (state, action) => {
        state.playersLoading = false
        state.playersError = action.payload as string
      })
    
    // 从URL抓取
    builder
      .addCase(scrapeGameFromUrl.pending, (state) => {
        state.currentImportLoading = true
        state.currentImportError = null
      })
      .addCase(scrapeGameFromUrl.fulfilled, (state, action) => {
        state.currentImportLoading = false
        state.currentImport = action.payload
        state.importedGames.unshift(action.payload)
      })
      .addCase(scrapeGameFromUrl.rejected, (state, action) => {
        state.currentImportLoading = false
        state.currentImportError = action.payload as string
      })
    
    // 导出SGF
    builder
      .addCase(exportToSgf.pending, (state) => {
        state.exportLoading = true
        state.exportError = null
      })
      .addCase(exportToSgf.fulfilled, (state, action) => {
        state.exportLoading = false
        state.exportedSgf = action.payload
      })
      .addCase(exportToSgf.rejected, (state, action) => {
        state.exportLoading = false
        state.exportError = action.payload as string
      })
  }
})

// 导出动作
export const {
  clearSearchResults,
  clearCurrentGame,
  clearPlayers,
  clearImportedGames,
  clearExportData,
  clearBatchOperations,
  updateSearchQuery,
  addImportedGame,
  removeImportedGame,
  startBatchImport,
  updateBatchImportProgress,
  finishBatchImport,
  updateApiHealth,
  updateApiVersion
} = scrapingSlice.actions

// 导出Reducer
export default scrapingSlice.reducer

// 选择器函数
export const selectScrapingState = (state: { scraping: ScrapingState }) => state.scraping
export const selectGames = (state: { scraping: ScrapingState }) => state.scraping.games
export const selectCurrentGame = (state: { scraping: ScrapingState }) => state.scraping.currentGame
export const selectPlayers = (state: { scraping: ScrapingState }) => state.scraping.players
export const selectSearchResults = (state: { scraping: ScrapingState }) => state.scraping.searchResults
export const selectImportedGames = (state: { scraping: ScrapingState }) => state.scraping.importedGames
export const selectExportedSgf = (state: { scraping: ScrapingState }) => state.scraping.exportedSgf
export const selectBatchOperations = (state: { scraping: ScrapingState }) => state.scraping.batchOperations
export const selectApiStatus = (state: { scraping: ScrapingState }) => ({
  health: state.scraping.apiHealth,
  version: state.scraping.apiVersion
})