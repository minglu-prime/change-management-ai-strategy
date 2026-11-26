# HSBI Change Management (WS 2026/2027) — Semester Project Master Plan
**Topic Proposal 2: Designing a Change Strategy for AI Integration in the Workplace**  
**Case Study**: Evolutionary Rollout of the Hybrid Human-AI System `PM-Agent` & `KI-Lab` in Project Management  
**Presentation Date**: Thursday, December 3, 2026 (16:00–19:00, Room G305)  
**Team Format**: 4 Presenters × 5 Minutes = **20 Minutes Total (16 Slides, 4 Slides per Presenter)**

---

## 1. 核心定位与复用策略（Executive Summary & Reuse Strategy）

本项目将你们在 IPM 课程中已完成的 **[KI-gestuetztes-Projektmanagement](file:///D:/claude/KI-gestuetztes-Projektmanagement/README.md)**（`PM-Agent` 原型系统、`KI-Lab` 对照实验平台、20 篇实证与法规文献 `L01–L20`）完整迁移并包装为 **Change Management Topic Proposal 2** 的企业变革管理方案。

### 为什么这套方案在 Change Management 课上能拿高分？
1. **100% 贴合讲师课件的理论框架**（来自 [lectures/](file:///D:/claude/change%20management/lectures)）：
   - **1.1 / 阅读材料**：John Kotter (2006) 《Our Iceberg Is Melting》**八步变革法（Kotter's 8-Step Model）**；
   - **1.2 Fields of Action**：Lauer (2021) **变革三维起点（Individual · Structure · Culture）**、Stolzenberg & Heberle (2021) **Functional Side vs. Human Side（技术面与人性面分离及协同）**、Edgar Schein (2010) 企业文化模型、Jost (2003) **企业文化驱动因子（72% 管理者榜样作用、44% 自组织机会、43% 内部沟通、33% 反馈与辅导）**；
   - **1.3 Conceptual Approaches**：Stolzenberg & Heberle (2021) **4 大实施命题（4 Implementation Theses）** 与 **Map of Change（五步变革地图 + 行动计划表 Action Plan Table）**、Kemnitz (2016) **五模块可持续转型模型（Planning → Organization → HR Allocation → Leadership → Control）**；
   - **2.1 Evolutionary vs. Revolutionary Change**：Kemnitz (2016) **渐进式演化变革（Evolutionary Change = Optimization，保留经验证的核心结构并持续演进）**、**情绪反应曲线（Shock → Rejection → Insight → Integration）**、Bünnagel (2013) **自组织学习与容错文化（Trial-and-Error / Intelligent Culture of Failure）**、组织韧性与模糊容忍度（Resilience & Ambiguity Tolerance）、**四维变革需求评估表（Governance & Compliance, Strategy & Risk, Performance, People & Organizations）**；
   - **2.2 Planning, Management & Control Techniques**：**左右脑协同模型（Left Hemisphere 逻辑收敛 = Python 确定性引擎 `check_plan` vs. Right Hemisphere 发散直觉 = 生成式 LLM + 人类项目经理）**、**Walt Disney 创意法（Dreamer · Realist · Critic）**、Yoji Akao / Benes & Groh (2017) **质量功能展开 QFD（House of Quality 质量屋：将员工抗拒点与需求转化为技术与组织设计参数）**。
2. **严格的学术方法论（Scientific Approach）**：
   - 每一条 SWOT 结论、变革阻力分析和评估指标都对应 `02-Recherche/literaturregister.md` 里的编号（`L01–L20`）。注意：L04、L08、L09、L11–L14 在登记表中是 **vorläufig（只读过摘要）**，幻灯片引用时不能写成"已核实"。
3. **现成可展示的变革赋能与监控工具**：
   - 用 **`PM-Agent`** 展示“**The AI Agent Proposes. Python Verifies. The Project Manager Decides.**”的人机协同治理结构；
   - 用 **`KI-Lab`**（25 分钟无 AI vs. 25 分钟有 AI 的对照实训沙盒）作为 **Training Concept（AI 素养实训场）** 与 **Evaluation Loop（计划中的评估指标 `O1–O9`）**。KI-Lab **还没有任何真人数据**（仓库 README："Vergleich mit Versuchspersonen steht aus"），所以 O1–O9 只作为评估设计和目标值展示，不能当结果讲。

### 1.1 修订说明（25.11.2026，对照讲义和仓库 `origin/main` 核对后）
- **理论主线收窄**：20 分钟讲不完 15 个框架。主线只用 **Kotter 8 步（指定读物）+ Map of Change / Action Plan Table**；其余框架每个只在最合适的一页出现一次（Lauer→阻力，Jost + QFD→成功因素，Disney→培训，Kemnitz Control→评估）。
- **184 秒那次运行**（11.11.2026）用的模型是 `claude-opus-5-5`，不是 `gpt-6-sol`；项目和团队（Anna、Ben、Clara）都是虚构的。幻灯片上要写明。
- **EU AI Act**：按技能分配任务属于 Annex III 4(b) 所列的"根据个人特征分配任务"，很可能算高风险系统，所以 Art. 14 按**有约束力**处理。这是 26.11 Codex 审查后改的，之前写的"PM 助手一般不算"不成立。不写 "100 % compliance"。
- **KI-Lab 不是双盲**：同一个人先后做两轮（一轮手动、一轮用 AI），各 25 分钟；只有评分人是盲评。
- **补一条真实短板**：23.11.2026 用 `gpt-6-sol` 跑了 3 次"遇到缺勤时重新排期"，只有 2 次重新分配了任务，而且这 2 次都没留缓冲（距截止日 0 个工作日）、也缺技能；剩下 1 次照样晚 4 个工作日，Python 也接受了，因为"晚于截止日"只算警告。这正是"PM decides"必须存在的理由。
- **讲义第 3 章（3.1 Stakeholder、3.2 Ethics、3.3 Opposition & Leadership）和 2.3 Process evaluation 还没发**：第 6–8、14 页先按通用框架写（power/interest grid），26.11 拿到讲义后补引用。
- 复用素材一律取自仓库 `origin/main`（本地克隆比它旧）。

---

## 2. 四人分工与 20 分钟时间分配总表（4 Speakers × 5 Minutes）

每人负责 **4 页幻灯片（约 5 分钟，每页约 1–1.5 分钟）**，结构均衡、逻辑递进：

| 演讲者 | 时间 | 负责章节（对应 Topic Proposal 2 任务要求） | 幻灯片页码 | 核心课程理论 + 复用的 IPM 资产 |
| :--- | :--- | :--- | :--- | :--- |
| **Speaker 1**<br>*(Context & Workflow)* | `00:00–05:00`<br>（5 分钟） | **开场 + Task 1：现有流程与 AI 应用场景**<br>*(Current Processes, Realistic Example & AI Applications)* | **Slides 1–4** | • **2.1.3 四维变革需求评估框架**<br>• **2.1.1 Evolutionary Change（渐进式变革定位）**<br>• **2.2.1 左右脑协同（Left vs. Right Brain）**<br>• **IPM 复用**：`baseline.md`（CPM `[L01]`、资源平衡 `[L15, L16]`、风险与 CCB）+ `PM-Agent` 九步流程与 4 轮 184 秒真实收敛数据 |
| **Speaker 2**<br>*(SWOT & Resistance)* | `05:00–10:00`<br>（5 分钟） | **Task 2：SWOT 矩阵 + Task 3：利益相关者与变革阻力分析**<br>*(SWOT Matrix, Stakeholder Analysis & Sources of Resistance)* | **Slides 5–8** | • **1.2.1 Lauer (2021) 三维起点（Individual/Structure/Culture）**<br>• **2.1.3 变革情绪曲线（Shock → Rejection → Insight → Integration）**<br>• **IPM 复用**：`chancen-risiken.md` & `ki-loesungen.md` 实证数据（Jagged Frontier `[L06]`、排期违规 `[L05]`、自动化偏见 `[L10, L11]`、时间错觉 `[L09]`、角色转变假设 `H1–H4`） |
| **Speaker 3**<br>*(Success Factors, Roadmap & Comms)* | `10:00–15:00`<br>（5 分钟） | **Task 4：成功要素 + Task 5 总路线图 & 5a 沟通计划**<br>*(Success Factors, QFD House of Quality, Map of Change & Communication Plan)* | **Slides 9–12** | • **1.2.2 Functional vs. Human Side & 1.2.3 Jost (2003) 文化驱动力（72% Role Models）**<br>• **2.2.3 QFD House of Quality（质量屋）**<br>• **1.3.2 Map of Change（五步变革地图 + Action Plan Table）** & **Kotter 八步法**<br>• **IPM 复用**：PMI (2025) 数据治理 `[L17]` + 核心口号与差异透明化设计 |
| **Speaker 4**<br>*(Training, Ethics & Evaluation)* | `15:00–20:00`<br>（5 分钟） | **Task 5b 培训方案 + 5c 伦理法律 + 5d 评估反馈闭环 + 总结**<br>*(Training via KI-Lab, Ethical/Legal Governance, Evaluation Loops & Conclusion)* | **Slides 13–16** | • **2.1.2 Bünnagel (2013) 自组织学习与容错文化** + **2.2.2 Walt Disney Method**<br>• **1.3.3 Kemnitz (2016) 五模块模型之 Control Module**<br>• **IPM 复用**：`KI-Lab` 25 分钟对照沙盒、GDPR 本地隔离与知情同意、EU AI Act Art. 14 `[L18]`、透明公平任务分配截图、量化指标 `O1–O9`（含 `O6` 盲从错误率）与挣值分析 EVA (SPI/CPI) |

---

## 3. Topic Proposal 2 五大任务详细拆解（供明天课堂讨论与定稿使用）

### Task 1: Description of Current Processes & Potential AI Applications (Speaker 1, Slides 3–4)
* **案例设定（Realistic Example）**：一家 50 人规模的德国工程与软件项目交付团队（或高校产学研研发部门），面临多项目并行、排期频繁延期、跨技能排班冲突和突发变更响应慢的痛点。
* **变革性质界定（Lecture 2.1.1）**：选定 **Evolutionary Change（渐进式优化变革）** 而非推倒重来的 Revolutionary Change——保留经 60 年验证的网络计划技术（CPM）与变更控制委员会（CCB）制度，用 AI 增强起草与排查效率，避免引发组织的“休克与恐慌（Shock and Panic）”。
* **As-Is 现有传统流程（源自 [baseline.md](file:///D:/claude/KI-gestuetztes-Projektmanagement/02-Recherche/baseline.md)）**：
  1. **Schedule & Dependency Planning**：依赖项目经理手动构建 AON 网络图并计算关键路径（Kelley & Walker 1959 `[L01]`；NASA 2020 `[L16]`）。
  2. **Resource Loading & Leveling**：人工核对组员技能、周工时与请假安排，手动平移任务消除过载（Watt 2014 `[L15, Ch. 11]`）。
  3. **Risk Analysis**：靠头脑风暴与经验清单填表，容易遗漏边缘风险（Watt 2014 `[L15, Ch. 16]`）。
  4. **Change Control**：面对范围或交期变更，重新核算排期与成本耗时极长，难以及时提交 Sponsor 或 CCB 拍板（`[L15, Ch. 17]`）。
* **To-Be AI 赋能流程与左右脑协同（源自 [README.md](file:///D:/claude/KI-gestuetztes-Projektmanagement/README.md) + Lecture 2.2.1）**：
  - 将课程 2.2.1 的 **左右脑理论（Human Brain Hemispheres）** 映射为人机协同架构：
    - **Right Hemisphere（发散、直觉、联想、探索）** $\rightarrow$ **LLM Agent + 人类创意**：快速生成任务拆解草案（WBS）、穷举潜在风险（盲测得分 8.6 vs. 人类专家 5.7 `[L03]`）、在对话中模拟“如果后端延期两倍会怎样”的假设场景。
    - **Left Hemisphere（逻辑、规则、顺序、收敛）** $\rightarrow$ **Python 确定性校验引擎（`check_plan`）**：LLM 不擅长算术与多约束排期（Jain & Wetter 2025 `[L05]`），因此由 Python 精确计算关键路径、缓冲天数、休假冲突、技能缺口及 SPI/CPI 挣值指标，将违规项打回给 Agent 重修。
    - **Executive Synthesis（最终裁决）** $\rightarrow$ **人类项目经理（Project Manager）**：查看 Python 算出的 Plan Diff 与保留警告，点击“Adopt（采纳）”或“Reject（驳回）”。
  - **实证案例数据**：展示 2026 年 11 月 11 日的真实运行记录：4 轮迭代，耗时 184 秒，模型 `claude-opus-5-5`。初稿比截止日晚 8 个工作日，最终版提前 3 个工作日完成，0 错误 0 警告。项目和团队都是虚构的。这是 1 次运行，不是统计结果。

---

### Task 2: SWOT Matrix Focusing on AI Implementation (Speaker 2, Slide 5)
结合 [chancen-risiken.md](file:///D:/claude/KI-gestuetztes-Projektmanagement/02-Recherche/chancen-risiken.md) 与 [ki-loesungen.md](file:///D:/claude/KI-gestuetztes-Projektmanagement/02-Recherche/ki-loesungen.md)，构建带完整学术引用的 $2\times2$ SWOT 矩阵：

| **Strengths（内部优势 — 系统与组织优势）** | **Weaknesses（内部劣势 — 现有短板与约束）** |
| :--- | :--- |
| • **Neuro-Symbolic 混合防错架构**：LLM 提案 + Python 确定性校验（`check_plan`）。硬性错误（未知人员、循环依赖）直接打回给 Agent；警告（错过截止日、无缓冲、过载、缺技能）保留给项目经理看。对比：Microsoft Copilot for project 的文档写明不处理依赖关系 `[L19, L20]`。<br>• **主权与决策权清晰（Human-in-the-Loop）**：无自由文本黑箱输出，所有变更以确定性 Diff 呈现，人类保留 100% 最终审批权。<br>• **内置隐私与合规基础设施**：调用高校/企业私有合规端点（`OPENAI_BASE_URL`），项目与个人数据（`data/`, `logs/`）纯本地存储。 | • **多约束耦合下模型原生脆弱性**：当依赖关系与请假、时间窗、互斥资源叠加时，LLM 满足率从 0.97 骤降至 0.18–0.92（Jain & Wetter 2025 `[L05]`）。<br>• **生成对策偏通用、缺乏业务语境**：AI 提出的缓解措施不如资深专家具体接地气（Nyqvist et al. 2024 `[L03]`；Martin et al. 2025 `[L04]`）。<br>• **高度依赖内部历史数据质量**：若无标准化任务与工时记录，AI 估算偏差大（PMI 2025 `[L17]`）。<br>• **自有原型的实测短板**：23.11.2026 用 `gpt-6-sol` 做缺勤重排，3 次里只有 2 次重新分配了任务，而且都没留缓冲、缺技能（仓库 `03-Experiment/agentenlauf-2026-11-23`）。 |
| **Opportunities（外部机会 — 效率与能力跃迁）** | **Threats（外部威胁 — 行为偏见与合规风险）** |
| • **显著的效率与文书质量提升**：在模型能力范围内，知识工作者提速 25.1%–37%，产出质量提升超 40%（Dell'Acqua et al. 2023 `[L06]`；Noy & Zhang 2023 `[L07]`）。<br>• **赋能初级员工、拉平能力差距**：经验较少者受益最大（低分组绩效提升 +43% vs. 高分组 +17% `[L06]`；新手提升 +34% `[L08]`）。<br>• **风险识别更全面结构化**：盲评中 AI 风险识别显著高于行业均值（8.6 vs. 5.7 `[L03]`；Barcaui & Monat 2023 `[L02]`）。 | • **参差不齐的技术边界（Jagged Frontier）**：一旦任务超出模型能力边界，使用 AI 者的正确率反比不用 AI 低 19 个百分点（60–70% vs. 84.5% `[L06]`）。<br>• **自动化偏见（Automation Bias）与批判性思维退化**：越信任 AI 的员工越少做批判性核查（Lee et al. 2025 `[L10]`；Parasuraman & Manzey 2010 `[L11]`）。<br>• **主观时间收益错觉**：开发者自以为快了 20%，实测反而慢了 19%（Becker et al. 2025 `[L09]`）。<br>• **监管与工会合规压力**：GDPR、德国工会（Betriebsrat）对员工行为与绩效监控的共同决定权（BetrVG §87(1) Nr. 6）；EU AI Act Art. 14 `[L18]` 只强制约束高风险系统，这里作为设计原则采用。 |

---

### Task 3: Stakeholder Analysis & Sources of Resistance (Speaker 2, Slides 6–8)
1. **变革起点三维诊断（Lauer 2021 Triad, Lecture 1.2.1）**：
   - **Individual（个体层）**：Skills（需掌握约束校验与边界判断 `H2`）、Roles（从“计划撰写者”向“任务督导者 Task Steward”转型 `H1`）、Behavior（克服拒用或盲从两极分化）。
   - **Structure（结构层）**：Strategy & Processes（将 `PM-Agent` 嵌入 9 步项目生命周期与 CCB 审批流）、Resources & Technology（本地部署 + 高校/企业私有 LLM API + 培训时间预算，呼应 Thesis 2“变革不是免费的”）。
   - **Culture（文化层，Schein 2010 / Wien & Franzke 2014）**：从“凭资深 PM 个人经验拍脑袋”的隐性亚文化，转向“数据校验 + 容许试错（Bünnagel 2013）”的协同文化。
2. **利益相关者分析矩阵（Stakeholder Analysis, Syllabus 3.1）**：
   - **资深项目经理（Senior PMs）**：高影响力 / 易产生高抵触。痛点：身份认同受威胁（Fear of replacement）、认为 AI 不懂复杂现场（Lack of trust `[L04]`）。
   - **初级项目经理 / 助理（Junior PMs）**：中等影响力 / 高接受度。痛点：虽然提速明显（`+43%` `[L06]`），但因经验不足更容易漏看 AI 的隐蔽排期错误（`H3`, Automation Bias `[L10]`）。
   - **项目组员（Developers / Engineers）**：受任务分配直接影响。痛点：担心 AI 派活不公、工时被压榨、或自己的绩效数据被后台监控。
   - **高管与项目发起人（Executive Sponsors）**：高权力 / 关注 ROI 与交期。痛点：对 AI 抱有不切实际的“一键全自动”幻想，忽视培训与数据清洗投入（Thesis 2 & 4）。
   - **工会与数据保护官（Works Council *Betriebsrat* & DPO）**：拥有合规否决权。痛点：严查 GDPR 个人数据外传与员工行为监控。
3. **阻力来源与情绪曲线映射（Change Curve: `Shock → Rejection → Insight → Integration`, Lecture 2.1.3）**：
   - 将 **Fear of Replacement（被取代恐惧）**、**Lack of Trust vs. Over-Trust（信任失衡）**、**Missing Skills（技能断层）**、**Time-Saving Illusion（效率错觉 `[L09]`）** 精准对齐到情绪曲线的四个阶段，并给出每阶段的领导力干预动作。

---

### Task 4: Analyze Success Factors & QFD House of Quality (Speaker 3, Slides 9–10)
1. **软硬因素与跨学科协同（Hard vs. Soft Factors & Functional vs. Human Side, Lecture 1.2.2 & 1.2.3）**：
   - 引用 Stolzenberg & Heberle (2021)：技术实现（Functional side）只是基础，**不可直接编程的人性面因素（Human side：接受度、对必要性的认同、参与意愿、实施支持）**才是成败关键。
   - 引用 **Jost (2003) 企业文化驱动力数据（Lecture 1.2.3 Slide 19）**：
     - **72% Managers as role model**（高管与资深 PM 带头在例会中使用 `PM-Agent` 审查 Diff）；
     - **44% Opportunities of self-organization**（团队自主决定如何使用 Agent 调整排期，绝不强制自动覆盖）；
     - **43% Internal Communication**（透明披露模型能力边界与数据流向）；
     - **33% Feedback / Career Dialogs / Coaching**（通过 `KI-Lab` 提供一对一复盘而非绩效考核）。
   - 引用 **PMI (2025) `[L17]`**：高生产力收益的组织中，**45%** 优先投资内部项目数据清洗与治理（对比初级组织的 29%）。
2. **工具创新：QFD 质量屋（House of Quality, Lecture 2.2.3, Yoji Akao / Benes & Groh 2017）**：
   - 将员工与利益相关者的定性诉求（**What? Customer/Employee Requirements**）转化为变革方案的定量技术与管理特征（**How? & How much?**）：
     - *What 1*: 消除被取代恐惧与失控感（权重 9） $\rightarrow$ *How*: 强制人工审批门禁（`Adopt/Reject` Diff）+ 保留 CCB/Sponsor 升级机制（`R7`） $\rightarrow$ *Target*: 100% 关键决策由人类签署。
     - *What 2*: 杜绝 AI 排期算错与资源撞车（权重 9） $\rightarrow$ *How*: Python 确定性校验器 `check_plan` 拦截循环依赖与未知人员，过载和缺技能作为警告显示 $\rightarrow$ *Target*: 0 个硬性错误进入人工评审，100 % 的警告在采纳前被确认。
     - *What 3*: 防止盲目信任（Automation Bias）（权重 8） $\rightarrow$ *How*: 显式警告徽章 + `KI-Lab` 沙盒纠错实训 $\rightarrow$ *Target（目标值，未测）*: 培训后 `O6`（被原样采纳的 AI 错误）比基线减半。
     - *What 4*: 保护个人隐私与分配公平（权重 8） $\rightarrow$ *How*: 本地数据隔离 + 私有端点 + 透明技能/工时解释卡片 $\rightarrow$ *Target*: 上线前签好 Betriebsvereinbarung，DPIA 完成；Art. 14 的监督要求作为设计原则落实。

---

### Task 5: Step-by-Step Strategy for the Change Process (Speakers 3 & 4, Slides 11–15)

#### 5.0 宏观路线图：Map of Change 五步法 + Action Plan Table（Lecture 1.3.2 & Kemnitz 2016 转型五模块）
按照课件 1.3.2 的 **Map of Change 5 Steps**，设定终极愿景（Vision）：**“Human-Centered, Evidence-Based AI Project Management”**，拆解为 4 个行动维度（Dimensions），汇入 **3 个里程碑（Milestones M1–M3）** 并转化为课件第 14 页要求的标准 **Action Plan Table**：

| Core Topic (Dimension) | Exact Goal | Priority | Target End Date | Est. Effort | Interdependencies | Responsible Owner |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Data & Governance Readiness**<br>*(Planning & Org Module)* | Clean historical PM templates; deploy local `PM-Agent` on university/enterprise endpoint with GDPR consent | High (P1) | Month 1 (M1: Foundation) | 40 h | Prerequisite for all pilots | IT Lead & Data Protection Officer (DPO) |
| **2. Stakeholder Alignment & Comms**<br>*(Leadership Module)* | Launch *"AI Proposes, Python Verifies, PM Decides"* campaign; sign Works Council (*Betriebsrat*) agreement | High (P1) | Month 1 (M1: Foundation) | 25 h | Parallel to Topic 1 | Change Sponsor & Senior PM Multipliers |
| **3. `KI-Lab` Literacy Sandbox**<br>*(HR Allocation Module)* | Run 25-min manual vs. AI simulation for all PMs; train Walt Disney critique & constraint verification (`H2`) | High (P1) | Month 2 (M2: Pilot & Training) | 60 h | Depends on Topics 1 & 2 | HR Development & Change Champions |
| **4. Pilot Projects & Hybrid Rollout**<br>*(Organization & Leadership)* | Apply `PM-Agent` in 3 pilot projects across all 9 lifecycle stages with weekly peer coaching | Medium (P2) | Month 3 (M2: Pilot & Training) | 80 h | Depends on Topic 3 | Pilot Project Managers |
| **5. Evaluation & Continuous Audit**<br>*(Control Module)* | Measure `O1–O9` metrics (esp. `O6` Automation Bias) & EVA (`SPI/CPI`); refine prompts & institutionalize | Medium (P2) | Month 4 (M3: Full Integration) | 30 h | Depends on Topic 4 | PMO Director & Quality Auditor |

#### 5a. Communication Plan（沟通计划 — Speaker 3, Slide 12）
* 结合 **Kotter 八步法（Steps 1–4）** 与 **Stolzenberg & Heberle Thesis 2 & 4（权力共享、信息透明、启用乘数效应 Multipliers）**：
  - **核心叙事（Core Narrative）**：**“The AI Agent Proposes. Python Verifies. The Project Manager Decides.”** —— 用架构事实证明 AI 只是消除繁琐排期试算的“副驾驶”，项目经理反而拥有了更高维度的裁决权（Task Stewardship `H1`）。
  - **分层沟通矩阵**：
    - *对 Senior PMs*：邀请担任 **Multipliers（变革乘数/内训导师，Lecture 1.3.1 Thesis 2）**，用他们的实战经验定义 Python 校验规则与风险评估标准，化阻力为领导力；
    - *对 Junior PMs & Team*：明确工具展示“为什么分配给某人及谁可替补（[planung-aufgabe.jpg](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/planung-aufgabe.jpg)）”是为了保护员工免受隐形过载（Resource Leveling），而非监控；
    - *对 Works Council & Management*：定期公布里程碑进展与短期胜利（Kotter Step 6 Short-Term Wins：如 184 秒完成 4 轮排期优化）。

#### 5b. Training Concept: Building AI Literacy via `KI-Lab`（培训方案 — Speaker 4, Slide 13）
* 理论支点：**Bünnagel (2013) 自组织学习与智能容错文化（Intelligent Culture of Failure / Trial-and-Error, Lecture 2.1.2）** + **Walt Disney Method（Lecture 2.2.2）**。
* 将已落地的 **[KI-Lab](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/ki_lab/README.md)** 转化为三阶企业实训体系：
  1. **Stage 1 — Cognitive Framing（认知破冰）**：讲解 *Jagged Technological Frontier* `[L06]` 与左右脑分工，打破“AI 全能”或“AI 无用”的极端认知。
  2. **Stage 2 — Controlled Sandbox Trial-and-Error（`KI-Lab` 25+25 分钟对照实训；同一人做两轮，评分人盲评）**：
     - 每位学员在 `KI-Lab` 中完成两轮等难度排期与变更风险案例（一轮纯手动、一轮带 AI 助手，即机构端点上的 `gpt-6-sol`）；
     - 运用 **Walt Disney Method（Lecture 2.2.2 Slide 15）** 引导学员与 AI 交互：
       - *Dreamer（梦想家）*：让 AI 发散生成全面风险清单与重排方案；
       - *Realist（实干家）*：结合团队真实日历、休假与技能做结构化落地；
       - *Critic（批评家）*：专门挑出 AI 草案中的依赖冲突、资源双占、遗漏测试或越权开支（训练核心能力 `H2`）。
  3. **Stage 3 — Calibration & Debriefing（校准与复盘）**：对比学员的“主观省时感知（`time_spent`）”与“客观耗时差（`O1`）”以及“漏检的 AI 原始错误（`O6`）”，针对性消除 Automation Bias `[L11]`。

#### 5c. Ethical and Legal Considerations（伦理与法律考量 — Speaker 4, Slide 14）
* 直接复用 [README.md](file:///D:/claude/KI-gestuetztes-Projektmanagement/README.md#L281-L291)、[teilnahmeinformation.md](file:///D:/claude/KI-gestuetztes-Projektmanagement/03-Experiment/teilnahmeinformation.md) 与 [literaturregister.md](file:///D:/claude/KI-gestuetztes-Projektmanagement/02-Recherche/literaturregister.md#L42)：
  1. **Data Privacy (GDPR / DSGVO)**：
     - **数据最小化与本地隔离**：团队成员档案（`data/`）、运行日志（`logs/`）与实验记录严格保存在本地并加入 `.gitignore`；
     - **受控机构端点**：含团队数据（姓名、技能、周工时、备注）的 prompt 会离开本机，但只发往高校/企业内部接口（`OPENAI_BASE_URL`）。幻灯片上不写"数据不出本地"；
     - **法律依据**：原型在每次调用前要求确认所有人已同意。但在企业里员工依赖雇主，只靠同意不够稳，所以法律依据写进 works agreement（GDPR Art. 88），上线前做 DPIA（Art. 35）。
  2. **EU AI Act Art. 14 ("Human Oversight") `[L18]` & Laux/Ruschemeier (2025) `[L14]`**：
     - 按技能分配任务很可能属于 Annex III 4(b) 的高风险系统，所以 Art. 14 按有约束力处理；
     - Laux/Ruschemeier（L14，目前只读过摘要）认为“单纯放一个人在屏幕前不能防止自动化偏见”；
     - `PM-Agent` 从系统设计上落实 Art. 14(4)(b) 与 (d)：自动高亮约束警告、由 Python 而非大模型生成前后差异对比（Diff），并赋予项目经理随时一键推翻或手动改表（Override/Reject）的权力。
  3. **Fairness, Transparency & Anti-Surveillance（公平性与反监控）**：
     - **可解释分配（Explainable Assignment）**：每个任务的指派理由、所需技能等级、当前负荷、缓冲期和备选接替人完全透明（见 `planung-aufgabe.jpg`），防止偏见派活；
     - **严禁绩效监控**：Token 消耗与 `KI-Lab` 测评数据仅用于系统调优与个人学习反馈，不与薪酬考核挂钩（符合德国 Betriebsrat 共同决定权要求）。

#### 5d. Evaluation and Feedback Loops（评估与反馈闭环 — Speaker 4, Slide 15）
* 理论支点：**Kemnitz (2016) 转型模型第 5 模块 Control Module（Lecture 1.3.3 Slide 21：Target/actual comparison → Examination of deviations → Corrective measures or fundamental plan revision → Audit）**。
* **第一层：变革采纳与人机协同质量评估（源自 [chancen-risiken.md](file:///D:/claude/KI-gestuetztes-Projektmanagement/02-Recherche/chancen-risiken.md#L43-L60) `O1–O9`）**：
  - `O1` **Net Time Delta**（`time_delta_ai_minus_manual`）：真实规划耗时变化；
  - `O2 & O3` **Plan & Risk Quality Score**：基于 100 分制量表（依赖 20、资源 15、里程碑 15、风险识别 20、优先级 15、对策 15），由两位评分人盲评（含 `O9` 评分者间信度 `rater_disagreements`）；
  - `O4 & O5` **Severe Constraint Errors**（`severe_errors`）：硬约束违规次数（漏测试、资源同日双占、超预备费未上报 Sponsor）；
  - `O6` **Adopted AI Errors (Automation Bias Rate)**：对比 `first_ai_draft` 与 `final` 终稿，统计员工未加修改直接放行的 AI 原生错误比例。若 `O6` 偏高，安排下一轮 `KI-Lab` 专项批评家（Critic）复训。注意 `analysis.py` 目前还算不出 O6，需要评分人手工标注；
  - `O7` **Time & Trust Calibration**：对比主观问卷（`time_spent`, `trust`）与客观表现，纠偏盲目自信。
* **第二层：日常项目运营反馈闭环（源自 `PM-Agent` Durchführung & Kontrolle）**：
  - `Planung → Durchführung → Kontrolle → Rest mit dem Agenten umplanen` 闭环；
  - 基于 0/100 法的 **Earned Value Analysis（挣值分析 SPI 进度绩效指数 / CPI 成本绩效指数）** 与自动延期预测（Prognose），一旦发现关键路径偏移立即触发新一轮人机协同重排，并在项目收尾沉淀 **Lessons Learned**。

---

## 4. 文件夹交付物清单（Deliverables in `D:\claude\change management\`）

1. `PROJECT_PLAN.md`（本文件）：26.11 课上小组对齐用的总蓝图。
2. `deck.py`：唯一的内容来源，包含 16 页的标题、要点、讲稿（每人约 5 分钟）和参考文献。要改内容就改这里，然后重新生成。
3. `HSBI_CM_Topic2_AI_Integration.pptx`：运行 `python build_pptx.py` 生成。16:9 英文课件，嵌入 `PM-Agent` 截图，SWOT/QFD/Action Plan 是原生表格，讲稿在每页备注里。
4. `handout.pdf`：运行 `python build_handout.py` 生成（先出 HTML，再用 Edge 转 PDF）。内容：案例、SWOT、Action Plan、KPI、参考文献。
5. `assets/`：从仓库 `origin/main` 导出的截图。
6. `lectures/`：课程讲义 PDF。

## 5. 时间线
- 25.11：生成 PPTX 和讲义 v1。
- 26.11 课上：小组按 v1 对齐分工，填上四位讲者的名字（先征得本人同意）；拿到讲义 3.x/2.3 后补引用。
- 27.11–01.12：每位讲者改自己 4 页的讲稿（在 `deck.py` 里改），生成 v2。
- 02.12：计时彩排，每人不超过 5:00，出终版。
