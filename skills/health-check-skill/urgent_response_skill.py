"""
紧急响应技能 - 确保对用户"立刻开始"等紧急指令的快速响应
优先级: IMMEDIATE (0秒响应级别)
作者: VoiceBot  
创建时间: 2026年2月11日
版本: 1.0.0
"""

import re
import time
from typing import Dict, List, Any
from enum import Enum

class ResponsePriority(Enum):
    """响应优先级"""
    IMMEDIATE = "immediate"      # 0秒延迟 - 立即执行
    URGENT = "urgent"           # <30秒
    HIGH = "high"               # <2分钟  
    NORMAL = "normal"           # <5分钟
    LOW = "low"                 # <10分钟

class UrgentResponseSkill:
    """紧急响应技能"""
    
    def __init__(self):
        self.emergency_keywords = [
            "立刻开始", 
            "立即开始", 
            "马上开始",
            "立刻",
            "立即", 
            "马上",
            "立即开发",
            "马上开发",
            "快点开始"
        ]
        
        self.response_time_thresholds = {
            ResponsePriority.IMMEDIATE: 0,        # 0秒
            ResponsePriority.URGENT: 30,          # 30秒
            ResponsePriority.HIGH: 120,           # 2分钟
            ResponsePriority.NORMAL: 300,         # 5分钟
            ResponsePriority.LOW: 600             # 10分钟
        }
        
        # 响应时间记录
        self.response_times = []
        self.total_responses = 0
        
    def detect_emergency(self, instruction: str) -> Dict[str, Any]:
        """
        检测紧急指令
        
        Args:
            instruction: 用户指令
            
        Returns:
            {
                "is_emergency": bool,
                "priority": ResponsePriority,
                "detected_keywords": List[str],
                "confidence": float
            }
        """
        detected_keywords = []
        
        # 检测紧急关键词
        for keyword in self.emergency_keywords:
            if keyword in instruction:
                detected_keywords.append(keyword)
        
        is_emergency = len(detected_keywords) > 0
        priority = self._calculate_priority(detected_keywords, instruction)
        
        # 计算置信度
        confidence = min(len(detected_keywords) / len(self.emergency_keywords), 1.0)
        
        return {
            "is_emergency": is_emergency,
            "priority": priority,
            "detected_keywords": detected_keywords,
            "confidence": confidence
        }
    
    def _calculate_priority(self, keywords: List[str], instruction: str) -> ResponsePriority:
        """计算响应优先级"""
        # 完全匹配"立刻开始"或"立即开始" - 最高优先级
        exact_matches = [
            "立刻开始", 
            "立即开始", 
            "马上开始",
            "立即开发",
            "马上开发"
        ]
        
        if any(match in instruction for match in exact_matches):
            return ResponsePriority.IMMEDIATE
        
        # 部分匹配
        if len(keywords) >= 2:
            return ResponsePriority.URGENT
        
        if len(keywords) == 1:
            return ResponsePriority.HIGH
        
        return ResponsePriority.NORMAL
    
    def execute_emergency_response(self, instruction: str, task_handler) -> Dict[str, Any]:
        """
        执行紧急响应
        
        Args:
            instruction: 用户指令
            task_handler: 任务处理函数
            
        Returns:
            {
                "response_time": float,
                "start_time": float,
                "end_time": float,
                "priority": ResponsePriority,
                "executed": bool,
                "result": Any
            }
        """
        start_time = time.time()
        
        # 检测紧急程度
        detection = self.detect_emergency(instruction)
        
        if not detection["is_emergency"]:
            return {
                "response_time": 0,
                "start_time": start_time,
                "end_time": start_time,
                "priority": ResponsePriority.NORMAL,
                "executed": False,
                "error": "不是紧急指令"
            }
        
        print(f"🚀 检测到紧急指令: {instruction}")
        print(f"⚡ 优先级: {detection['priority'].value}")
        print(f"🔍 识别关键词: {detection['detected_keywords']}")
        
        # 立即确认收到指令
        print(f"✅ 已确认收到指令，立即开始执行...")
        
        # 记录开始时间
        execution_start = time.time()
        
        try:
            # 执行紧急任务
            result = task_handler()
            
            end_time = time.time()
            response_time = end_time - start_time
            
            # 记录响应时间
            self._record_response_time(response_time, detection["priority"])
            
            print(f"🎉 紧急任务执行完成!")
            print(f"⏱️  响应时间: {response_time:.2f}秒")
            print(f"📊 优先级: {detection['priority'].value}")
            
            return {
                "response_time": response_time,
                "start_time": start_time,
                "end_time": end_time,
                "priority": detection["priority"],
                "executed": True,
                "result": result
            }
            
        except Exception as e:
            end_time = time.time()
            response_time = end_time - start_time
            
            print(f"❌ 紧急任务执行失败: {e}")
            
            return {
                "response_time": response_time,
                "start_time": start_time,
                "end_time": end_time,
                "priority": detection["priority"],
                "executed": False,
                "error": str(e)
            }
    
    def _record_response_time(self, response_time: float, priority: ResponsePriority):
        """记录响应时间"""
        self.response_times.append({
            "time": response_time,
            "priority": priority.value,
            "timestamp": time.time()
        })
        
        self.total_responses += 1
        
        # 保持最近100条记录
        if len(self.response_times) > 100:
            self.response_times = self.response_times[-100:]
    
    def get_performance_stats(self) -> Dict[str, Any]:
        """获取性能统计"""
        if not self.response_times:
            return {"message": "暂无响应时间记录"}
        
        # 计算平均响应时间
        avg_time = sum(r["time"] for r in self.response_times) / len(self.response_times)
        
        # 按优先级统计
        priority_stats = {}
        for priority in ResponsePriority:
            priority_times = [r["time"] for r in self.response_times if r["priority"] == priority.value]
            if priority_times:
                priority_stats[priority.value] = {
                    "count": len(priority_times),
                    "avg_time": sum(priority_times) / len(priority_times),
                    "min_time": min(priority_times),
                    "max_time": max(priority_times)
                }
        
        return {
            "total_responses": self.total_responses,
            "average_response_time": avg_time,
            "priority_statistics": priority_stats,
            "recent_responses": self.response_times[-10:]  # 最近10条
        }
    
    def is_immediate_response_required(self, instruction: str) -> bool:
        """是否需要立即响应"""
        detection = self.detect_emergency(instruction)
        return detection["is_emergency"] and detection["priority"] == ResponsePriority.IMMEDIATE
    
    def optimize_response_flow(self, instruction: str) -> List[str]:
        """优化响应流程"""
        detection = self.detect_emergency(instruction)
        
        if not detection["is_emergency"]:
            return ["normal_flow"]  # 正常流程
        
        if detection["priority"] == ResponsePriority.IMMEDIATE:
            return [
                "immediate_confirmation",
                "skip_analysis", 
                "direct_execution",
                "immediate_feedback"
            ]
        
        return ["urgency_confirmation", "streamlined_execution"]

