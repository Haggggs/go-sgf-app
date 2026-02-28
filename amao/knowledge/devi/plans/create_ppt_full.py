#!/usr/bin/env python3
"""Create PPT from full research content"""
from pptx import Presentation
from pptx.util import Inches, Pt

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Slide content - Full detailed version
slides_content = [
    ("AI患者招募：科学研究证实有多有效？", "2026年2月26日\n\n主讲：Devvi"),
    ("开头 (2分钟)", "大家好，我是Devvi。\n\n今天聊聊AI在临床试验患者招募中的应用。\n\n作为专业人士，我们用科学数据说话。"),
    ("第一部分：问题有多严重 (3分钟)", "• 患者招募占整个临床试验成本的30%以上\n• 平均每个试验因招募问题延迟6-11个月\n• 约40%的临床试验因招不到足够患者而终止\n\n这不仅是钱的问题，更是患者的问题"),
    ("第二部分：AI真的有效吗？", "1. Tempus AI研究 (2024)\n2. The Hospitalist研究 (2024)\n3. Nature Communications研究 (2025)\n4. 中国案例：BMC Cancer研究 (2024)"),
    ("1. Tempus AI研究 (2024)", "研究方法：AI平台对患者电子病历数据结构化处理\n\n具体优势：\n• 筛选时间大幅缩短\n• 匹配准确率显著提升\n• 最终入组率提高\n\n来源：journals.sagepub.com"),
    ("2. The Hospitalist研究 (2024)", "研究方法：前瞻性研究，对比AI辅助筛选 vs 传统人工筛选\n\n具体优势：\n• 资格判断准确率显著提升\n• 入组率显著提高\n• 人工审核时间明显减少\n\n来源：the-hospitalist.org"),
    ("3. Nature研究 (2025)", "研究方法：LLM处理多模态电子健康档案数据，真实世界验证\n\n具体优势：\n• 高精度患者匹配\n• 处理复杂病历能力强\n• 可扩展性好\n\n来源：nature.com"),
    ("4. 中国案例：BMC Cancer (2024)", "研究方法：回顾性研究，肝癌患者AI匹配\n\n具体结果：\n• AI推荐受试者入组率比传统方式提高约30%\n• 筛选效率大幅提升\n• 匹配准确性显著提高\n\n来源：bmccancer.biomedcentral.com"),
    ("AI具体怎么工作？", "1. 自动读取病历 (NLP)\n   - 解析门诊/住院记录、影像报告\n   - 几秒钟处理原来需要几小时的工作\n\n2. 智能匹配 (机器学习+规则引擎)\n   - 对照入排标准自动推荐候选患者\n   - 考虑合并症、既往用药等几十个维度\n\n3. 预测模型 (预测性AI)\n   - 预测患者入组可能性\n   - 预测完成试验的概率"),
    ("局限与挑战", "1. 数据质量决定效果\n   - 很多基层医院病历结构化程度不高\n\n2. 隐私合规\n   - 患者数据使用必须符合法规\n\n3. 最终判断仍需医生\n   - AI是辅助工具，不能替代临床判断\n\n4. 基层医院信息化不够\n   - 很多医院数据质量差，制约AI落地"),
    ("总结", "1. AI在患者招募中是有效的\n   多项科学研究证实\n\n2. 效果：缩短时间、提高准确率、增加入组率\n\n3. AI是辅助工具，不能替代人\n\n4. 未来3-5年，AI会成为临床试验的标配工具\n\n参考文献：\n• bmccancer.../s12885-024-11959-7\n• nature.../s43856-025-01256-0\n• sagepub.com/doi/10.1177/2168479018815454\n• tempus.com/.../impact-of-ai-clinical-trial-program..."),
]

for title, content in slides_content:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = title
    title_shape.text_frame.paragraphs[0].font.size = Pt(36)
    title_shape.text_frame.paragraphs[0].font.bold = True
    
    # Content
    if slide.placeholders[1]:
        text_frame = slide.placeholders[1].text_frame
        text_frame.text = content
        for p in text_frame.paragraphs:
            p.font.size = Pt(18)

# Save
prs.save("AI-patient-recruitment-FULL.pptx")
print("Created: AI-patient-recruitment-FULL.pptx")
