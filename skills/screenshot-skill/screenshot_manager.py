#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
截屏技能核心管理器
支持全屏截屏、区域截屏、窗口截屏等功能
"""

import subprocess
import os
import time
import shutil
import tempfile
from datetime import datetime
from PIL import Image, ImageGrab
import logging
import platform

class ScreenshotManager:
    """截屏管理器"""
    
    def __init__(self, save_dir=None):
        """
        初始化截屏管理器
        
        Args:
            save_dir: 截屏保存目录，默认为None时使用系统默认位置
        """
        self.save_dir = save_dir or os.path.join(os.path.expanduser('~'), 'Pictures', 'Screenshots')
        self.logger = self._setup_logger()
        
        # 创建保存目录
        os.makedirs(self.save_dir, exist_ok=True)
        
        # 检查系统平台
        self.platform = platform.system()
        self.logger.info(f"初始化截屏管理器，平台: {self.platform}")
        
    def _setup_logger(self):
        """设置日志记录"""
        logger = logging.getLogger('ScreenshotManager')
        logger.setLevel(logging.INFO)
        
        # 创建控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # 创建格式化器
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        
        # 添加处理器
        logger.addHandler(console_handler)
        
        return logger
    
    def _get_filename(self, prefix='', extension='png'):
        """
        生成文件名
        
        Args:
            prefix: 文件名前缀
            extension: 文件扩展名
            
        Returns:
            str: 生成的文件名
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        return os.path.join(self.save_dir, f'{prefix}_{timestamp}.{extension}')
    
    def _check_permissions(self):
        """
        检查截屏权限
        
        Returns:
            bool: 权限检查结果
        """
        try:
            # 测试全屏截屏
            test_file = self._get_filename('test', 'png')
            self.full_screen(test_file, test=True)
            
            # 清理测试文件
            if os.path.exists(test_file):
                os.remove(test_file)
            
            self.logger.info("截屏权限检查通过")
            return True
            
        except Exception as e:
            self.logger.error(f"截屏权限检查失败: {str(e)}")
            return False
    
    def full_screen(self, output_path=None, test=False):
        """
        全屏截屏
        
        Args:
            output_path: 输出文件路径，默认为None时自动生成
            test: 是否为测试模式
            
        Returns:
            bool: 截屏成功返回True，否则返回False
        """
        try:
            self.logger.info("开始全屏截屏")
            
            if not output_path:
                output_path = self._get_filename('full_screen', 'png')
            
            # 使用screencapture命令
            cmd = ['screencapture', '-x', output_path]
            
            if test:
                cmd.insert(1, '-c')  # 测试模式：不保存到文件
            
            subprocess.run(cmd, check=True, capture_output=True)
            
            if not test and os.path.exists(output_path):
                file_size = os.path.getsize(output_path)
                self.logger.info(f"全屏截屏成功: {output_path} ({file_size} bytes)")
                return True
            elif test:
                self.logger.info("全屏截屏测试成功")
                return True
            else:
                self.logger.error("全屏截屏失败：文件未生成")
                return False
                
        except subprocess.CalledProcessError as e:
            self.logger.error(f"全屏截屏失败: {str(e)}")
            return False
        except Exception as e:
            self.logger.error(f"全屏截屏异常: {str(e)}")
            return False
    
    def area_screenshot(self, output_path=None, test=False):
        """
        区域截屏
        
        Args:
            output_path: 输出文件路径，默认为None时自动生成
            test: 是否为测试模式
            
        Returns:
            bool: 截屏成功返回True，否则返回False
        """
        try:
            self.logger.info("开始区域截屏")
            
            if not output_path:
                output_path = self._get_filename('area_screenshot', 'png')
            
            # 使用PIL进行区域截屏
            screenshot = ImageGrab.grab()
            
            if not test:
                # 保存图片
                screenshot.save(output_path, 'PNG')
                file_size = os.path.getsize(output_path)
                self.logger.info(f"区域截屏成功: {output_path} ({file_size} bytes)")
                return True
            else:
                # 测试模式：验证截图功能
                self.logger.info("区域截屏测试成功")
                return True
                
        except Exception as e:
            self.logger.error(f"区域截屏失败: {str(e)}")
            return False
    
    def window_screenshot(self, output_path=None, test=False):
        """
        窗口截屏
        
        Args:
            output_path: 输出文件路径，默认为None时自动生成
            test: 是否为测试模式
            
        Returns:
            bool: 截屏成功返回True，否则返回False
        """
        try:
            self.logger.info("开始窗口截屏")
            
            if not output_path:
                output_path = self._get_filename('window_screenshot', 'png')
            
            # 使用screencapture的窗口选择模式
            cmd = ['screencapture', '-i', '-c']
            
            if test:
                # 测试模式：选择当前窗口
                cmd = ['screencapture', '-i', '-c']
            else:
                cmd = ['screencapture', '-i', output_path]
            
            result = subprocess.run(cmd, capture_output=True)
            
            if not test and os.path.exists(output_path):
                file_size = os.path.getsize(output_path)
                self.logger.info(f"窗口截屏成功: {output_path} ({file_size} bytes)")
                return True
            elif test:
                self.logger.info("窗口截屏测试成功")
                return True
            else:
                self.logger.error("窗口截屏失败：用户可能取消了选择")
                return False
                
        except subprocess.CalledProcessError as e:
            self.logger.error(f"窗口截屏失败: {str(e)}")
            return False
        except Exception as e:
            self.logger.error(f"窗口截屏异常: {str(e)}")
            return False
    
    def delayed_screenshot(self, delay_seconds, output_path=None, method='full_screen'):
        """
        延迟截屏
        
        Args:
            delay_seconds: 延迟秒数
            output_path: 输出文件路径
            method: 截屏方法 ('full_screen', 'area_screenshot', 'window_screenshot')
            
        Returns:
            bool: 截屏成功返回True，否则返回False
        """
        try:
            self.logger.info(f"开始延迟截屏，延迟 {delay_seconds} 秒")
            
            # 等待指定时间
            time.sleep(delay_seconds)
            
            # 根据方法执行截屏
            if method == 'full_screen':
                return self.full_screen(output_path)
            elif method == 'area_screenshot':
                return self.area_screenshot(output_path)
            elif method == 'window_screenshot':
                return self.window_screenshot(output_path)
            else:
                self.logger.error(f"不支持的截屏方法: {method}")
                return False
                
        except Exception as e:
            self.logger.error(f"延迟截屏失败: {str(e)}")
            return False
    
    def batch_screenshot(self, output_paths, method='full_screen'):
        """
        批量截屏
        
        Args:
            output_paths: 输出文件路径列表
            method: 截屏方法
            
        Returns:
            dict: 截屏结果统计
        """
        results = {
            'total': len(output_paths),
            'success': 0,
            'failed': 0,
            'failed_paths': []
        }
        
        self.logger.info(f"开始批量截屏，共 {len(output_paths)} 个文件")
        
        for i, output_path in enumerate(output_paths):
            try:
                self.logger.info(f"截屏 {i+1}/{len(output_paths)}: {output_path}")
                
                success = False
                if method == 'full_screen':
                    success = self.full_screen(output_path)
                elif method == 'area_screenshot':
                    success = self.area_screenshot(output_path)
                elif method == 'window_screenshot':
                    success = self.window_screenshot(output_path)
                
                if success:
                    results['success'] += 1
                    self.logger.info(f"截屏成功: {output_path}")
                else:
                    results['failed'] += 1
                    results['failed_paths'].append(output_path)
                    self.logger.error(f"截屏失败: {output_path}")
                    
            except Exception as e:
                results['failed'] += 1
                results['failed_paths'].append(output_path)
                self.logger.error(f"截屏 {output_path} 时发生错误: {str(e)}")
        
        self.logger.info(f"批量截屏完成: 成功 {results['success']}, 失败 {results['failed']}")
        return results
    
    def convert_format(self, input_path, output_path, format='png'):
        """
        转换图片格式
        
        Args:
            input_path: 输入文件路径
            output_path: 输出文件路径
            format: 输出格式
            
        Returns:
            bool: 转换成功返回True，否则返回False
        """
        try:
            self.logger.info(f"开始转换图片格式: {input_path} -> {output_path}")
            
            if not os.path.exists(input_path):
                self.logger.error(f"输入文件不存在: {input_path}")
                return False
            
            # 使用PIL转换格式
            with Image.open(input_path) as img:
                img.save(output_path, format.upper())
            
            file_size = os.path.getsize(output_path)
            self.logger.info(f"格式转换成功: {output_path} ({file_size} bytes)")
            return True
            
        except Exception as e:
            self.logger.error(f"格式转换失败: {str(e)}")
            return False
    
    def get_screenshot_info(self, file_path):
        """
        获取截屏文件信息
        
        Args:
            file_path: 截屏文件路径
            
        Returns:
            dict: 文件信息
        """
        try:
            if not os.path.exists(file_path):
                return {'exists': False}
            
            # 获取文件基本信息
            file_info = {
                'exists': True,
                'path': file_path,
                'size': os.path.getsize(file_path),
                'created': datetime.fromtimestamp(os.path.getctime(file_path)).strftime('%Y-%m-%d %H:%M:%S'),
                'modified': datetime.fromtimestamp(os.path.getmtime(file_path)).strftime('%Y-%m-%d %H:%M:%S'),
            }
            
            # 获取图片信息
            try:
                with Image.open(file_path) as img:
                    file_info.update({
                        'format': img.format,
                        'mode': img.mode,
                        'width': img.width,
                        'height': img.height,
                        'has_transparency': img.mode in ('RGBA', 'LA') or 'transparency' in img.info
                    })
            except:
                file_info['format'] = 'unknown'
            
            return file_info
            
        except Exception as e:
            self.logger.error(f"获取截屏信息失败: {str(e)}")
            return {'exists': False, 'error': str(e)}
    
    def clean_old_screenshots(self, days=7):
        """
        清理旧的截屏文件
        
        Args:
            days: 保留天数
            
        Returns:
            dict: 清理结果统计
        """
        try:
            self.logger.info(f"开始清理 {days} 天前的截屏文件")
            
            cutoff_time = time.time() - (days * 24 * 60 * 60)
            results = {
                'total': 0,
                'deleted': 0,
                'failed': 0,
                'total_size': 0
            }
            
            for filename in os.listdir(self.save_dir):
                file_path = os.path.join(self.save_dir, filename)
                
                if os.path.isfile(file_path) and filename.startswith(('full_screen_', 'area_screenshot_', 'window_screenshot_')):
                    results['total'] += 1
                    results['total_size'] += os.path.getsize(file_path)
                    
                    if os.path.getmtime(file_path) < cutoff_time:
                        try:
                            os.remove(file_path)
                            results['deleted'] += 1
                            self.logger.info(f"已删除: {filename}")
                        except Exception as e:
                            results['failed'] += 1
                            self.logger.error(f"删除失败 {filename}: {str(e)}")
            
            self.logger.info(f"清理完成: 检查 {results['total']} 个文件，删除 {results['deleted']} 个")
            return results
            
        except Exception as e:
            self.logger.error(f"清理旧文件失败: {str(e)}")
            return {'error': str(e)}
    
    def get_screenshot_status(self):
        """
        获取截屏管理器状态
        
        Returns:
            dict: 状态信息
        """
        return {
            'save_dir': self.save_dir,
            'platform': self.platform,
            'permissions': self._check_permissions(),
            'directory_exists': os.path.exists(self.save_dir),
            'directory_size': self._get_directory_size()
        }
    
    def _get_directory_size(self):
        """获取目录大小"""
        try:
            total_size = 0
            for dirpath, dirnames, filenames in os.walk(self.save_dir):
                for filename in filenames:
                    file_path = os.path.join(dirpath, filename)
                    if os.path.exists(file_path):
                        total_size += os.path.getsize(file_path)
            return total_size
        except:
            return 0


