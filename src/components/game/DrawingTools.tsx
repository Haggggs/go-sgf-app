/**
 * 绘图工具组件
 * 提供围棋分析中的各种绘图标记功能
 */

import React, { useState, useRef, useEffect } from 'react';
import { ToolType } from '../types/game';

interface DrawingToolsProps {
  selectedTool: ToolType;
  onToolChange: (tool: ToolType) => void;
  onClose: () => void;
  color?: string;
  size?: number;
}

interface ToolButton {
  id: ToolType;
  icon: string;
  label: string;
  description: string;
  color: string;
}

interface ColorOption {
  name: string;
  value: string;
  rgb: string;
}

interface SizeOption {
  size: number;
  label: string;
}

export const DrawingTools: React.FC<DrawingToolsProps> = ({
  selectedTool,
  onToolChange,
  onClose,
  color = '#FF0000',
  size = 3
}) => {
  const [currentColor, setCurrentColor] = useState<string>(color);
  const [currentSize, setCurrentSize] = useState<number>(size);
  const [showColorPicker, setShowColorPicker] = useState<boolean>(false);
  const [customColor, setCustomColor] = useState<string>('#FF0000');
  const canvasRef = useRef<HTMLCanvasElement>(null);

  // 工具定义
  const tools: ToolButton[] = [
    {
      id: 'none',
      icon: '🎯',
      label: '对弈',
      description: '切换回对弈模式',
      color: '#4CAF50'
    },
    {
      id: 'arrow',
      icon: '➡️',
      label: '箭头',
      description: '绘制分析箭头',
      color: '#FF0000'
    },
    {
      id: 'circle',
      icon: '⭕',
      label: '圆圈',
      description: '标记重点区域',
      color: '#2196F3'
    },
    {
      id: 'triangle',
      icon: '🔺',
      label: '三角',
      description: '标注三角点',
      color: '#FF9800'
    },
    {
      id: 'square',
      icon: '⬜',
      label: '方框',
      description: '框选区域',
      color: '#9C27B0'
    },
    {
      id: 'number',
      icon: '123',
      label: '数字',
      description: '添加手数标记',
      color: '#000000'
    },
    {
      id: 'freehand',
      icon: '✏️',
      label: '手绘',
      description: '自由绘制',
      color: '#795548'
    }
  ];

  // 颜色选项
  const colorOptions: ColorOption[] = [
    { name: '红色', value: '#FF0000', rgb: '255, 0, 0' },
    { name: '蓝色', value: '#2196F3', rgb: '33, 150, 243' },
    { name: '绿色', value: '#4CAF50', rgb: '76, 175, 80' },
    { name: '黄色', value: '#FFEB3B', rgb: '255, 235, 59' },
    { name: '紫色', value: '#9C27B0', rgb: '156, 39, 176' },
    { name: '橙色', value: '#FF9800', rgb: '255, 152, 0' },
    { name: '黑色', value: '#000000', rgb: '0, 0, 0' },
    { name: '白色', value: '#FFFFFF', rgb: '255, 255, 255' }
  ];

  // 尺寸选项
  const sizeOptions: SizeOption[] = [
    { size: 1, label: '细' },
    { size: 2, label: '中' },
    { size: 3, label: '粗' },
    { size: 5, label: '特粗' },
    { size: 8, label: '超粗' }
  ];

  // 工具按钮点击处理
  const handleToolClick = (tool: ToolType) => {
    onToolChange(tool);
    if (tool !== 'none') {
      // 如果选择绘图工具，保持面板打开
      return;
    }
    // 如果选择对弈模式，关闭面板
    onClose();
  };

  // 颜色选择处理
  const handleColorSelect = (colorValue: string) => {
    setCurrentColor(colorValue);
    setShowColorPicker(false);
  };

  // 自定义颜色处理
  const handleCustomColorChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setCustomColor(value);
    setCurrentColor(value);
  };

  // 尺寸选择处理
  const handleSizeSelect = (sizeValue: number) => {
    setCurrentSize(sizeValue);
  };

  // 渲染工具按钮
  const renderToolButtons = () => {
    return tools.map((tool) => (
      <button
        key={tool.id}
        className={`tool-button ${selectedTool === tool.id ? 'active' : ''}`}
        onClick={() => handleToolClick(tool.id)}
        title={`${tool.label}: ${tool.description}`}
        style={{
          backgroundColor: selectedTool === tool.id ? tool.color : 'transparent',
          borderColor: tool.color
        }}
      >
        <span className="tool-icon">{tool.icon}</span>
        <span className="tool-label">{tool.label}</span>
        {selectedTool === tool.id && (
          <span className="tool-checkmark">✓</span>
        )}
      </button>
    ));
  };

  // 渲染颜色选项
  const renderColorOptions = () => {
    return colorOptions.map((colorOption) => (
      <button
        key={colorOption.value}
        className="color-option"
        onClick={() => handleColorSelect(colorOption.value)}
        style={{
          backgroundColor: colorOption.value,
          borderColor: currentColor === colorOption.value ? '#333' : 'transparent'
        }}
        title={colorOption.name}
      >
        <span className="color-name">{colorOption.name}</span>
      </button>
    ));
  };

  // 渲染尺寸选项
  const renderSizeOptions = () => {
    return sizeOptions.map((sizeOption) => (
      <button
        key={sizeOption.size}
        className="size-option"
        onClick={() => handleSizeSelect(sizeOption.size)}
        style={{
          backgroundColor: currentSize === sizeOption.size ? '#f0f0f0' : 'transparent',
          borderColor: currentSize === sizeOption.size ? '#2196F3' : '#ddd'
        }}
      >
        <div className="size-preview" style={{ height: sizeOption.size * 2 + 'px' }} />
        <span className="size-label">{sizeOption.label}</span>
      </button>
    ));
  };

  // 渲染颜色选择器
  const renderColorPicker = () => {
    if (!showColorPicker) return null;

    return (
      <div className="color-picker">
        <div className="color-presets">
          <h4>预设颜色</h4>
          <div className="color-grid">
            {renderColorOptions()}
          </div>
        </div>
        
        <div className="custom-color">
          <h4>自定义颜色</h4>
          <div className="custom-color-input">
            <input
              type="color"
              value={customColor}
              onChange={handleCustomColorChange}
              className="color-input"
            />
            <input
              type="text"
              value={customColor}
              onChange={handleCustomColorChange}
              className="color-text"
              maxLength={7}
            />
          </div>
          <div className="color-preview" style={{ backgroundColor: customColor }}>
            当前颜色
          </div>
        </div>
      </div>
    );
  };

  // 渲染工具预览
  const renderToolPreview = () => {
    if (selectedTool === 'none') return null;

    return (
      <div className="tool-preview">
        <h4>工具预览</h4>
        <div className="preview-canvas">
          <canvas
            ref={canvasRef}
            width={200}
            height={100}
            className="preview-canvas-element"
          />
        </div>
        <div className="preview-info">
          <div className="current-settings">
            <span>工具: {tools.find(t => t.id === selectedTool)?.label}</span>
            <span>颜色: <span style={{ color: currentColor }}>{currentColor}</span></span>
            <span>粗细: {currentSize}px</span>
          </div>
        </div>
      </div>
    );
  };

  // 更新预览画布
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    // 清空画布
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = currentColor;
    ctx.fillStyle = currentColor;
    ctx.lineWidth = currentSize;

    // 绘制工具预览
    switch (selectedTool) {
      case 'arrow':
        // 绘制箭头
        ctx.beginPath();
        ctx.moveTo(20, 50);
        ctx.lineTo(150, 50);
        ctx.stroke();
        
        // 箭头头部
        ctx.beginPath();
        ctx.moveTo(150, 50);
        ctx.lineTo(135, 40);
        ctx.moveTo(150, 50);
        ctx.lineTo(135, 60);
        ctx.stroke();
        break;

      case 'circle':
        // 绘制圆圈
        ctx.beginPath();
        ctx.arc(100, 50, 30, 0, Math.PI * 2);
        ctx.stroke();
        break;

      case 'triangle':
        // 绘制三角
        ctx.beginPath();
        ctx.moveTo(100, 20);
        ctx.lineTo(70, 80);
        ctx.lineTo(130, 80);
        ctx.closePath();
        ctx.stroke();
        break;

      case 'square':
        // 绘制方框
        ctx.strokeRect(70, 30, 60, 40);
        break;

      case 'number':
        // 绘制数字
        ctx.font = `${currentSize * 8}px Arial`;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText('1', 100, 50);
        break;

      case 'freehand':
        // 绘制手绘线条
        ctx.beginPath();
        ctx.moveTo(20, 80);
        ctx.quadraticCurveTo(60, 20, 100, 50);
        ctx.quadraticCurveTo(140, 80, 180, 40);
        ctx.stroke();
        break;

      default:
        break;
    }
  }, [selectedTool, currentColor, currentSize]);

  return (
    <div className="drawing-tools-panel">
      {/* 面板头部 */}
      <div className="panel-header">
        <h3>绘图工具</h3>
        <button className="close-btn" onClick={onClose} title="关闭">
          ✕
        </button>
      </div>

      {/* 工具选择 */}
      <div className="tool-selection">
        <h4>选择工具</h4>
        <div className="tool-buttons">
          {renderToolButtons()}
        </div>
      </div>

      {/* 颜色选择 */}
      <div className="color-selection">
        <div className="color-header">
          <h4>颜色</h4>
          <button 
            className="color-toggle"
            onClick={() => setShowColorPicker(!showColorPicker)}
          >
            {showColorPicker ? '收起' : '展开'}
          </button>
        </div>
        {showColorPicker && renderColorPicker()}
        {!showColorPicker && (
          <div className="current-color">
            <div 
              className="color-sample"
              style={{ backgroundColor: currentColor }}
            />
            <span className="color-value">{currentColor}</span>
          </div>
        )}
      </div>

      {/* 尺寸选择 */}
      <div className="size-selection">
        <h4>粗细</h4>
        <div className="size-options">
          {renderSizeOptions()}
        </div>
      </div>

      {/* 工具预览 */}
      {renderToolPreview()}

      {/* 快捷键提示 */}
      <div className="shortcuts">
        <h4>快捷键</h4>
        <div className="shortcut-list">
          <div className="shortcut-item">
            <kbd>Esc</kbd>
            <span>关闭面板</span>
          </div>
          <div className="shortcut-item">
            <kbd>1-7</kbd>
            <span>快速选择工具</span>
          </div>
          <div className="shortcut-item">
            <kbd>Ctrl+Z</kbd>
            <span>撤销</span>
          </div>
          <div className="shortcut-item">
            <kbd>Ctrl+Y</kbd>
            <span>重做</span>
          </div>
        </div>
      </div>

      {/* 操作按钮 */}
      <div className="action-buttons">
        <button className="action-btn clear-btn" onClick={onClose}>
          完成绘图
        </button>
        <button className="action-btn undo-btn">
          撤销 (Ctrl+Z)
        </button>
        <button className="action-btn redo-btn">
          重做 (Ctrl+Y)
        </button>
      </div>
    </div>
  );
};

