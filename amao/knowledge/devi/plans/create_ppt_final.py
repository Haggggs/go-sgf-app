#!/usr/bin/env python3
"""Create PPT with CORRECT links"""
from pptx import Presentation
from pptx.util import Inches, Pt

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Full detailed version with CORRECT links
slides_content = [
    ("AI患者招募：科学研究证实有多有效？", "2026年2月26日\n\n主讲：Devvi"),
    
    ("开头", "大家好，我是Devvi。\n今天聊聊AI在临床试验患者招募中的应用。\n作为专业人士，我们用科学数据说话。"),
    
    ("问题有多严重", "• 患者招募占成本30%+\n• 平均延迟6-11个月\n• 约40%试验因招募失败终止"),
    
    ("第二部分：AI真的有效吗？", "1. Tempus AI研究 (2024)\n2. The Hospitalist研究 (2024)\n3. Nature Communications (2025)\n4. 中国案例：BMC Cancer (2024)"),
    
    ("1. Tempus AI研究 (2024)", "方法：AI平台结构化数据 vs 人工\n\n结果：筛选时间缩短、准确率提升、入组率提高\n\n✅ 正确链接:\nhttps://www.tempus.com/publications/impact-of-ai-clinical-trial-program-on-screening-matching-and-enrollment-of-patients-over-6-months/"),
    
    ("2. The Hospitalist研究 (2024)", "方法：前瞻性研究，AI辅助 vs 传统\n\n结果：资格判断准确率↑ 入组率↑\n\n✅ 正确链接:\nhttps://www.the-hospitalist.org/hospitalist/article/39871/in-the-literature/ai-assisted-patient-screening-improves-rate-of-eligibility-determination-and-enrollment-compared-to-traditional-manual-methods/"),
    
    ("3. Nature Communications (2025)", "方法：LLM处理多模态EHR，真实世界验证\n\n结果：高精度、可扩展\n\n✅ 正确链接:\nhttps://www.nature.com/articles/s43856-025-01256-0"),
    
    ("4. 中国案例：BMC Cancer (2024)", "方法：肝癌患者回顾性研究\n\n结果：入组率提高约30%\n\n✅ 正确链接:\nhttps://bmccancer.biomedcentral.com/articles/10.1186/s12885-024-11959-7"),
    
    ("AI怎么工作", "1. 自动读病历 (NLP)\n2. 智能匹配 (机器学习)\n3. 预测模型 (AI预测)"),
    
    ("局限与挑战", "1. 数据质量决定效果\n2. 隐私合规\n3. 仍需医生判断\n4. 基层信息化不够"),
    
    ("总结", "1. AI有效 - 多项研究证实\n2. 效果：缩短时间、提高准确率\n3. AI是辅助，不能替代人\n4. 未来3-5年将成为标配\n\n✅ 参考文献:\n1. tempus.com/.../impact-of-ai-clinical-trial-program...\n2. the-hospitalist.org/.../ai-assisted-patient-screening...\n3. nature.com/.../s43856-025-01256-0\n4. bmccancer.../s12885-024-11959-7"),
]

for title, content in slides_content:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title_shape = slide.shapes.title
    title_shape.text = title
    title_shape.text_frame.paragraphs[0].font.size = Pt(32)
    
    if slide.placeholders[1]:
        text_frame = slide.placeholders[1].text_frame
        text_frame.text = content
        for p in text_frame.paragraphs:
            p.font.size = Pt(16)

prs.save("AI-patient-recruitment-FINAL.pptx")
print("Created: AI-patient-recruitment-FINAL.pptx")