# 工具函数
def create_emergency_handler(task_func):
    """创建紧急处理器"""
    def handler():
        print(f"🔥 执行紧急任务: {task_func.__name__}")
        
        # 测量执行时间
        start = time.time()
        result = task_func()
        end = time.time()
        
        print(f"✅ 任务完成，耗时: {end - start:.2f}秒")
        return result
    
    return handler

# 使用示例
if __name__ == "__main__":
    # 创建紧急响应技能
    urgent_skill = UrgentResponseSkill()
    
    # 示例1: 检测紧急指令
    test_instructions = [
        "health-check-skill 这个开发进度？",
        "立刻开始开发health-check-skill",
        "立即开始",
        "马上做这个任务",
        "这个任务等一下再做"
    ]
    
    print("=== 紧急指令检测测试 ===")
    for instruction in test_instructions:
        detection = urgent_skill.detect_emergency(instruction)
        print(f"\n指令: '{instruction}'")
        print(f"是否紧急: {detection['is_emergency']}")
        print(f"优先级: {detection['priority'].value}")
        print(f"识别关键词: {detection['detected_keywords']}")
        print(f"置信度: {detection['confidence']:.2f}")
    
    # 示例2: 执行紧急响应
    print("\n=== 紧急响应执行测试 ===")
    
    def sample_urgent_task():
        """示例紧急任务"""
        time.sleep(0.1)  # 模拟任务执行时间
        return "任务完成成功"
    
    # 测试普通指令
    result1 = urgent_skill.execute_emergency_response(
        "这个任务等一下再做", 
        sample_urgent_task
    )
    print(f"普通指令结果: {result1}")
    
    # 测试紧急指令  
    result2 = urgent_skill.execute_emergency_response(
        "立刻开始开发", 
        sample_urgent_task
    )
    print(f"紧急指令结果: {result2}")
    
    # 性能统计
    print("\n=== 性能统计 ===")
    stats = urgent_skill.get_performance_stats()
    print(f"总响应次数: {stats['total_responses']}")
    print(f"平均响应时间: {stats['average_response_time']:.2f}秒")
    
    # 优化流程
    print("\n=== 响应流程优化 ===")
    for instruction in test_instructions:
        optimized_flow = urgent_skill.optimize_response_flow(instruction)
        print(f"指令: '{instruction}' -> 优化流程: {optimized_flow}")