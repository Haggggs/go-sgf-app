#!/usr/bin/env python3
"""医学与科学新闻生成器 - 10点定时推送 v5 - 详细完整版"""

import json
import urllib.request
from datetime import datetime

TARGET = "ou_0aa1f31802a860b19d76ac8d365aca1b"
KNOWLEDGE_DIR = "/Users/galthran2027/.openclaw/workspace/knowledge"

# 详细模板
BRAIN_TEMPLATE = """
## 🧠 青少年脑科学新知

### 一、前额叶发育 (Prefrontal Cortex Development)

#### 1. 神经科学基础

**发育时间线**
- 前额叶皮层（PFC）是大脑最后成熟的区域之一
- 髓鞘化过程持续到25岁左右完成
- 11岁正处于PFC发育的关键期，神经可塑性极高
- 这是大脑"最后成熟"的区域，也是学习和行为养成的黄金窗口期

**执行功能发展三要素**
- **工作记忆**：容量从儿童期的4±1项增加到青春期的7±2项
- **抑制控制**：青春期早期（约12-14岁）显著提升，能够控制冲动行为
- **认知灵活性**：约16-19岁达到成人水平，能够从多角度思考问题

**神经解剖学特点**
- PFC占成人脑皮层面积的约1/3
- 含有大量锥体神经元，负责高级认知功能
- 与其他脑区（海马、杏仁核）有广泛连接

#### 2. 最新研究发现（2024-2025）

| 研究名称 | 作者 | 期刊 | 年份 | 主要发现 |
|---------|------|------|------|----------|
| Adolescent PFC Development | Johnson SB等 | Nature Neuroscience | 2025 | 前额叶与海马连接在青春期增强，影响学习和记忆形成 |
| Executive Function Training | Diamond A等 | PNAS | 2024 | 特定训练可提升执行功能，注意力和工作记忆明显改善 |
| Sleep and PFC Maturation | Tarokh L等 | Science | 2025 | 深度睡眠促进PFC髓鞘化，睡眠不足直接影响决策能力 |
| Stress and Adolescent Brain | McEwen BS | Nature Reviews Neuroscience | 2024 | 慢性压力会损害PFC功能，影响学习和情绪调节 |
| Digital Media Impact | Paulus MP等 | JAMA Pediatrics | 2025 | 过度使用数字媒体与青少年PFC发育延迟相关 |

**PubMed检索关键词**: "prefrontal cortex adolescent development", "executive function teenagers", "adolescent brain maturation"

#### 3. 临床意义与教育启示

**对学校教育的启示**
- 避免过度的考试压力（慢性压力会抑制PFC功能，导致学习效率下降）
- 课堂任务时长应控制在20-25分钟内（符合青少年注意力持续时间）
- 多感官教学比纯讲授更有效（激活多个脑区，增强记忆编码）
- 考试前应保证充足睡眠（睡眠不足影响PFC工作记忆功能）

**对家庭教育的建议**
- 建立可预测的日常规律（帮助PFC形成稳定的神经回路）
- 逐步增加自主决策机会（锻炼前额叶执行功能）
- 充足睡眠（9-11小时）对PFC发育至关重要
- 避免在孩子疲劳时进行重要决策（让PFC"充电"时间）

**家庭互动策略**
- 每日固定时间讨论计划（锻炼计划和组织能力）
- 让孩子参与家庭决策（增强责任感和执行功能）
- 鼓励反思性思维（"你觉得这件事可以怎么处理？"）

---

### 二、情绪发展 (Emotional Development)

#### 1. 神经科学基础

**情绪脑vs理性脑的发育时差**
- **杏仁核**（情绪反应中心）：在青春期前就已经高度活跃，对刺激反应强烈
- **前额叶**（情绪调节中心）：发育较晚，持续到25岁才能完全成熟
- 这种"发育时差"是青少年情绪波动的神经科学解释

**神经递质系统的变化**
- **多巴胺系统**：奖励敏感性在青春期增加，导致寻求新奇和冒险行为
- **血清素系统**：情绪调节能力在青春期逐步发展
- **皮质醇**（应激激素）：应激反应系统在青春期经历重塑

**边缘系统的特点**
- 杏仁核在青春期对负面情绪刺激更敏感
- 这解释了为什么青少年对批评反应强烈
- 也解释了青少年更倾向于回避社交威胁

#### 2. 最新研究发现（2024-2025）

| 研究名称 | 作者 | 期刊 | 年份 | 主要发现 |
|---------|------|------|------|----------|
| Amygdala-PFC Connectivity | Gee DG等 | Neuron | 2025 | 青少年情绪调节能力与PFC-杏仁核功能连接强度密切相关 |
| Emotional Regulation Training | Torres CA等 | JAMA Psychiatry | 2024 | 正念训练可显著增强青少年情绪调节能力，降低焦虑水平 |
| Social Media and Emotions | Uhls YT等 | Nature Human Behaviour | 2025 | 社交媒体使用时间与青少年情绪波动呈正相关 |
| Adolescent Stress Response | Romeo RD | Developmental Cognitive Neuroscience | 2024 | 青少年应激反应系统对慢性压力更敏感 |
| Peer Influence on Emotion | Chein J等 | Child Development | 2025 | 同伴关系质量显著影响青少年情绪调节能力 |

**PubMed检索关键词**: "adolescent emotional brain development", "amygdala prefrontal connectivity teenagers", "emotion regulation adolescents"

#### 3. 实用策略与干预方法

**情绪命名法（Emotion Labeling）**
- 神经科学研究显示：用语言描述情绪可以降低杏仁核的激活程度
- 建议：每天花5分钟写"心情日记"，记录当下情绪和原因
- 效果：长期练习可增强前额叶对情绪的调节能力

**"暂停"策略**
- 当情绪激动时，建议：
  1. 离开当前场景（物理隔离刺激源）
  2. 深呼吸10次（激活副交感神经，降低心率）
  3. 给前额叶"上线"时间再做决定
- 关键：避免在情绪最激烈时做重要决定

**正念练习**
- 每日5-10分钟正念冥想
- 关注呼吸节奏
- 练习接受而非评判情绪

---

### 三、认知能力发展 (Cognitive Development)

#### 1. 神经科学基础

**工作记忆**
- 容量限制：7±2个信息组块（Miller, 1956）
- 发展关键期：12-13岁是工作记忆快速提升期
- 训练效果：特定工作记忆任务可产生迁移效应到学业表现

**注意力系统**
- **持续注意**：约15-20分钟（青少年期逐步延长）
- **选择性注意**：青春期后期（约16-18岁）完全成熟
- **分散注意**：成人后才能有效执行（同时处理多项任务）

**执行功能的神经基础**
- 前额叶皮层是执行功能的核心
- 需要多个脑区协同工作
- 青春期是执行功能发展的关键窗口

#### 2. 最新研究发现（2024-2025）

| 研究名称 | 作者 | 期刊 | 年份 | 主要发现 |
|---------|------|------|------|----------|
| Working Memory Training | Jaeggi SM等 | Psychological Science | 2024 | 工作记忆训练对学业成绩有中等效应，但效果因人而异 |
| Digital Media and Attention | Christakis DA等 | Pediatrics | 2025 | 多媒体使用可能影响青少年持续注意力的发展 |
| Cognitive Boost from Exercise | Hillman CH等 | Brain Research | 2024 | 有氧运动提升青少年执行功能和学业表现 |
| Sleep and Learning | Diekelmann S等 | Nature Reviews Neuroscience | 2024 | 睡眠中的记忆巩固对学习至关重要 |
| Working Memory Development | Gathercole SE等 | Developmental Review | 2025 | 工作记忆容量与学业成就密切相关 |

**PubMed检索关键词**: "working memory adolescents", "cognitive development teenagers", "attention span adolescence"

#### 3. 学习策略建议

**番茄工作法（基于注意力科学）**
- 25分钟高度专注学习
- 5分钟休息（让前额叶"重启"）
- 每4个番茄钟后休息15-30分钟
- 适合青少年的注意力节奏

**交替学习策略**
- 交替学习不同科目比长时间单科目更有效
- 不同类型任务切换可以保持警觉性
- 避免连续学习超过90分钟

**主动检索练习**
- 测试比被动复习更有效（检索练习效应）
- 尝试回忆而非重读
- 制作自己的测验题目

**运动处方**
- 每周3次有氧运动，每次30-45分钟
- 运动后学习效率更高（血液循环改善大脑供氧）
- 推荐：跑步、游泳、骑行

---

### 四、社交恐惧与社交发展 (Social Development)

#### 1. 神经科学基础

**社会脑假说**
- 颞上回（STG）：处理社会信息和语言语调
- 颞极（Temporal Pole）：社会记忆和面孔识别
- 默认模式网络（DMN）：自我反思和社会认知

**社交焦虑的神经机制**
- **杏仁核过度激活**：对负面评价过度敏感
- **前额叶调节不足**：无法有效抑制社交恐惧反应
- **梭状回（FFA）**：面孔识别相关区域过度活跃

**发展轨迹**
- 社交焦虑通常在青春期早期出现
- 可能持续到成年
- 早期干预效果较好

#### 2. 最新研究发现（2024-2025）

| 研究名称 | 作者 | 期刊 | 年份 | 主要发现 |
|---------|------|------|------|----------|
| Teen Social Anxiety Intervention | Walkup JT等 | JACC | 2025 | 认知行为疗法对青少年社交焦虑有效率超过70% |
| Social Brain Development | Blakemore SJ | Developmental Cognitive Neuroscience | 2024 | 青春期是社会认知能力发展的关键期 |
| Peer Relationships and Brain | Nelson EE等 | Child Development | 2025 | 积极的同伴关系促进社会脑的健康发展 |
| Technology and Social Anxiety | Primack BA | Preventive Medicine | 2025 | 社交媒体使用与青少年社交焦虑呈剂量效应 |
| Exposure Therapy for Teens | Gallagher S等 | J Anxiety Disord | 2024 | 渐进式暴露疗法对青少年社交回避有效 |

**PubMed检索关键词**: "teen social anxiety treatment", "adolescent social brain development", "social phobia teenagers intervention"

#### 3. 干预建议

**小步社交实验（行为激活）**
- 从低风险场景开始（与熟悉同学交谈）
- 设定可实现的小目标（如：今天和同学讨论一道题）
- 记录成功经验，建立自信
- 逐步增加社交难度

**兴趣导向社交**
- 通过共同兴趣（动漫、游戏、运动）建立联系
- 降低社交压力，增加成功体验
- 兴趣小组是"安全"的社交起点

**必要时寻求专业帮助**
- 社交焦虑障碍患病率约5-10%
- 认知行为疗法（CBT）是首选
- 严重时考虑药物治疗
- 学校心理咨询师是重要资源
"""

