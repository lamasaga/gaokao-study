# 北京高考研究与 AI 时代学习方法论

> 本项目是一套面向北京高考改革的综合研究与实践资源库：既包含对高考题目、趋势、制度的分析，也包含一套建立在心理动力学与认知行为学基础上、结合 AI 智能体支持的学习方法论。

---

## 项目定位

北京高考正在从“知识记忆型考查”转向“能力素养型考查”。这对学生提出了更高要求：

- **不是刷更多题，而是练更深的思维**；
- **不是死记答案，而是学会迁移与应用**；
- **不是单打独斗，而是善用工具与元认知**。

同时，高中备考是长期高压过程，学生需要心理机制支持才能持续运转。

因此，本项目同时回答三个问题：

1. **高考在考什么、未来会怎么变？** → 见 `docs/subjects/`、`docs/trends/`、`docs/yearly/`
2. **学生如何在心理上持续保持稳定动力？** → 见 `docs/psychology/`
3. **在 AI 时代，学生应如何学习才能真正掌握知识？** → 见 `docs/framework/AI时代高考学习方法论.md`

---

## 项目结构

```
gaokao-study/
├── README.md                 # 本文件
├── CLAUDE.md                 # 项目协作指南
├── data/                     # 数据层
│   ├── raw/                  # 原始数据
│   │   ├── papers/           # 真题 PDF
│   │   ├── ocr/              # OCR 原始输出
│   │   └── tessdata/         # OCR 训练数据
│   ├── processed/            # 结构化处理后的数据
│   └── metadata/             # 元数据（考点标签、能力框架等）
├── docs/                     # 文档层（核心知识资产）
│   ├── ai-general-education/ # AI 通识教育：四范畴整合模型与课程框架
│   ├── framework/            # 方法论与学习框架
│   ├── subjects/             # 学科深度分析
│   │   └── new-gaokao/       # 新高考五科研究
│   ├── trends/               # 跨学科趋势研究
│   ├── yearly/               # 年度真题分析
│   ├── psychology/           # 心理支持体系
│   │   ├── student-toolkit/  # 学生自助心理工具包
│   │   ├── teacher-manual/   # 教师课堂干预手册
│   │   ├── school-system/    # 学校制度设计方案
│   │   └── templates/        # 可直接使用的模板
│   ├── essays/               # 深度评论与思考文章
│   ├── guides/               # 操作指南（可视化、写作、AI 工具等）
│   └── references/           # 资料索引与渠道汇总
├── papers/                   # 真题集合（2020-2025）
├── research/                 # 研究发现与分析框架
│   ├── findings/             # 核心发现
│   └── framework/            # 分析维度定义
├── scripts/                  # 数据处理与分析脚本
│   ├── fetch/                # 数据获取
│   ├── process/              # 数据处理
│   └── visualize/            # 可视化生成
├── tools/                    # 工具与生成物
│   ├── math-visualization/   # 数学可视化工具与输出
│   └── ai-learning/          # AI 学习辅助工具与提示词
└── web/                      # 交互展示页面
    └── src/                  # 页面源码
```

---

## 核心文档导航

### 学习方法论与 AI 通识教育

| 文档 | 内容 |
|---|---|
| **[AI 时代高考学习方法论](docs/framework/AI时代高考学习方法论.md)** | 面向高中生的整合学习方法论，提出 CORE 四核循环 |
| **[AI 时代标化考试学习方法论](docs/framework/AI时代标化考试学习方法论.md)** | 更系统的四范畴整合版学习方法论，对接 AI 通识教育 |
| **[AI 通识教育作为元学习基础设施](docs/ai-general-education/01-AI通识教育作为元学习基础设施.md)** | 四范畴整合模型（元学习—思维模式—AI 工具—知识领域）的深度辩驳 |
| **[AI 通识教育课程框架](docs/ai-general-education/02-AI通识教育课程框架.md)** | 从小学中高年级到高中的课程设计与实施框架 |
| **[AI 批判素养与伦理教育](docs/ai-general-education/03-AI批判素养与伦理教育.md)** | 伦理不是附加模块，而是贯穿四范畴的内心实践；分年龄段课例 |
| **[AI 时代伦理的教育立场碰撞](docs/ai-general-education/04-AI时代伦理的教育立场碰撞.md)** | 七种教育立场对 AI 伦理的不同提问方式 |
| **[三个情境议题中的伦理立场碰撞](docs/ai-general-education/05-三个情境议题中的伦理立场碰撞.md)** | 推荐算法、作业辅助、AI 改图生图三情境中的立场碰撞 |
| **[K12 AI 通识课程设计：从标化考试学习方法论反向推导](docs/ai-general-education/06-K12人工智能通识课程设计：从标化考试学习方法论反向推导.md)** | 从高考学习方法论反向推导 K12 AI 通识课程的整体安排 |
| **[费曼的学生 Agent：设计思路与实现角度](docs/ai-general-education/07-费曼的学生Agent：设计思路与实现角度.md)** | 辅助学生实践费曼学习法、检查学习结果的 Agent 设计 |

