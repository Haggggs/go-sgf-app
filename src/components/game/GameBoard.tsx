/**
 * 围棋棋盘组件
 * 实现Canvas渲染的19×19棋盘，支持落子交互和多种视觉效果
 */

import React, { useRef, useEffect, useCallback, useState } from 'react';
import { Stone, Position, Player, ToolType } from '../types/game';

interface GameBoardProps {
  // 棋盘状态
  board: Stone[][];
  boardSize: number;
  showCoordinates: boolean;
  
  // 交互状态
  currentPlayer: Player;
  lastMove: Position | null;
  selectedPosition: Position | null;
  hoveredPosition: Position | null;
  
  // 绘图工具
  selectedTool: ToolType;
  showDrawingTools: boolean;
  drawingLayer?: any[];
  
  // 回调函数
  onMove: (x: number, y: number) => void;
  onDraw: (tool: ToolType, x: number, y: number) => void;
  onHover: (x: number, y: number) => void;
  onLeave: () => void;
  onSelect: (x: number, y: number) => void;
}

interface Point {
  x: number;
  y: number;
}

export const GameBoard: React.FC<GameBoardProps> = ({
  board,
  boardSize = 19,
  showCoordinates = true,
  currentPlayer,
  lastMove,
  selectedPosition,
  hoveredPosition,
  selectedTool,
  showDrawingTools,
  drawingLayer,
  onMove,
  onDraw,
  onHover,
  onLeave,
  onSelect
}) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const containerRef = useRef<HTMLDivElement>(null);
  const [canvasSize, setCanvasSize] = useState({ width: 600, height: 600 });
  const [margin, setMargin] = useState(40); // 棋盘边距

  // 计算交叉点位置
  const calculatePoint = useCallback((gridX: number, gridY: number): Point => {
    const cellSize = (canvasSize.width - 2 * margin) / (boardSize - 1);
    return {
      x: margin + gridX * cellSize,
      y: margin + gridY * cellSize
    };
  }, [canvasSize, margin, boardSize]);

  // 计算网格坐标
  const calculateGridPosition = useCallback((clientX: number, clientY: number): Position | null => {
    if (!canvasRef.current) return null;

    const rect = canvasRef.current.getBoundingClientRect();
    const x = clientX - rect.left;
    const y = clientY - rect.top;

    // 检查是否在棋盘范围内
    if (x < margin || x > canvasSize.width - margin || 
        y < margin || y > canvasSize.height - margin) {
      return null;
    }

    const cellSize = (canvasSize.width - 2 * margin) / (boardSize - 1);
    const gridX = Math.round((x - margin) / cellSize);
    const gridY = Math.round((y - margin) / cellSize);

    // 确保坐标在有效范围内
    if (gridX >= 0 && gridX < boardSize && gridY >= 0 && gridY < boardSize) {
      return { x: gridX, y: gridY };
    }

    return null;
  }, [canvasSize, margin, boardSize]);

  // 渲染棋盘背景
  const renderBoardBackground = useCallback((ctx: CanvasRenderingContext2D) => {
    // 清空画布
    ctx.clearRect(0, 0, canvasSize.width, canvasSize.height);

    // 绘制木质背景
    const gradient = ctx.createLinearGradient(0, 0, canvasSize.width, canvasSize.height);
    gradient.addColorStop(0, '#DEB887');
    gradient.addColorStop(0.5, '#D2B48C');
    gradient.addColorStop(1, '#BC9A6A');
    
    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, canvasSize.width, canvasSize.height);

    // 添加纹理效果
    ctx.fillStyle = 'rgba(139, 90, 43, 0.1)';
    for (let i = 0; i < 50; i++) {
      const x = Math.random() * canvasSize.width;
      const y = Math.random() * canvasSize.height;
      const size = Math.random() * 3 + 1;
      ctx.beginPath();
      ctx.arc(x, y, size, 0, Math.PI * 2);
      ctx.fill();
    }
  }, [canvasSize]);

  // 渲染网格线
  const renderGridLines = useCallback((ctx: CanvasRenderingContext2D) => {
    ctx.strokeStyle = '#000000';
    ctx.lineWidth = 1;

    const cellSize = (canvasSize.width - 2 * margin) / (boardSize - 1);

    // 绘制垂直线
    for (let i = 0; i < boardSize; i++) {
      const x = margin + i * cellSize;
      ctx.beginPath();
      ctx.moveTo(x, margin);
      ctx.lineTo(x, canvasSize.height - margin);
      ctx.stroke();
    }

    // 绘制水平线
    for (let i = 0; i < boardSize; i++) {
      const y = margin + i * cellSize;
      ctx.beginPath();
      ctx.moveTo(margin, y);
      ctx.lineTo(canvasSize.width - margin, y);
      ctx.stroke();
    }

    // 绘制星位
    const starPoints = boardSize === 19 ? 
      [[3, 3], [9, 3], [15, 3], [3, 9], [9, 9], [15, 9], [3, 15], [9, 15], [15, 15]] :
      boardSize === 13 ? 
      [[3, 3], [6, 6], [9, 3], [3, 6], [6, 3], [9, 6], [3, 9], [6, 9], [9, 9]] :
      [[2, 2], [6, 2], [10, 2], [2, 6], [6, 6], [10, 6], [2, 10], [6, 10], [10, 10]];

    ctx.fillStyle = '#000000';
    starPoints.forEach(([x, y]) => {
      const point = calculatePoint(x, y);
      ctx.beginPath();
      ctx.arc(point.x, point.y, 3, 0, Math.PI * 2);
      ctx.fill();
    });
  }, [canvasSize, margin, boardSize, calculatePoint]);

  // 渲染坐标标记
  const renderCoordinates = useCallback((ctx: CanvasRenderingContext2D) => {
    if (!showCoordinates) return;

    ctx.fillStyle = '#666666';
    ctx.font = '12px Arial';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';

    const cellSize = (canvasSize.width - 2 * margin) / (boardSize - 1);

    // 绘制列标记 (A-T, 跳过I)
    const letters = 'ABCDEFGHJKLMNOPQRST';
    for (let i = 0; i < boardSize; i++) {
      const x = margin + i * cellSize;
      const letter = letters[i];
      
      // 顶部标记
      ctx.fillText(letter, x, margin - 15);
      
      // 底部标记
      ctx.fillText(letter, x, canvasSize.height - margin + 15);
    }

    // 绘制行标记 (1-19)
    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';
    for (let i = 0; i < boardSize; i++) {
      const y = margin + i * cellSize;
      const number = boardSize - i;
      
      // 左侧标记
      ctx.fillText(number.toString(), margin - 15, y);
      
      // 右侧标记
      ctx.textAlign = 'left';
      ctx.fillText(number.toString(), canvasSize.width - margin + 15, y);
      ctx.textAlign = 'right';
    }
  }, [canvasSize, margin, boardSize, showCoordinates]);

  // 渲染棋子
  const renderStones = useCallback((ctx: CanvasRenderingContext2D) => {
    const cellSize = (canvasSize.width - 2 * margin) / (boardSize - 1);

    board.forEach((row, y) => {
      row.forEach((stone, x) => {
        if (stone && stone.player) {
          const point = calculatePoint(x, y);
          const radius = cellSize * 0.4;

          // 绘制棋子阴影
          ctx.fillStyle = 'rgba(0, 0, 0, 0.3)';
          ctx.beginPath();
          ctx.arc(point.x + 2, point.y + 2, radius, 0, Math.PI * 2);
          ctx.fill();

          // 绘制棋子
          const gradient = ctx.createRadialGradient(
            point.x - radius * 0.3, point.y - radius * 0.3, 0,
            point.x, point.y, radius
          );

          if (stone.player === 'black') {
            gradient.addColorStop(0, '#444444');
            gradient.addColorStop(0.7, '#000000');
            gradient.addColorStop(1, '#000000');
          } else {
            gradient.addColorStop(0, '#FFFFFF');
            gradient.addColorStop(0.7, '#FFFFFF');
            gradient.addColorStop(1, '#CCCCCC');
          }

          ctx.fillStyle = gradient;
          ctx.beginPath();
          ctx.arc(point.x, point.y, radius, 0, Math.PI * 2);
          ctx.fill();

          // 绘制棋子边框
          ctx.strokeStyle = stone.player === 'black' ? '#000000' : '#CCCCCC';
          ctx.lineWidth = 1;
          ctx.stroke();

          // 标记最后一手
          if (lastMove && lastMove.x === x && lastMove.y === y) {
            ctx.fillStyle = stone.player === 'black' ? '#FF0000' : '#FF0000';
            ctx.beginPath();
            ctx.arc(point.x, point.y, 4, 0, Math.PI * 2);
            ctx.fill();
          }
        }
      });
    });
  }, [board, boardSize, calculatePoint, canvasSize, margin, lastMove]);

  // 渲染交互指示器
  const renderInteractionIndicators = useCallback((ctx: CanvasRenderingContext2D) => {
    const cellSize = (canvasSize.width - 2 * margin) / (boardSize - 1);

    // 渲染悬停位置
    if (hoveredPosition) {
      const point = calculatePoint(hoveredPosition.x, hoveredPosition.y);
      const radius = cellSize * 0.4;

      ctx.fillStyle = currentPlayer === 'black' ? 
        'rgba(0, 0, 0, 0.3)' : 'rgba(255, 255, 255, 0.5)';
      ctx.beginPath();
      ctx.arc(point.x, point.y, radius * 0.8, 0, Math.PI * 2);
      ctx.fill();
    }

    // 渲染选中位置
    if (selectedPosition) {
      const point = calculatePoint(selectedPosition.x, selectedPosition.y);
      const radius = cellSize * 0.4;

      ctx.strokeStyle = '#FF0000';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(point.x, point.y, radius * 0.9, 0, Math.PI * 2);
      ctx.stroke();
    }

    // 渲染合法落子点（提示）
    if (!showDrawingTools && hoveredPosition) {
      const point = calculatePoint(hoveredPosition.x, hoveredPosition.y);
      
      ctx.fillStyle = currentPlayer === 'black' ? '#000000' : '#FFFFFF';
      ctx.beginPath();
      ctx.arc(point.x, point.y, 3, 0, Math.PI * 2);
      ctx.fill();
    }
  }, [hoveredPosition, selectedPosition, currentPlayer, canvasSize, margin, boardSize, calculatePoint, showDrawingTools]);

  // 渲染绘图层
  const renderDrawingLayer = useCallback((ctx: CanvasRenderingContext2D) => {
    if (!drawingLayer || !showDrawingTools) return;

    ctx.save();
    ctx.globalAlpha = 0.8;

    drawingLayer.forEach((drawing: any) => {
      ctx.strokeStyle = drawing.color || '#FF0000';
      ctx.lineWidth = drawing.size || 2;
      ctx.beginPath();

      switch (drawing.type) {
        case 'arrow':
          // 绘制箭头
          if (drawing.start && drawing.end) {
            const startPoint = calculatePoint(drawing.start.x, drawing.start.y);
            const endPoint = calculatePoint(drawing.end.x, drawing.end.y);
            
            ctx.moveTo(startPoint.x, startPoint.y);
            ctx.lineTo(endPoint.x, endPoint.y);
            
            // 箭头头部
            const angle = Math.atan2(endPoint.y - startPoint.y, endPoint.x - startPoint.x);
            const arrowLength = 15;
            
            ctx.lineTo(
              endPoint.x - arrowLength * Math.cos(angle - Math.PI / 6),
              endPoint.y - arrowLength * Math.sin(angle - Math.PI / 6)
            );
            ctx.moveTo(endPoint.x, endPoint.y);
            ctx.lineTo(
              endPoint.x - arrowLength * Math.cos(angle + Math.PI / 6),
              endPoint.y - arrowLength * Math.sin(angle + Math.PI / 6)
            );
          }
          break;
          
        case 'circle':
          // 绘制圆圈
          if (drawing.center && drawing.radius) {
            const center = calculatePoint(drawing.center.x, drawing.center.y);
            ctx.arc(center.x, center.y, drawing.radius * cellSize, 0, Math.PI * 2);
          }
          break;
          
        case 'freehand':
          // 绘制手绘线条
          if (drawing.points && drawing.points.length > 1) {
            drawing.points.forEach((point: any, index: number) => {
              const canvasPoint = calculatePoint(point.x, point.y);
              if (index === 0) {
                ctx.moveTo(canvasPoint.x, canvasPoint.y);
              } else {
                ctx.lineTo(canvasPoint.x, canvasPoint.y);
              }
            });
          }
          break;
      }
      
      ctx.stroke();
    });

    ctx.restore();
  }, [drawingLayer, showDrawingTools, calculatePoint, cellSize]);

  // 主渲染函数
  const render = useCallback(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    // 设置画布尺寸
    canvas.width = canvasSize.width;
    canvas.height = canvasSize.height;

    // 渲染各个层
    renderBoardBackground(ctx);
    renderGridLines(ctx);
    renderCoordinates(ctx);
    renderStones(ctx);
    renderDrawingLayer(ctx);
    renderInteractionIndicators(ctx);
  }, [
    canvasSize,
    renderBoardBackground,
    renderGridLines,
    renderCoordinates,
    renderStones,
    renderDrawingLayer,
    renderInteractionIndicators
  ]);

  // 处理鼠标点击
  const handleCanvasClick = useCallback((event: React.MouseEvent<HTMLCanvasElement>) => {
    const gridPos = calculateGridPosition(event.clientX, event.clientY);
    if (!gridPos) return;

    if (showDrawingTools && selectedTool !== 'none') {
      // 绘图模式
      onDraw(selectedTool, gridPos.x, gridPos.y);
    } else {
      // 落子模式
      onMove(gridPos.x, gridPos.y);
    }
  }, [calculateGridPosition, showDrawingTools, selectedTool, onDraw, onMove]);

  // 处理鼠标移动
  const handleCanvasMouseMove = useCallback((event: React.MouseEvent<HTMLCanvasElement>) => {
    const gridPos = calculateGridPosition(event.clientX, event.clientY);
    if (gridPos) {
      onHover(gridPos.x, gridPos.y);
    } else {
      onLeave();
    }
  }, [calculateGridPosition, onHover, onLeave]);

  // 处理鼠标离开
  const handleCanvasMouseLeave = useCallback(() => {
    onLeave();
  }, [onLeave]);

  // 调整画布大小
  useEffect(() => {
    const updateCanvasSize = () => {
      if (containerRef.current) {
        const containerWidth = containerRef.current.clientWidth;
        const size = Math.min(containerWidth, 600);
        setCanvasSize({ width: size, height: size });
        setMargin(size * 0.067); // 保持边距比例
      }
    };

    updateCanvasSize();
    window.addEventListener('resize', updateCanvasSize);
    return () => window.removeEventListener('resize', updateCanvasSize);
  }, []);

  // 当棋盘状态变化时重新渲染
  useEffect(() => {
    render();
  }, [render]);

  // 当组件挂载时设置初始渲染
  useEffect(() => {
    render();
  }, []);

  return (
    <div 
      ref={containerRef}
      className="game-board-container"
      style={{ 
        width: canvasSize.width, 
        height: canvasSize.height,
        maxWidth: '100%',
        maxHeight: '100%'
      }}
    >
      <canvas
        ref={canvasRef}
        className="game-board-canvas"
        onClick={handleCanvasClick}
        onMouseMove={handleCanvasMouseMove}
        onMouseLeave={handleCanvasMouseLeave}
        style={{
          cursor: showDrawingTools ? 'crosshair' : 'pointer',
          border: '2px solid #8B4513',
          borderRadius: '8px',
          boxShadow: '0 8px 32px rgba(0, 0, 0, 0.3)'
        }}
      />
    </div>
  );
};