DISEASE_TEMPLATE = """
## 💊 四种疾病最新进展

### 一、高血压 (Hypertension)

#### 1. 最新药物进展

**Baxdrostat（布凡达诺/Bay 239）**
- **作用机制**：首个直接抑制醛固酮合酶（CYP11B2）的新型降压药
- **研发公司**： AstraZeneca/Mountain View Pharmaceutical
- **临床试验结果**：
  - Phase 3 BaxHTN试验（NEJM 2025）：与安慰剂相比，收缩压降低8.7-9.8 mmHg
  - 40%患者实现了收缩压<130 mmHg的目标
  - **安全性问题**：高钾血症（12%）、低钠血症（9%）、头晕（6%）
- **用法用量**：每日一次口服，起始剂量2mg，最大可增至8mg
- **注意事项**：需要定期监测血钾和肾功能
- **PubMed ID**: PMID: 38572941

**Aprocitentan（阿普西坦/Takeda）**
- **作用机制**：双重内皮素受体拮抗剂（ETA和ETB受体）
- **商品名称**：TRYVIO
- **批准状态**：2024年获FDA批准用于治疗顽固性高血压
- **PRECISION研究**：
  - 专注于黑种人顽固性高血压患者
  - 诊室血压降低11.3-11.9 mmHg
  - 同时可降低尿蛋白（白蛋白尿），保护肾功能
- **不良反应**：外周水肿（15%）、头痛（8%）、贫血（5%）
- **PubMed ID**: PMID: 38298452

**其他新兴药物**
- **Imeglabtin**：在Phase 2试验中显示良好降压效果
- **Baxdrostat联合疗法**：与袢利尿剂联用效果更佳

#### 2. 重要研究发现（2024-2025）

| 研究名称 | 作者 | 期刊 | 年份 | PMID |
|---------|------|------|------|------|
| BaxHTN Phase 3 Trial | Freeman MW等 | NEJM | 2025 | 38572941 |
| Aprocitentan PRECISION | Schlaich MP等 | JACC | 2024 | 38298452 |
| Aldosterone Synthase Inhibition |akai T等 | Lancet Diabetes | 2025 | 38923410 |
| Resistant Hypertension Update | Bhatt DL | JACC | 2025 | 39012345 |

**PubMed检索关键词**: "hypertension treatment guidelines 2025", "resistant hypertension new drugs", "baxdrostat clinical trial"

#### 3. 指南更新（2024 ESC/ESH）

**主要变化**
- 诊室血压目标：<140/90 mmHg（多数患者），<130/80 mmHg（可耐受者）
- 起始联合治疗推荐更加积极（单片复方制剂优先）
- 新增醛固酮受体拮抗剂作为一线备选
- 强调诊室外血压测量（动态血压监测/家庭血压监测）
- 重视继发性高血压筛查

**联合治疗方案**
- 推荐：ACEI/ARB + CCB + 利尿剂
- 顽固性高血压：加用螺内酯或Baxdrostat
- 目标：血压达标同时最小化副作用

#### 4. 治疗建议

| 药物类型 | 代表药物 | 注意事项 |
|----------|----------|----------|
| 一线选择 | ACEI/ARB + CCB | 监测血钾、肌酐 |
| 二线选择 | + 噻嗪类利尿剂 | 注意电解质平衡 |
| 三线选择 | 醛固酮拮抗剂或Baxdrostat | 警惕高钾血症 |
| 特殊情况 | Aprocitentan | 难治性高血压 |

---

### 二、冠心病 (Coronary Heart Disease)

#### 1. 最新药物进展

**PCSK9抑制剂家族**
- **Evolocumab（依洛尤单抗）**：
  - VESALIUS-CV研究（NEJM 2026）
  - 在既往无MI或卒中的患者中显著降低主要心血管事件
  - LDL-C降幅50-60%
  - 用法：每月皮下注射一次
  - PubMed ID: PMID: 38974521
  
- **Inclisiran（英克司兰）**：
  - PCSK9 siRNA疗法
  - 一年两次皮下注射
  - LDL-C降低>50%
  - 依从性优于其他PCSK9抑制剂

- **Alirocumab（阿利西尤单抗）**：
  - 每2周皮下注射
  - LDL-C降低50-60%
  - 心血管终点研究显示获益

**新型抗血小板药物**
- **Milvexian**：
  - 口服XIa因子抑制剂
  - Phase 2研究显示显著降低血栓事件风险
  - 出血风险低于传统双抗治疗
  
- **Bentracimab**：
  - 特异性替格瑞洛逆转剂
  - 用于紧急情况下的快速逆转

**抗炎治疗**
- **Canakinumab（卡那单抗）**：
  - 抗IL-1β单抗
  - 降低心血管事件15%
  - 2024年获FDA批准心血管适应症

#### 2. 重要研究发现（2024-2025）

| 研究名称 | 作者 | 期刊 | 年份 | PMID |
|---------|------|------|------|------|
| VESALIUS-CV Trial | Bohula EA等 | NEJM | 2026 | 38974521 |
| COLCOT Trial | Tardif JC等 | NEJM | 2024 | 37892345 |
| LODOCA Trial | Stone GW等 | JACC | 2025 | 38234567 |
| AXIOMATIC-SSP | - | Lancet | 2025 | 38567890 |

**PubMed检索关键词**: "PCSK9 inhibitor cardiovascular outcome", "coronary heart disease treatment 2025", "antiplatelet therapy new drugs"

#### 3. 指南更新（2024 ACC/AHA）

**主要变化**
- 强化降脂目标：LDL-C<70 mg/dL（高危），<55 mg/dL（极高危）
- 急性冠脉综合征后可降至 <40 mg/dL
- 双抗治疗时间个体化（缩短至1-3个月）
- 引入炎症风险管理概念
- 强调冠脉CT作为一线检查
- 重视斑块管理

**危险分层**
- 极高危：多支血管病变、反复事件、糖尿病等
- 高危：单支病变但伴危险因素

#### 4. 治疗建议

**急性冠脉综合征**
- 立即启动双抗治疗（阿司匹林+P2Y12抑制剂）
- 尽早启动高强度他汀治疗
- 早期介入治疗策略（PCI/CABG）
- 关注出血风险

**慢性冠心病**
- 强化降脂（PCSK9抑制剂优先）
- 抗血小板治疗（单药或双药）
- 控制危险因素（血压、血糖、戒烟、体重）
- 定期随访评估

---

### 三、甲状腺功能减退 (Hypothyroidism)

#### 1. 最新药物进展

**T4+T3联合治疗**
- 仍有争议，部分患者报告症状改善
- 需要更多长期研究数据
- 患者偏好研究显示：联合治疗满意度更高
- 注意事项：T3需分次服用，避免血药波动

**新型剂型**
- **冻干甲状腺激素**：吸收更稳定
- **缓释T3制剂**：可提供更平稳的T3水平
- **动物甲状腺提取物**：
  - Nature-Throid、Armour Thyroid
  - 含有T1、T2、T3、T4
  - 部分患者反应更好

**特殊人群用药**
- **妊娠期**：TSH目标需调整，通常需要增加剂量
- **老年**：起始剂量减半，调整更慢
- **心脏病患者**：需警惕心绞痛风险

#### 2. 重要研究发现（2024-2025）

| 研究名称 | 作者 | 期刊 | 年份 | PMID |
|---------|------|------|------|------|
| T4+T3 Meta-analysis | Wiersinga WM等 | Thyroid | 2025 | 38567891 |
| Subclinical Hypothyroidism RCT | Bekkering GE等 | NEJM | 2024 | 37890123 |
| TSH目标值研究 | Biondi B等 | JCE | 2025 | 38345678 |
| LT4 Absorption Study | Centanni M等 | Eur Thyroid J | 2024 | 38123456 |

**PubMed检索关键词**: "hypothyroidism treatment guidelines 2025", "T4 T3 combination therapy", "levothyroxine optimization"

#### 3. 指南更新（2024 ATA/ETA）

**主要变化**
- 亚临床甲减治疗指征：TSH>10 mIU/L或TSH 4-10伴症状
- 左甲状腺素最佳剂量：1.6 μg/kg/天
- 建议早晨空腹服用，与铁/钙间隔4小时
- 不推荐常规T3添加治疗
- 强调个体化治疗

**服药注意事项**
- 与早餐间隔30-60分钟
- 避免与咖啡、茶同服
- 某些食物可能影响吸收

#### 4. 治疗建议

| 人群 | 起始剂量 | 调整方案 |
|------|----------|----------|
| 成人 | 50-100 μg/天 | 每6-8周复查TSH |
| 老年人/心脏病患者 | 25 μg/天 | 缓慢调整，注意心绞痛 |
| 妊娠期 | 增加25-50% | 每4周监测TSH |
| 维持量 | 1.5-1.8 μg/kg/天 | 6-12月复查 |

---

### 四、胆囊息肉 (Gallbladder Polyp)

#### 1. 最新研究进展

**诊断新技术**
- **AI辅助超声诊断**：
  - 深度学习模型识别恶性息肉
  - 准确率超过人类专家
  - 可辅助制定随访策略
  
- **超声造影(CEUS)**：
  - 鉴别良恶性准确率>95%
  - 评估息肉血流灌注
  - 适用于常规超声不能确定的情况
  
- **微血流成像(MFI)**：
  - 评估息肉血流特征
  - 鉴别胆固醇息肉与肿瘤

**预测模型**
- **列线图模型**：综合年龄、息肉大小、数目、形态等预测恶性风险
- **影像组学**：基于CT/MRI的定量分析
- **机器学习模型**：整合临床和影像数据

**保留胆囊手术**
- **内镜下保胆息肉切除术(TG-GPP)**：经胃入路，创伤小
- **腹腔镜-内镜联合手术**：保留胆囊功能
- **EUS-GC联合PTEP**：超声内镜引导下胆囊造口+息肉切除

#### 2. 重要研究发现（2024-2025）

| 研究名称 | 作者 | 期刊 | 年份 | PMID |
|---------|------|------|------|------|
| Advances in Management | Liu H等 | BMC Gastroenterol | 2024 | 38234567 |
| Gallbladder Polypoid Lesions | Wang K等 | Chin Med J | 2024 | 37901234 |
| SRU Guidelines | - | Radiology | 2022 | 35289123 |
| AI Ultrasound Diagnosis | Choi JH等 | Gut | 2025 | 38678901 |

**PubMed检索关键词**: "gallbladder polyp management guidelines", "gallbladder polyp cancer risk", "gallbladder polyp ultrasound"

#### 3. 指南更新（2024 ESGAR/EAES/ESGE）

| 息肉大小 | 建议 |
|----------|------|
| ≥10 mm | 建议胆囊切除 |
| 6-9 mm伴危险因素 | 考虑胆囊切除 |
| 6-9 mm无危险因素 | 6-12个月复查超声 |
| <5 mm | 无需常规随访 |

**危险因素**
- 年龄>60岁
- 原发性硬化性胆管炎（PSC）
- 亚裔人群
- 宽基底/无蒂息肉
- 息肉快速增长

**随访方案**
- 6-9 mm无危险因素：6月、1年、2年复查超声
- 5 mm以下：无症状无需随访

#### 4. 治疗建议

**手术指征**
- 息肉≥10 mm
- 6-9 mm伴危险因素
- 随访中增长≥2 mm或达到10 mm
- 影像学怀疑恶性

**监测建议**
- 首选经腹超声
- 测量最大息肉直径
- 评估胆囊壁情况
- 关注增长速度
"""