// 样式定义
export const drawingToolsStyles = `
.drawing-tools-panel {
  position: absolute;
  top: 20px;
  right: 20px;
  background: rgba(255, 255, 255, 0.98);
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
  z-index: 1000;
  min-width: 280px;
  max-width: 320px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
}

.panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 1px solid #eee;
}

.panel-header h3 {
  margin: 0;
  font-size: 18px;
  font-weight: bold;
  color: #333;
}

.close-btn {
  background: none;
  border: none;
  font-size: 20px;
  cursor: pointer;
  padding: 4px 8px;
  border-radius: 4px;
  transition: all 0.2s;
}

.close-btn:hover {
  background: rgba(0, 0, 0, 0.1);
}

.tool-selection {
  margin-bottom: 20px;
}

.tool-selection h4 {
  margin: 0 0 12px 0;
  font-size: 14px;
  font-weight: 600;
  color: #555;
}

.tool-buttons {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
}

.tool-button {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 12px 8px;
  border: 2px solid #ddd;
  border-radius: 8px;
  background: transparent;
  cursor: pointer;
  transition: all 0.2s;
  min-height: 70px;
  position: relative;
}

.tool-button:hover {
  border-color: #2196F3;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(33, 150, 243, 0.2);
}

.tool-button.active {
  border-color: #2196F3;
  background: rgba(33, 150, 243, 0.1);
  box-shadow: 0 4px 12px rgba(33, 150, 243, 0.3);
}

.tool-icon {
  font-size: 20px;
  margin-bottom: 4px;
}

.tool-label {
  font-size: 11px;
  font-weight: 500;
  color: #666;
}

.tool-checkmark {
  position: absolute;
  top: 4px;
  right: 4px;
  background: #4CAF50;
  color: white;
  border-radius: 50%;
  width: 16px;
  height: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
  font-weight: bold;
}

.color-selection {
  margin-bottom: 20px;
}

.color-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.color-header h4 {
  margin: 0;
  font-size: 14px;
  font-weight: 600;
  color: #555;
}

.color-toggle {
  background: none;
  border: 1px solid #ddd;
  border-radius: 4px;
  padding: 4px 8px;
  cursor: pointer;
  font-size: 12px;
  transition: all 0.2s;
}

.color-toggle:hover {
  border-color: #2196F3;
  background: rgba(33, 150, 243, 0.1);
}

.color-picker {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.color-presets h4,
.custom-color h4 {
  margin: 0 0 8px 0;
  font-size: 12px;
  font-weight: 600;
  color: #666;
}

.color-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 6px;
}

.color-option {
  width: 40px;
  height: 40px;
  border: 2px solid transparent;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.color-option:hover {
  transform: scale(1.1);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
}

.color-option[style*="border-color: #333"] {
  border-color: #333 !important;
  box-shadow: 0 0 0 2px rgba(51, 51, 51, 0.3);
}

.color-name {
  position: absolute;
  bottom: -18px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 10px;
  color: #666;
  white-space: nowrap;
}

.custom-color-input {
  display: flex;
  gap: 8px;
  align-items: center;
}

.color-input {
  width: 50px;
  height: 30px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.color-text {
  flex: 1;
  padding: 6px 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 12px;
  font-family: monospace;
}

.color-preview {
  height: 40px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 12px;
  font-weight: bold;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5);
  margin-top: 8px;
}

.current-color {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px;
  background: #f5f5f5;
  border-radius: 6px;
}

.color-sample {
  width: 24px;
  height: 24px;
  border-radius: 4px;
  border: 1px solid #ddd;
}

.color-value {
  font-family: monospace;
  font-size: 12px;
  color: #666;
}

.size-selection {
  margin-bottom: 20px;
}

.size-selection h4 {
  margin: 0 0 12px 0;
  font-size: 14px;
  font-weight: 600;
  color: #555;
}

.size-options {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.size-option {
  flex: 1;
  min-width: 60px;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 6px;
  background: transparent;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.size-option:hover {
  border-color: #2196F3;
  background: rgba(33, 150, 243, 0.05);
}

.size-option[style*="border-color: #2196F3"] {
  border-color: #2196F3 !important;
  background: rgba(33, 150, 243, 0.1);
}

.size-preview {
  width: 100%;
  background: #333;
  border-radius: 2px;
}

.size-label {
  font-size: 11px;
  color: #666;
}

.tool-preview {
  margin-bottom: 20px;
  padding: 15px;
  background: #f8f8f8;
  border-radius: 8px;
}

.tool-preview h4 {
  margin: 0 0 10px 0;
  font-size: 12px;
  font-weight: 600;
  color: #666;
}

.preview-canvas {
  background: white;
  border-radius: 4px;
  padding: 8px;
  margin-bottom: 8px;
}

.preview-canvas-element {
  border: 1px solid #eee;
  border-radius: 4px;
}

.preview-info {
  font-size: 11px;
  color: #666;
}

.current-settings span {
  display: block;
  margin-bottom: 2px;
}

.shortcuts {
  margin-bottom: 20px;
  padding: 12px;
  background: #f8f8f8;
  border-radius: 8px;
}

.shortcuts h4 {
  margin: 0 0 8px 0;
  font-size: 12px;
  font-weight: 600;
  color: #666;
}

.shortcut-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.shortcut-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 11px;
  color: #666;
}

.shortcut-item kbd {
  background: white;
  border: 1px solid #ddd;
  border-radius: 3px;
  padding: 2px 4px;
  font-family: monospace;
  font-size: 10px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.action-buttons {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.action-btn {
  padding: 8px 16px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 12px;
  font-weight: 500;
  transition: all 0.2s;
}

.clear-btn {
  background: #4CAF50;
  color: white;
}

.clear-btn:hover {
  background: #45a049;
  transform: translateY(-1px);
}

.undo-btn,
.redo-btn {
  background: #f5f5f5;
  color: #666;
  border: 1px solid #ddd;
}

.undo-btn:hover,
.redo-btn:hover {
  background: #eeeeee;
  border-color: #bbb;
}

@media (max-width: 768px) {
  .drawing-tools-panel {
    position: fixed;
    top: 10px;
    right: 10px;
    left: 10px;
    min-width: auto;
    max-width: none;
  }
  
  .tool-buttons {
    grid-template-columns: repeat(2, 1fr);
  }
}
`;