// 导出辅助函数
export const calculatePoint = (gridX: number, gridY: number, boardSize: number, canvasSize: number, margin: number): Point => {
  const cellSize = (canvasSize - 2 * margin) / (boardSize - 1);
  return {
    x: margin + gridX * cellSize,
    y: margin + gridY * cellSize
  };
};

export const calculateGridPosition = (clientX: number, clientY: number, canvasRect: DOMRect, boardSize: number, canvasSize: number, margin: number): Position | null => {
  const x = clientX - canvasRect.left;
  const y = clientY - canvasRect.top;

  if (x < margin || x > canvasSize - margin || 
      y < margin || y > canvasSize - margin) {
    return null;
  }

  const cellSize = (canvasSize - 2 * margin) / (boardSize - 1);
  const gridX = Math.round((x - margin) / cellSize);
  const gridY = Math.round((y - margin) / cellSize);

  if (gridX >= 0 && gridX < boardSize && gridY >= 0 && gridY < boardSize) {
    return { x: gridX, y: gridY };
  }

  return null;
};

// 样式定义
export const gameBoardStyles = `
.game-board-container {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
  background: linear-gradient(145deg, #f0f0f0, #e6e6e6);
  border-radius: 16px;
  box-shadow: inset 0 4px 12px rgba(0, 0, 0, 0.1);
}

.game-board-canvas {
  display: block;
  background: #DEB887;
  border-radius: 8px;
  transition: transform 0.2s ease;
}

.game-board-canvas:hover {
  transform: scale(1.02);
}

@media (max-width: 768px) {
  .game-board-container {
    padding: 10px;
  }
  
  .game-board-canvas {
    max-width: 100%;
    height: auto;
  }
}
`;