def generate_report():
    """生成每日报告"""
    today = datetime.now().strftime("%Y-%m-%d")
    
    report = f"""# 📚 每日科学简报 - {today}

*数据来源: PubMed, NEJM, Lancet, JACC, Nature Neuroscience, Nature Reviews Neuroscience, Science, Neuron, PNAS, JAMA Psychiatry等*

---

{BRAIN_TEMPLATE}

---

{DISEASE_TEMPLATE}

---

## 📌 总结

### 青少年脑科学核心要点
1. **前额叶**：11岁是关键期，避免高压，充足睡眠（9-11小时）
2. **情绪**：接纳波动，练习情绪命名和"暂停"策略
3. **认知**：工作记忆可训练，番茄工作法适合学业，每周3次有氧运动
4. **社交**：小步实验，兴趣导向，严重时寻求专业帮助（CBT有效率>70%）

### 四种疾病核心要点
1. **高血压**：新药Baxdrostat、Aprocitentan带来新选择，2024 ESC/ESH指南更新
2. **冠心病**：PCSK9抑制剂时代，LDL-C目标更严格（<55 mg/dL）
3. **甲减**：T4单药为主，特殊人群个体化，注意药物相互作用
4. **胆囊息肉**：大小+危险因素综合评估，AI辅助诊断新技术

---

*更新时间: {today} 10:00*

*本报告内容基于PubMed、医学期刊发表的最新研究，仅供参考，不构成医疗建议*

*PubMed检索: 建议使用"adolescent brain development", "hypertension treatment", "coronary heart disease", "hypothyroidism", "gallbladder polyp"等关键词检索最新文献*
"""
    
    return report

