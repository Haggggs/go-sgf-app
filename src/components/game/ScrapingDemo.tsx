/**
 * T014 - 在线抓取功能演示组件
 * 展示多源并行抓取的完整功能
 */

import React, { useState, useEffect } from 'react';
import { integratedScrapingService, scrapingManager } from '../services/game/integratedScraping';
import { ScrapingTask } from '../services/game/scrapingManager';

export const ScrapingDemo: React.FC = () => {
  const [tasks, setTasks] = useState<ScrapingTask[]>([]);
  const [stats, setStats] = useState({
    total: 0,
    pending: 0,
    running: 0,
    completed: 0,
    failed: 0,
    successRate: 0
  });
  const [selectedTask, setSelectedTask] = useState<ScrapingTask | null>(null);
  const [searchParams, setSearchParams] = useState({
    playerName: '',
    dateFrom: '',
    dateTo: '',
    tournament: ''
  });
  const [isSearching, setIsSearching] = useState(false);

  // 初始化任务管理器
  useEffect(() => {
    // 注册任务更新回调
    const allTasks = scrapingManager.getAllTasks();
    setTasks(allTasks);
    setStats(scrapingManager.getStats());

    // 定期更新状态
    const interval = setInterval(() => {
      const updatedTasks = scrapingManager.getAllTasks();
      const updatedStats = scrapingManager.getStats();
      
      setTasks(updatedTasks);
      setStats(updatedStats);
    }, 1000);

    return () => clearInterval(interval);
  }, []);

  // 开始搜索任务
  const startSearch = async () => {
    setIsSearching(true);
    try {
      const taskId = await scrapingManager.createSearchTask({
        playerName: searchParams.playerName,
        dateFrom: searchParams.dateFrom,
        dateTo: searchParams.dateTo,
        tournament: searchParams.tournament,
        limit: 20
      });

      // 监听任务更新
      scrapingManager.onTaskUpdate(taskId, (task) => {
        setTasks(scrapingManager.getAllTasks());
        setStats(scrapingManager.getStats());
      });

      // 等待任务完成
      await waitForTaskCompletion(taskId);
    } catch (error) {
      console.error('Search failed:', error);
      alert('搜索失败，请检查网络连接');
    } finally {
      setIsSearching(false);
    }
  };

  // 等待任务完成
  const waitForTaskCompletion = (taskId: string): Promise<void> => {
    return new Promise((resolve) => {
      const checkStatus = () => {
        const task = scrapingManager.getTask(taskId);
        if (!task || (task.status === 'completed' || task.status === 'failed')) {
          resolve();
        } else {
          setTimeout(checkStatus, 1000);
        }
      };
      checkStatus();
    });
  };

  // 获取任务结果详情
  const getTaskResult = (taskId: string) => {
    const task = scrapingManager.getTask(taskId);
    return task?.result;
  };

  // 格式化时间
  const formatTime = (timestamp: number) => {
    return new Date(timestamp).toLocaleString();
  };

  // 进度条颜色
  const getProgressColor = (progress: number) => {
    if (progress === 0) return 'bg-gray-200';
    if (progress < 50) return 'bg-yellow-500';
    if (progress < 100) return 'bg-blue-500';
    return 'bg-green-500';
  };

  // 状态标签
  const getStatusBadge = (status: string) => {
    const statusConfig = {
      pending: { text: '待执行', color: 'bg-gray-100 text-gray-800' },
      running: { text: '执行中', color: 'bg-blue-100 text-blue-800' },
      completed: { text: '完成', color: 'bg-green-100 text-green-800' },
      failed: { text: '失败', color: 'bg-red-100 text-red-800' }
    };
    
    const config = statusConfig[status as keyof typeof statusConfig] || statusConfig.pending;
    return (
      <span className={`px-2 py-1 rounded-full text-xs font-medium ${config.color}`}>
        {config.text}
      </span>
    );
  };

  return (
    <div className="p-6 max-w-6xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">T014 - 在线抓取功能演示</h1>
        <p className="text-gray-600">多源并行抓取棋谱数据，支持弈城、野狐、腾讯等多源围棋网站</p>
      </div>

      {/* 统计信息 */}
      <div className="grid grid-cols-2 md:grid-cols-6 gap-4 mb-6">
        <div className="bg-white p-4 rounded-lg shadow">
          <div className="text-2xl font-bold text-blue-600">{stats.total}</div>
          <div className="text-sm text-gray-600">总任务</div>
        </div>
        <div className="bg-white p-4 rounded-lg shadow">
          <div className="text-2xl font-bold text-yellow-600">{stats.pending}</div>
          <div className="text-sm text-gray-600">待执行</div>
        </div>
        <div className="bg-white p-4 rounded-lg shadow">
          <div className="text-2xl font-bold text-blue-600">{stats.running}</div>
          <div className="text-sm text-gray-600">执行中</div>
        </div>
        <div className="bg-white p-4 rounded-lg shadow">
          <div className="text-2xl font-bold text-green-600">{stats.completed}</div>
          <div className="text-sm text-gray-600">已完成</div>
        </div>
        <div className="bg-white p-4 rounded-lg shadow">
          <div className="text-2xl font-bold text-red-600">{stats.failed}</div>
          <div className="text-sm text-gray-600">失败</div>
        </div>
        <div className="bg-white p-4 rounded-lg shadow">
          <div className="text-2xl font-bold text-purple-600">{stats.successRate.toFixed(1)}%</div>
          <div className="text-sm text-gray-600">成功率</div>
        </div>
      </div>

      {/* 搜索表单 */}
      <div className="bg-white p-6 rounded-lg shadow mb-6">
        <h2 className="text-xl font-semibold mb-4">棋谱搜索</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              选手姓名
            </label>
            <input
              type="text"
              value={searchParams.playerName}
              onChange={(e) => setSearchParams({...searchParams, playerName: e.target.value})}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="输入选手姓名"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              开始日期
            </label>
            <input
              type="date"
              value={searchParams.dateFrom}
              onChange={(e) => setSearchParams({...searchParams, dateFrom: e.target.value})}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              结束日期
            </label>
            <input
              type="date"
              value={searchParams.dateTo}
              onChange={(e) => setSearchParams({...searchParams, dateTo: e.target.value})}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              赛事名称
            </label>
            <input
              type="text"
              value={searchParams.tournament}
              onChange={(e) => setSearchParams({...searchParams, tournament: e.target.value})}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="赛事名称"
            />
          </div>
        </div>
        <div className="mt-4">
          <button
            onClick={startSearch}
            disabled={isSearching}
            className="px-6 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
          >
            {isSearching ? '搜索中...' : '开始搜索'}
          </button>
        </div>
      </div>

      {/* 任务列表 */}
      <div className="bg-white rounded-lg shadow">
        <div className="px-6 py-4 border-b border-gray-200">
          <h2 className="text-xl font-semibold">任务列表</h2>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">任务ID</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">类型</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">状态</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">进度</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">创建时间</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">操作</th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {tasks.map((task) => (
                <tr key={task.id} className="hover:bg-gray-50">
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{task.id}</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{task.type}</td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    {getStatusBadge(task.status)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="flex items-center">
                      <div className="flex-1 bg-gray-200 rounded-full h-2">
                        <div 
                          className={`h-2 rounded-full ${getProgressColor(task.progress)}`}
                          style={{ width: `${task.progress}%` }}
                        ></div>
                      </div>
                      <span className="ml-2 text-sm text-gray-600">{task.progress}%</span>
                    </div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {formatTime(task.createdAt.getTime())}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                    <button
                      onClick={() => setSelectedTask(selectedTask?.id === task.id ? null : task)}
                      className="text-blue-600 hover:text-blue-900 mr-3"
                    >
                      详情
                    </button>
                    {task.status === 'pending' && (
                      <button
                        onClick={() => scrapingManager.cancelTask(task.id)}
                        className="text-red-600 hover:text-red-900"
                      >
                        取消
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* 任务详情 */}
      {selectedTask && (
        <div className="mt-6 bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-4">任务详情 - {selectedTask.id}</h3>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h4 className="font-medium text-gray-700 mb-2">基本信息</h4>
              <div className="space-y-2 text-sm">
                <div><span className="font-medium">类型:</span> {selectedTask.type}</div>
                <div><span className="font-medium">状态:</span> {getStatusBadge(selectedTask.status)}</div>
                <div><span className="font-medium">进度:</span> {selectedTask.progress}%</div>
                <div><span className="font-medium">创建时间:</span> {formatTime(selectedTask.createdAt.getTime())}</div>
                {selectedTask.completedAt && (
                  <div><span className="font-medium">完成时间:</span> {formatTime(selectedTask.completedAt.getTime())}</div>
                )}
              </div>
            </div>
            
            <div>
              <h4 className="font-medium text-gray-700 mb-2">任务参数</h4>
              <div className="space-y-2 text-sm">
                <pre className="bg-gray-100 p-2 rounded text-xs overflow-x-auto">
                  {JSON.stringify(selectedTask.params, null, 2)}
                </pre>
              </div>
            </div>
          </div>

          {/* 执行结果 */}
          {selectedTask.status === 'completed' && selectedTask.result && (
            <div className="mt-6">
              <h4 className="font-medium text-gray-700 mb-2">执行结果</h4>
              <div className="bg-gray-50 p-4 rounded">
                <pre className="text-sm overflow-x-auto">
                  {JSON.stringify(selectedTask.result, null, 2)}
                </pre>
              </div>
            </div>
          )}

          {/* 错误信息 */}
          {selectedTask.status === 'failed' && selectedTask.error && (
            <div className="mt-6">
              <h4 className="font-medium text-gray-700 mb-2">错误信息</h4>
              <div className="bg-red-50 p-4 rounded text-red-800">
                {selectedTask.error}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default ScrapingDemo;