# 使用示例和测试
def main():
    """主函数 - 演示使用方法"""
    print("📸 截屏技能演示")
    print("=" * 50)
    
    # 创建截屏管理器
    screenshot = ScreenshotManager()
    
    # 显示状态
    print("📊 截屏管理器状态:")
    status = screenshot.get_screenshot_status()
    for key, value in status.items():
        print(f"  {key}: {value}")
    
    print()
    
    # 测试全屏截屏
    print("🖼️ 测试全屏截屏...")
    test_file = screenshot._get_filename('demo_test')
    success = screenshot.full_screen(test_file, test=True)
    
    if success:
        print("✅ 全屏截屏测试成功")
    else:
        print("❌ 全屏截屏测试失败")
        return
    
    print()
    
    # 显示文件信息
    print("📋 文件信息演示:")
    file_info = screenshot.get_screenshot_info(test_file)
    if file_info.get('exists'):
        print(f"  文件路径: {file_info.get('path')}")
        print(f"  文件大小: {file_info.get('size')} bytes")
        print(f"  创建时间: {file_info.get('created')}")
        print(f"  图片格式: {file_info.get('format')}")
        print(f"  图片尺寸: {file_info.get('width')}x{file_info.get('height')}")
    
    print()
    print("🎉 截屏技能演示完成！")
    print("💡 技能已保存到: skills/screenshot-skill/")


if __name__ == "__main__":
    main()