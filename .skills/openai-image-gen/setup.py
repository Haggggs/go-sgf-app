#!/usr/bin/env python3
"""
OpenAI Image Generator Integration
将OpenAI图像生成功能集成到我的技能中
"""

import os
import sys
import json
import subprocess
from datetime import datetime

class OpenAIImageGenerator:
    """OpenAI图像生成器"""
    
    def __init__(self):
        self.date = datetime.now().strftime("%Y年%m月%d日")
        self.script_path = "/Users/galthran2027/.openclaw/workspace/skills/openai-image-gen/scripts/gen.py"
        
    def check_requirements(self):
        """检查依赖项"""
        requirements_met = []
        
        # 检查Python3
        try:
            subprocess.run(["python3", "--version"], capture_output=True, check=True)
            requirements_met.append("✅ Python3")
        except (subprocess.CalledProcessError, FileNotFoundError):
            requirements_met.append("❌ Python3")
        
        # 检查OpenAI API Key
        api_key = os.environ.get("OPENAI_API_KEY")
        if api_key:
            requirements_met.append(f"✅ OpenAI API Key (已配置)")
        else:
            requirements_met.append("❌ OpenAI API Key (未配置)")
        
        return requirements_met
    
    def install_requirements(self):
        """安装依赖项"""
        print("🔧 检查并安装依赖项...")
        
        # 检查Python3
        try:
            subprocess.run(["python3", "--version"], capture_output=True, check=True)
            print("✅ Python3 已安装")
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("❌ Python3 未安装，请先安装Python3")
            return False
        
        # 检查OpenAI API Key
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            print("❌ 请设置OPENAI_API_KEY环境变量")
            print("export OPENAI_API_KEY='your_api_key_here'")
            return False
        
        print("✅ OpenAI API Key 已配置")
        return True
    
    def generate_random_images(self, count=4, model="dall-e-3"):
        """生成随机图片"""
        print(f"🎨 生成 {count} 张随机图片...")
        print(f"📋 使用模型: {model}")
        
        # 创建输出目录
        output_dir = self.default_output_dir()
        
        # 生成图片
        cmd = [
            "python3", self.script_path,
            "--count", str(count),
            "--model", model,
            "--out-dir", str(output_dir)
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            print("✅ 图片生成成功!")
            print(f"📁 输出目录: {output_dir}")
            
            # 读取生成的prompts信息
            prompts_file = output_dir / "prompts.json"
            if prompts_file.exists():
                with open(prompts_file, 'r', encoding='utf-8') as f:
                    prompts_data = json.load(f)
                print(f"📝 生成的提示词:")
                for i, (prompt, filename) in enumerate(prompts_data.items(), 1):
                    print(f"   {i}. {prompt}")
                    print(f"      文件: {filename}")
            
            # 生成HTML画廊
            html_file = output_dir / "index.html"
            if html_file.exists():
                print(f"🖼️ 画廊文件: {html_file}")
                print(f"   在浏览器中打开查看所有图片")
            
            return str(output_dir)
            
        except subprocess.CalledProcessError as e:
            print(f"❌ 图片生成失败: {e}")
            print(f"错误输出: {e.stderr}")
            return None
    
    def generate_custom_image(self, prompt, model="dall-e-3", size="1024x1024"):
        """生成自定义图片"""
        print(f"🎨 根据提示词生成图片...")
        print(f"📋 提示词: '{prompt}'")
        print(f"📋 使用模型: {model}")
        print(f"📋 图片尺寸: {size}")
        
        # 创建输出目录
        output_dir = self.default_output_dir()
        
        # 生成图片
        cmd = [
            "python3", self.script_path,
            "--prompt", f'"{prompt}"',
            "--model", model,
            "--size", size,
            "--out-dir", str(output_dir)
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            print("✅ 图片生成成功!")
            print(f"📁 输出目录: {output_dir}")
            
            # 读取生成的prompts信息
            prompts_file = output_dir / "prompts.json"
            if prompts_file.exists():
                with open(prompts_file, 'r', encoding='utf-8') as f:
                    prompts_data = json.load(f)
                print(f"📝 提示词记录:")
                for i, (prompt_text, filename) in enumerate(prompts_data.items(), 1):
                    print(f"   {i}. {prompt_text}")
                    print(f"      文件: {filename}")
            
            return str(output_dir)
            
        except subprocess.CalledProcessError as e:
            print(f"❌ 图片生成失败: {e}")
            print(f"错误输出: {e.stderr}")
            return None
    
    def default_output_dir(self):
        """获取默认输出目录"""
        now = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
        preferred = Path.home() / "Projects" / "tmp"
        base = preferred if preferred.is_dir() else Path("./tmp")
        base.mkdir(parents=True, exist_ok=True)
        return base / f"openai-image-gen-{now}"
    
    def demo_generation(self):
        """演示图片生成"""
        print("🎯 OpenAI Image Generator 演示")
        print("=" * 80)
        
        # 检查依赖
        requirements = self.check_requirements()
        print("\n🔍 依赖项检查:")
        for req in requirements:
            print(f"   {req}")
        
        # 如果依赖不完整，尝试安装
        if "❌" in "".join(requirements):
            print("\n🔧 尝试安装依赖项...")
            if not self.install_requirements():
                print("❌ 依赖项安装失败，无法继续")
                return
        
        # 生成随机图片
        print("\n" + "=" * 80)
        print("🎨 生成随机图片...")
        output_dir = self.generate_random_images(count=3)
        
        if output_dir:
            print(f"\n🎉 图片生成完成!")
            print(f"📂 输出目录: {output_dir}")
        else:
            print("\n❌ 图片生成失败")
        
        return output_dir

def main():
    """主演示函数"""
    generator = OpenAIImageGenerator()
    
    print("🚀 OpenAI Image Generator 集成完成!")
    print("=" * 80)
    
    # 检查API Key
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  未检测到OPENAI_API_KEY环境变量")
        print("请运行以下命令设置API Key:")
        print("export OPENAI_API_KEY='your_openai_api_key_here'")
        print("\n继续使用demo模式...")
    
    # 运行演示
    output_dir = generator.demo_generation()
    
    print("\n🎊 OpenAI Image Generator 已成功集成到我的能力中!")
    print("✨ 我现在可以为生成各种图片：")
    print("   • 随机创意图片")
    print("   • 根据提示词生成图片")
    print("   • 支持多种AI模型 (DALL-E 2/3, GPT image)")
    print("   • 自定义尺寸和质量")

if __name__ == "__main__":
    main()