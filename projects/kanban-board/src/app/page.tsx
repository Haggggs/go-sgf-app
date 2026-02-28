'use client';

import { useState } from 'react';

type Task = {
  id: string;
  title: string;
  category: 'todo' | 'in-progress' | 'done';
};

const defaultTasks: Task[] = [
  // 待办事项
  { id: '1', title: '小红书内容发布', category: 'todo' },
  { id: '2', title: '日语学习计划', category: 'todo' },
  { id: '3', title: '医学文献研究', category: 'todo' },
  // 进行中
  // 已完成
  { id: '4', title: '搭建Next.js看板', category: 'done' },
  { id: '5', title: '配置每日Cron任务', category: 'done' },
  { id: '6', title: '🎓 儿子学习计划（每日/隔天）', category: 'todo' },
  { id: '11', title: '🏊 游泳训练（每周3次）', category: 'todo' },
  { id: '7', title: '游泳训练计划', category: 'done' },
  { id: '8', title: '知识库系统', category: 'done' },
  { id: '9', title: '临床内容创作-AI患者招募', category: 'done' },
  { id: '10', title: '内容创作标准', category: 'done' },
];

export default function Kanban() {
  const [tasks, setTasks] = useState<Task[]>(defaultTasks);
  const [newTask, setNewTask] = useState('');

  const columns = [
    { id: 'todo', title: '📋 待办事项', color: 'bg-gray-100' },
    { id: 'in-progress', title: '🔄 进行中', color: 'bg-blue-100' },
    { id: 'done', title: '✅ 已完成', color: 'bg-green-100' },
  ];

  const moveTask = (taskId: string, newCategory: Task['category']) => {
    setTasks(tasks.map(t => t.id === taskId ? { ...t, category: newCategory } : t));
  };

  const addTask = () => {
    if (!newTask.trim()) return;
    const task: Task = {
      id: Date.now().toString(),
      title: newTask,
      category: 'todo'
    };
    setTasks([...tasks, task]);
    setNewTask('');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-500 to-purple-600 p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-4xl font-bold text-white mb-8 text-center">
          🎯 战略执行看板
        </h1>
        
        {/* 添加任务 */}
        <div className="mb-8 flex gap-4">
          <input
            type="text"
            value={newTask}
            onChange={(e) => setNewTask(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && addTask()}
            placeholder="添加新任务..."
            className="flex-1 px-4 py-3 rounded-lg shadow-lg text-gray-800"
          />
          <button
            onClick={addTask}
            className="px-6 py-3 bg-white text-indigo-600 font-bold rounded-lg shadow-lg hover:bg-gray-100"
          >
            添加
          </button>
        </div>

        {/* 看板列 */}
        <div className="grid grid-cols-3 gap-6">
          {columns.map(col => (
            <div key={col.id} className={`${col.color} rounded-xl p-4 min-h-[400px]`}>
              <h2 className="text-xl font-bold mb-4 text-gray-800">{col.title}</h2>
              <div className="space-y-3">
                {tasks.filter(t => t.category === col.id).map(task => (
                  <div
                    key={task.id}
                    className="bg-white p-4 rounded-lg shadow-md cursor-pointer hover:shadow-lg transition"
                    onClick={() => {
                      const nextCategory = col.id === 'todo' ? 'in-progress' : col.id === 'in-progress' ? 'done' : 'todo';
                      moveTask(task.id, nextCategory);
                    }}
                  >
                    <p className="text-gray-800">{task.title}</p>
                    {task.title.includes('每日') || task.title.includes('隔天') ? (
                      <span className="text-xs text-orange-500 font-bold">🔄 循环任务</span>
                    ) : (
                      <span className="text-xs text-gray-500">点击移动</span>
                    )}
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>

        {/* 统计 */}
        <div className="mt-8 grid grid-cols-3 gap-4">
          <div className="bg-white/20 backdrop-blur rounded-lg p-4 text-center">
            <div className="text-3xl font-bold text-white">
              {tasks.filter(t => t.category === 'todo').length}
            </div>
            <div className="text-white/80">待办</div>
          </div>
          <div className="bg-white/20 backdrop-blur rounded-lg p-4 text-center">
            <div className="text-3xl font-bold text-white">
              {tasks.filter(t => t.category === 'in-progress').length}
            </div>
            <div className="text-white/80">进行中</div>
          </div>
          <div className="bg-white/20 backdrop-blur rounded-lg p-4 text-center">
            <div className="text-3xl font-bold text-white">
              {tasks.filter(t => t.category === 'done').length}
            </div>
            <div className="text-white/80">已完成</div>
          </div>
        </div>
      </div>
    </div>
  );
}