| 维度 | 入口文档 |
|---|---|
| 学科分析 | `docs/subjects/mathematics.md`、`docs/subjects/chinese.md` |
| 新高考改革 | `docs/subjects/new-gaokao/README.md` |
| 趋势研究 | `docs/trends/cross_subject_trends.md`、`docs/trends/北京高考数学卷情境使用特点与趋势研究.md` |
| 年度分析 | `docs/yearly/2026年北京高考数学试卷梳理与学校备考思考.md` |
| 深度评论 | `docs/essays/AI时代视角下北京高考改革的逆向审视与未来外推.md` |
| 资料索引 | `docs/references/北京高考改革研究资料索引.md` |

### 心理支持

| 角色 | 入口文档 |
|---|---|
| 学生自助 | `docs/psychology/student-toolkit/README.md` |
| 教师实施 | `docs/psychology/teacher-manual/README.md` |
| 学校制度 | `docs/psychology/school-system/README.md` |
| 实践模板 | `docs/psychology/templates/README.md` |

### 工具与可视化

| 用途 | 入口 |
|---|---|
| 数学静态图像/动画 | `docs/guides/Python制作数学动画完全指南.md`、`docs/guides/数学可视化学习指南.md` |
| 可视化脚本 | `tools/math-visualization/generate_math_images.py` |
| 数据处理 | `scripts/process/parse_pdf.py` |

---

## 快速开始

### 1. 如果你是一名高中生

1. 先读 `docs/framework/AI时代高考学习方法论.md`，建立整体学习观。
2. 根据薄弱科目，阅读 `docs/subjects/` 下的对应分析。
3. 使用 `docs/psychology/student-toolkit/` 中的工具管理情绪与动力。
4. 把 `docs/psychology/templates/` 中的模板打印出来，开始每日练习。

### 2. 如果你是一名教师或家长

1. 读 `docs/psychology/teacher-manual/README.md`，了解课堂干预方法。
2. 读 `docs/psychology/school-system/README.md`，了解制度层面的支持设计。
3. 把学习方法论中的原则转化为班级讨论或家庭对话。

### 3. 如果你是一名研究者

1. 从 `research/framework/analysis_dimensions.md` 开始，了解分析维度。
2. 阅读 `docs/trends/` 和 `docs/yearly/` 中的研究发现。
3. 补充数据到 `data/raw/`，更新 `scripts/process/` 中的处理流程。

### 4. 如果你是教育研究者或课程设计者

1. 读 `docs/ai-general-education/README.md`，了解四范畴整合模型。
2. 读 `docs/ai-general-education/01-AI通识教育作为元学习基础设施.md`，参与理论辩驳。
3. 读 `docs/ai-general-education/02-AI通识教育课程框架.md`，设计校本实施方案。
4. 读 `docs/ai-general-education/06-K12人工智能通识课程设计：从标化考试学习方法论反向推导.md`，获得学段化课程安排。
5. 读 `docs/ai-general-education/07-费曼的学生Agent：设计思路与实现角度.md`，了解学习结果检查机制。
6. 结合 `docs/framework/AI时代标化考试学习方法论.md`，思考高中阶段的落地方案。

---

## 使用 AI 工具的原则

本项目倡导“**AI 作为外脑，而非替代思考**”。

- 先独立思考，再向 AI 求助；
- 要求解释而非只要求答案；
- 保存高质量 AI 对话，定期复盘；
- 用 AI 做检验，而非复制粘贴。

详见 `docs/framework/AI时代标化考试学习方法论.md` 中的“AI 智能体协作协议”。

### 项目中可用的 Agent Skill

- **`feynman-student`**：调用 `.kimi-code/skills/feynman-student/SKILL.md`，让 AI 扮演需要被教会的学生，实践费曼学习法并检查理解。
  - 项目级调用说明见 `.kimi-code/AGENTS.md`。
  - 设计文档见 `docs/ai-general-education/07-费曼的学生Agent：设计思路与实现角度.md`。

---

## 贡献方向

1. **数据补充**：补充缺失年份真题、OCR 文本、考点标签。
2. **分析深化**：针对特定学科或题型撰写研究报告。
3. **工具完善**：改进可视化脚本、开发 AI 学习辅助工具。
4. **心理工具**：基于实践反馈，迭代模板与干预方案。

---

## 免责声明

本项目中的心理支持工具适用于日常备考压力和轻中度情绪困扰，**不能替代专业心理咨询或精神科治疗**。如出现长期失眠、食欲骤变、持续绝望感或自伤念头，请立即寻求专业帮助。

---

**更新日期**：2026/06/16