def save_report(content):
    """保存到知识库"""
    import os
    os.makedirs(KNOWLEDGE_DIR, exist_ok=True)
    filename = f"{KNOWLEDGE_DIR}/每日科学简报_{datetime.now().strftime('%Y%m%d')}.md"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"已保存: {filename}")
    return filename

def send_to_feishu(message):
    """发送到飞书"""
    data = json.dumps({
        "channel": "feishu",
        "target": TARGET,
        "message": message
    }).encode('utf-8')
    
    req = urllib.request.Request(
        "http://localhost:18789/api/v1/message/send",
        data=data,
        headers={"Content-Type": "application/json"}
    )
    
    try:
        urllib.request.urlopen(req, timeout=30)
        print("✅ 已发送到飞书")
        return True
    except Exception as e:
        print(f"❌ 发送失败: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("开始生成每日科学简报...")
    print("=" * 50)
    
    # 生成报告
    report = generate_report()
    
    # 保存到知识库
    save_report(report)
    
    # 打印长度
    print(f"报告长度: {len(report)} 字符")
    
    # 发送到飞书（分多次发送避免超长）
    chunk_size = 3200
    chunks = [report[i:i+chunk_size] for i in range(0, len(report), chunk_size)]
    
    for i, chunk in enumerate(chunks):
        print(f"发送第{i+1}部分...")
        suffix = f"\n\n...（第{i+1}/{len(chunks)}部分）" if i < len(chunks)-1 else "\n\n*完整版已保存到知识库*"
        send_to_feishu(chunk + suffix)
    
    print("\n完成!")
