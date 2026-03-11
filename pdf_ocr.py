#!/usr/bin/env python3
"""
PDF OCR 工具 - 将扫描版PDF转换为文字
支持：大文件PDF、简体中文、繁体中文、英文
"""

import os
import sys
import argparse
from pdf2image import convert_from_path
import pytesseract
from PIL import Image, ImageEnhance

def ocr_image(img, lang='chi_sim+eng'):
    """对图片进行OCR识别"""
    # 转换为灰度图以提高识别率
    img_gray = img.convert('L')
    # 增强对比度
    enhancer = ImageEnhance.Contrast(img_gray)
    img_enhanced = enhancer.enhance(1.5)
    return pytesseract.image_to_string(img_enhanced, lang=lang)

def process_pdf(pdf_path, output_dir=None, start_page=1, end_page=None, dpi=300):
    """处理PDF文件"""
    
    if output_dir is None:
        output_dir = os.path.splitext(pdf_path)[0] + '_ocr'
    
    os.makedirs(output_dir, exist_ok=True)
    
    print(f'正在处理: {pdf_path}')
    print(f'输出目录: {output_dir}')
    
    # 转换PDF为图片
    print(f'\n[1/3] 转换PDF为图片 (dpi={dpi})...')
    images = convert_from_path(pdf_path, dpi=dpi)
    total_pages = len(images)
    print(f'总页数: {total_pages}')
    
    if end_page is None or end_page > total_pages:
        end_page = total_pages
    
    # OCR识别
    all_text = []
    for i in range(start_page - 1, end_page):
        print(f'[2/3] OCR第 {i+1}/{total_pages} 页...', end=' ')
        
        img = images[i]
        
        # 使用原始图片（不预处理效果更好）
        text = ocr_image(img, lang='chi_sim+chi_tra+eng')
        
        all_text.append(f'\n===== 第{i+1}页 =====\n{text}')
        
        # 保存单页结果
        with open(f'{output_dir}/page_{i+1}.txt', 'w', encoding='utf-8') as f:
            f.write(text)
        
        print(f'({len(text)} 字符)')
    
    # 保存完整结果
    full_text = '\n'.join(all_text)
    with open(f'{output_dir}/full_text.txt', 'w', encoding='utf-8') as f:
        f.write(full_text)
    
    print(f'\n[3/3] 完成!')
    print(f'结果保存到: {output_dir}/')
    print(f'- full_text.txt (完整文本)')
    print(f'- page_*.txt (单页文本)')
    
    return full_text

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='PDF OCR工具')
    parser.add_argument('pdf', help='PDF文件路径')
    parser.add_argument('-o', '--output', help='输出目录')
    parser.add_argument('-s', '--start', type=int, default=1, help='起始页')
    parser.add_argument('-e', '--end', type=int, help='结束页')
    parser.add_argument('--dpi', type=int, default=300, help='DPI分辨率')
    
    args = parser.parse_args()
    
    process_pdf(args.pdf, args.output, args.start, args.end, args.dpi)
