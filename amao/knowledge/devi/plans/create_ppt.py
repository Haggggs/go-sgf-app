#!/usr/bin/env python3
"""Simple script to create PPT from markdown content"""
from pptx import Presentation
from pptx.util import Inches, Pt
import sys

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Slide content
slides_content = [
    ("AI患者招募", "科学研究证实有多有效？\n\n2026年2月26日\n\n主讲：Devvi"),
    ("开头", "大家好，我是Devvi。\n今天聊聊AI在临床试验患者招募中的应用。\n作为专业人士，我们用科学数据说话。"),
    ("问题有多严重？", "• 患者招募占整个临床试验成本的30%以上\n• 平均每个试验因招募问题延迟6-11个月\n• 约40%的临床试验因为招不到足够的患者而终止或延期"),
    ("1. Tempus AI研究 (2024)", "研究方法：AI平台结构化数据 vs 人工筛选\n\n结果：筛选时间缩短、准确率提升，入组率提高\n\n来源：tempus.com"),
    ("2. The Hospitalist研究 (2024)", "研究方法：前瞻性研究，AI辅助 vs 传统\n\n结果：资格判断准确率↑ 入组率↑ 审核时间↓\n\n来源：the-hospitalist.org"),
    ("3. Nature Communications (2025)", "研究方法：LLM处理多模态EHR\n\n结果：高精度、可扩展性强\n\n来源：nature.com"),
    ("4. 中国案例：BMC Cancer (2024)", "研究方法：肝癌患者回顾性研究\n\n结果：入组率比传统方式提高约30%\n\n来源：bmccancer.biomedcentral.com"),
    ("AI具体怎么工作？", "1. 自动读病历 (NLP)\n2. 智能匹配 (机器学习)\n3. 预测模型 (AI预测)"),
    ("局限与挑战", "1. 数据质量决定效果\n2. 隐私合规\n3. 仍需医生判断\n4. 基层信息化不够"),
    ("总结", "1. AI在患者招募中是有效的\n2. 效果：缩短时间、提高准确率、增加入组率\n3. AI是辅助工具，不能替代人\n4. 未来3-5年，AI会成为临床试验的标配工具\n\n点赞、关注，下期见！"),
]

for title, content in slides_content:
    slide = prs.slides.add_slide(prs.slide_layouts[1])  # Title and Content
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = title
    
    # Content
    if slide.placeholders[1]:
        text_frame = slide.placeholders[1].text_frame
        text_frame.text = content

# Save
output_file = "AI-patient-recruitment.pptx"
prs.save(output_file)
print(f"Created: {output_file}")
