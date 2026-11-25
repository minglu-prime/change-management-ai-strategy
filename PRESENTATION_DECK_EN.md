# Designing an Evolutionary Change Strategy for AI Integration in Project Management
**HSBI · Bachelor Digital Technologies (B.Eng.) · Change Management (WS 2026/2027)**  
**Lecturer**: Diana Sonnenberg (M.Sc.)  
**Assessment Date**: December 3, 2026  
**Topic**: Topic Proposal 2 — *Designing a Change Strategy for AI Integration in the Workplace*  
**Case Study Repository**: [`KI-gestuetztes-Projektmanagement` (`PM-Agent` & `KI-Lab`)](file:///D:/claude/KI-gestuetztes-Projektmanagement/README.md)  
**Presentation Structure**: **4 Speakers × 5 Minutes = 20 Minutes Total (16 Slides, 4 Slides per Speaker)**

---

## Speaker Allocation Overview

| Speaker | Time Slot | Slides | Section Focus (Topic Proposal 2 Alignment) |
| :--- | :--- | :--- | :--- |
| **Speaker 1** | `00:00 – 05:00` | **Slides 1 – 4** | **Introduction & Task 1**: Demand for Change, As-Is Project Management Baseline, and To-Be Hybrid AI Workflow (`PM-Agent`) |
| **Speaker 2** | `05:00 – 10:00` | **Slides 5 – 8** | **Task 2 & Task 3**: Empirical SWOT Matrix, Lauer's (2021) Change Triad, Stakeholder Matrix, and Resistance along the Change Curve |
| **Speaker 3** | `10:00 – 15:00` | **Slides 9 – 12** | **Task 4 & Task 5 (Part 1)**: Hard vs. Soft Success Factors, QFD House of Quality, Map of Change & Action Plan, and Communication Plan |
| **Speaker 4** | `15:00 – 20:00` | **Slides 13 – 16** | **Task 5 (Part 2) & Conclusion**: `KI-Lab` Literacy Training Sandbox, Ethical & Legal Governance (GDPR / EU AI Act), Control & Evaluation Loops (`O1–O9`), and Takeaways |

---

# PART 1 — SPEAKER 1 (00:00 – 05:00): Context & Workflow Transformation (Task 1)

---

## Slide 1: Title & Project Positioning
**Title**: Designing an Evolutionary Change Strategy for AI Integration in Project Management  
**Subtitle**: A Scientific Case Study Based on the Hybrid Human-AI System *PM-Agent* & *KI-Lab*  

### On-Slide Content
* **Course**: Change Management (WS 2026/2027) — Diana Sonnenberg (M.Sc.)
* **Topic Proposal 2**: Analyze and develop a change management strategy for implementing AI systems in an organizational environment
* **Core Guiding Principle**:
  > *"The AI Agent Proposes. Python Verifies. The Project Manager Decides."*  
  > *(Der Agent schlägt vor. Python prüft nach. Die Projektleitung entscheidet.)*
* **Team Structure**: 4 Presenters · 16 Slides · Grounded in Course Frameworks (Lectures 1.1–2.2) & 20 Empirical/Regulatory Sources (`[L01–L20]`)
* **Visual**: [`startseite.jpg`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/startseite.jpg) (Landing page of the *PM-Agent* platform showing the 9-step project path and the 3-step governance principle)

### Speaker Notes (Speaker 1 · ~1.0 min)
> "Good afternoon everyone. Today our team presents our semester project for Topic Proposal 2: *Designing a Change Strategy for AI Integration in the Workplace*. Instead of discussing a purely hypothetical AI rollout, we base our change strategy on a real, working software case study we developed and empirically researched at HSBI: **PM-Agent**, an AI-assisted project management platform, together with its controlled training and evaluation server, **KI-Lab**.  
> Throughout our 20-minute presentation, the four of us will show why introducing generative AI into project management fails when treated merely as an IT installation—and how we combine the conceptual frameworks from our Change Management lectures with 20 peer-reviewed empirical studies to turn our core principle—*'The AI Agent Proposes. Python Verifies. The Project Manager Decides'*—into a sustainable organizational transformation."

---

## Slide 2: Organizational Context & Demand for Change
**Title**: Assessing the Demand for Change: Evolutionary Optimization vs. Revolution  
**Theoretical Anchor**: *Lecture 2.1.1 (Evolution vs. Revolution) & Lecture 2.1.3 (4-Field Analysis Scheme, Kemnitz 2016)*

### On-Slide Content
* **Realistic Organizational Setting**: Mid-sized engineering & software project organization (50+ staff, multi-project matrix) struggling with planning bottlenecks, resource conflicts, and delayed change impact assessments.
* **Strategic Positioning — Evolutionary Change (Optimization)** *(Lecture 2.1.1)*:
  * Retain tried-and-tested PM structures (Critical Path Method, Earned Value, Change Control Boards) while adapting workflows via AI assistance.
  * Avoid the *"Shock and Panic"* of a disruptive revolution by building on existing structures (*Charles Darwin principle of adaptability*).
* **4-Field Analysis Scheme to Assess Demand for Change** *(Lecture 2.1.3, Slide 18)*:

| Design Field | Identified Demand for Change in Project Management |
| :--- | :--- |
| **1. Governance & Compliance** | EU AI Act Art. 14 (`[L18]`), GDPR employee data protection, and preserving clear human accountability |
| **2. Strategy & Risk Management** | High schedule volatility; manual risk lists miss edge cases (human experts average 5.7/10 vs. AI 8.6/10 `[L03]`) |
| **3. Performance (Results)** | Re-planning after scope or absence changes is slow; need objective metrics (`SPI/CPI` & quality rubrics) |
| **4. People & Organizations** | Shift from manual drafting to critical verification (*Task Stewardship* `[L10]`); mitigating fear & automation bias |

### Speaker Notes (Speaker 1 · ~1.2 min)
> "Before changing any workflow, Lecture 2.1 teaches us to ask two fundamental questions: *What is the exact demand for change?* and *Should the change be revolutionary or evolutionary?*  
> Our case organization is a mid-sized engineering and software project delivery unit where project managers spend hours manually reconciling dependencies, team absences, and risk registers. Using the four-field analysis scheme from Lecture 2.1.3, we diagnosed the need for change across Governance, Strategy & Risk, Performance, and People.  
> Crucially, we design this transition as an **Evolutionary Change—an optimization** in the sense of Kemnitz (2016). Rather than discarding proven project management standards and causing organizational shock, we retain the formal rules of scheduling and governance while embedding AI as an evolutionary co-pilot."

---

## Slide 3: Task 1A — Description of Current Processes (As-Is Baseline)
**Title**: Task 1A: Existing Project Management Workflows Without Generative AI  
**Theoretical Anchor**: *Topic Proposal 2 Task 1 · Empirical Baseline (`[L01, L15, L16]`)*

### On-Slide Content
* **Four Core Manual Processes in Classical Project Management** ([`baseline.md`](file:///D:/claude/KI-gestuetztes-Projektmanagement/02-Recherche/baseline.md)):

| Process Step | Inputs | Manual Activities (As-Is Workflow) | Bottlenecks & AI Opportunity |
| :--- | :--- | :--- | :--- |
| **1. Schedule & Dependency Planning** | Scope, WBS packages, calendars `[L16]` | Link predecessors (AON network), estimate durations, compute critical path & float `[L01, L15 Ch. 10]` | Time-consuming manual drafting; slow what-if simulation |
| **2. Resource Loading & Leveling** | Draft schedule, skill matrix, absences `[L16]` | Assign staff by skill & weekly hours; shift tasks manually to eliminate double-booking `[L15 Ch. 11]` | High human error rate when absences & multi-skill tasks overlap |
| **3. Risk Identification & Analysis** | Baseline plan, experience checklists | Brainstorm risks, rate probability/impact, define mitigation owners `[L15 Ch. 16]` | Cognitive blind spots; incomplete risk lists under time pressure `[L03]` |
| **4. Change Control & Re-Planning** | Status deviations, change requests | Evaluate impact on time/cost/quality; escalate to Sponsor / Change Control Board (CCB) `[L15 Ch. 17]` | Re-calculating downstream impacts takes hours instead of seconds |

* **Key Observation**: Kelley & Walker (1959) `[L01]` created Critical Path scheduling to enable *"management by exception"*—yet today's PMs are trapped in manual spreadsheet maintenance.

### Speaker Notes (Speaker 1 · ~1.3 min)
> "Let's look at Task 1: our existing workflows before AI integration. Based on Watt (2014), the NASA Schedule Management Handbook (2020), and Kelley and Walker's original 1959 Critical Path Method paper, our baseline consists of four interconnected processes.  
> First, Schedule and Dependency Planning, where the PM links work packages and calculates the critical path. Second, Resource Loading and Leveling, matching required skills against each team member's weekly capacity and vacation days. Third, Risk Analysis, which relies heavily on manual brainstorming checklists. And fourth, Change Control, where every delay or scope change must be re-calculated and presented to the Project Sponsor or Change Control Board.  
> While this manual baseline is methodologically sound, it has two severe bottlenecks: drafting initial plans and risk registers takes too long, and recalculating schedules during unexpected disruptions paralyzes decision-making."

---

## Slide 4: Task 1B — To-Be Hybrid AI Workflow & Left/Right Brain Synergy
**Title**: Task 1B: The *PM-Agent* Hybrid Workflow — Combining Left & Right Brain Strengths  
**Theoretical Anchor**: *Lecture 2.2.1 (Left vs. Right Cerebral Hemisphere & Fuzzy Front End) · `[L05]`*

### On-Slide Content
* **Why Pure LLMs Fail in Project Scheduling**: LLMs excel at divergent text/risk ideation `[L03]`, but violate hard constraints when absences, time windows, and resource limits interact (*R-ConstraintBench* WAUC drops from `0.97` to `0.18–0.92` `[L05]`).
* **Our Solution — Left & Right Hemisphere Division of Labor** *(Lecture 2.2.1, Slides 5–7)*:
  1. **Right Hemisphere (Divergent, Explorative, Associative) $\rightarrow$ LLM Agent**: Breaks down the *Fuzzy Front End* into work packages, proposes skill assignments, identifies comprehensive risks, and explores conversational *"What-if"* scenarios.
  2. **Left Hemisphere (Convergent, Analytic, Rule-Oriented) $\rightarrow$ Deterministic Python Engine (`check_plan`)**: Computes exact dates, critical path, buffer days, resource utilization, and Earned Value (`SPI/CPI`). Rejects invalid plans and loops feedback to the Agent.
  3. **Human Executive Control $\rightarrow$ Project Manager**: Reviews Python-calculated diffs & warnings; decides whether to **Adopt** or **Reject**.
* **Real Empirical Run (Nov 11, 2026 · 4 Rounds · 184 Seconds)**:
  * *Round 1*: Agent drafts 17 tasks (220 h) $\rightarrow$ Python flags **8 working days past deadline**.
  * *Rounds 2–3*: Agent re-slices to 18 tasks (214 h) & adjusts 1 dependency $\rightarrow$ Python confirms **0 errors, 0 warnings**.
  * *Round 4*: Risks added & accepted with **3 working days buffer**.
* **Visuals**: [`planung-verlauf.jpg`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/planung-verlauf.jpg) & [`planung-ergebnis.jpg`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/planung-ergebnis.jpg)

### Speaker Notes (Speaker 1 · ~1.5 min)
> "How should AI be integrated into these four processes? In Lecture 2.2.1, we learned that managing the *Fuzzy Front End* requires combining the brain's right hemisphere—divergent, associative thinking—with the left hemisphere—convergent, rule-oriented logic.  
> Empirical benchmarks by Jain and Wetter (2025) prove that large language models alone cannot reliably solve resource-constrained project scheduling: when absences and concurrent resource limits interact, LLM accuracy drops as low as 18%.  
> Therefore, our target workflow in **PM-Agent** separates the two hemispheres architecturally:  
> The **LLM Agent acts as the Right Hemisphere**, structuring ideas into tasks, drafting risk registers, and proposing re-planning options.  
> **Python acts as the Left Hemisphere**: our deterministic verifier `check_plan` calculates all dates, critical paths, skill matches, and vacation conflicts. If the AI violates a rule, Python rejects the draft and sends the exact error back to the Agent.  
> As shown in our real run screenshot on the right, the Agent and Python iterated through 4 rounds in just 184 seconds—turning an initial 8-day deadline overrun into a conflict-free schedule with a 3-day buffer, ready for the human project manager's final decision. Now I hand over to Speaker 2 for our SWOT and Resistance analysis."

---

# PART 2 — SPEAKER 2 (05:00 – 10:00): SWOT Matrix & Resistance Analysis (Tasks 2 & 3)

---

## Slide 5: Task 2 — Evidence-Based SWOT Matrix for AI Implementation
**Title**: Task 2: Empirical SWOT Matrix Focusing on Workplace AI Implementation  
**Theoretical Anchor**: *Topic Proposal 2 Task 2 · Empirical Literature Register `[L02–L20]`*

### On-Slide Content

| **STRENGTHS (Internal — Architecture & Organization)** | **WEAKNESSES (Internal — Technical & Data Limits)** |
| :--- | :--- |
| • **Neuro-Symbolic Verification Loop**: Combining LLM ideation with deterministic Python scheduling eliminates arithmetic & dependency hallucinations (overcoming MS Copilot's lack of dependency/resource support `[L19, L20]`).<br>• **Preserved Human Sovereignty**: No unverified free-text plans; Python computes exact plan diffs (`planung-gespraech.jpg`) before the PM approves.<br>• **Privacy-by-Design Infrastructure**: Local data isolation (`data/`, `logs/`) + institutional LLM endpoint (`OPENAI_BASE_URL`). | • **LLM Fragility Under Coupled Constraints**: Native LLM performance degrades sharply when absences, capacities, and predecessors collide (`[L05]`).<br>• **Generic AI Mitigation Proposals**: While AI identifies more risks, its proposed countermeasures are less context-specific than veteran experts' (`[L03, L04]`).<br>• **High Dependency on Internal Data Hygiene**: Poorly maintained skill matrices or historical actuals degrade output quality (`[L17]`). |
| **OPPORTUNITIES (External — Productivity & Upskilling)** | **THREATS (External — Cognitive Bias & Compliance)** |
| • **Verified Speed & Quality Gains**: Inside the AI frontier, professionals complete tasks **25.1%–37% faster** with **>40% higher quality** (`[L06, L07]`).<br>• **Leveling Up Junior Staff**: Lower-skill or novice employees gain the most (**+43%** vs. +17% for top performers `[L06]`; **+34%** for novices `[L08]`).<br>• **Superior Risk Completeness**: Blinded peer review rates AI risk identification higher than human averages (**8.6 vs. 5.7** `[L03]`; structured head-start `[L02]`). | • **The "Jagged Technological Frontier"**: On tasks outside model capabilities, AI users are **19 percentage points less accurate** than manual workers (60–70% vs. 84.5% `[L06]`).<br>• **Automation Bias & Reduced Critical Thinking**: Higher trust in AI correlates with lower critical verification (`[L10, L11]`).<br>• **Time-Saving Illusion**: Users perceived a 20% speedup while actually working **19% slower** (`[L09]`).<br>• **Regulatory & Works Council Hurdles**: EU AI Act Art. 14 oversight rules `[L18]` & German *Betriebsrat* anti-surveillance laws. |

### Speaker Notes (Speaker 2 · ~1.3 min)
> "Thank you. Moving to Task 2, we synthesized an evidence-based SWOT matrix grounded in 20 academic and industry sources from our research repository.  
> Under **Strengths**, our hybrid Python-plus-LLM architecture solves a major gap in commercial tools like Microsoft Copilot for Project, which explicitly states in its documentation `[L20]` that it cannot generate task dependencies or resource assignments.  
> Under **Weaknesses**, we acknowledge that LLMs still struggle with multi-constraint logic `[L05]`, produce generic risk countermeasures `[L03]`, and depend heavily on clean internal data `[L17]`.  
> Looking at **Opportunities**, field experiments at Harvard and MIT `[L06, L07]` prove productivity speedups of 25 to 37 percent and over 40 percent quality gains within the model's capabilities—with junior employees benefiting the most (+43%). Moreover, blinded evaluations `[L03]` show AI risk lists outscoring human averages 8.6 to 5.7.  
> However, the **Threats** explain why Change Management is indispensable: Dell'Acqua et al. `[L06]` call this the *Jagged Technological Frontier*—when employees use AI outside its boundary, accuracy plummets by 19 percentage points. Combined with *Automation Bias* `[L10, L11]` and the *Time-Saving Illusion* found by Becker et al. `[L09]`, rolling out AI without behavioral safeguards is actively dangerous."

---

## Slide 6: Task 3A — Starting Points of Change & Stakeholder Analysis
**Title**: Task 3A: Lauer's (2021) Change Triad & Multi-Stakeholder Position Analysis  
**Theoretical Anchor**: *Lecture 1.2.1 (Starting Points for Changes: Lauer 2021) & Syllabus 3.1 (Stakeholder Analysis)*

### On-Slide Content
* **Lauer's (2021) Three Starting Points for Change** *(Lecture 1.2.1, Slide 4)*:
  1. **Individual** (*Skills, Roles, Behavior*): Role shift from plan author to critical reviewer (*Task Stewardship* `H1`); new skill requirement in constraint verification (`H2`).
  2. **Structure** (*Strategy, Organization, Processes, Resources, Technology*): Embedding the 3-actor loop (*Agent · Python · PM*) into the 9-step project lifecycle and CCB escalation rules.
  3. **Culture** (*Symbols, Values, Basic Assumptions — Schein 2010*): Transitioning from heroic individual intuition to transparent, data-verified human-AI collaboration.
* **Stakeholder Position & Impact Matrix**:

| Stakeholder Group | Attitude & Core Interest | Specific Fears / Resistance Triggers | Change Strategy Role |
| :--- | :--- | :--- | :--- |
| **Senior Project Managers** | Skeptical / Protective of professional status | **Fear of replacement** & loss of expert authority; **Lack of trust** due to generic AI outputs `[L04]` | Empower as **Multipliers** *(Lecture 1.3.1)* & rule-setters |
| **Junior PMs & Coordinators** | Enthusiastic / High productivity gain (`+43%` `[L06]`) | **Missing domain skills** to spot subtle constraint violations (`H3`, **Automation Bias** `[L10]`) | Train critical auditing in **`KI-Lab` Sandbox** |
| **Project Team (Engineers/Devs)** | Cautious / Focused on fair workload | Fear of opaque algorithmic task assignment, work intensification, or performance tracking | Guarantee **Explainable Assignment** (`planung-aufgabe.jpg`) |
| **Executive Sponsors / Mgmt** | High driving power / ROI-focused | Unrealistic expectation of "100% instant automation"; underestimating training effort *(Thesis 2)* | Align on **Evolutionary Change** & resource budget |
| **Works Council (*Betriebsrat*) & DPO** | Regulatory gatekeeper (Veto power) | GDPR data leakage to public clouds; illicit employee surveillance | Co-sign **Local Data & Consent Protocol** |

### Speaker Notes (Speaker 2 · ~1.2 min)
> "To address Task 3 systematically, we apply Thomas Lauer's (2021) triad from Lecture 1.2.1, which states that change must simultaneously address the **Individual**, the **Structure**, and the **Corporate Culture**.  
> Because the individual is the smallest social element of the organization—and without their active participation change is impossible—we mapped our five key stakeholder groups.  
> Notice the contrast between **Senior Project Managers** and **Junior Project Managers**: Senior PMs have high informal power and tend toward skepticism and fear of status loss, whereas Junior PMs embrace the tool enthusiastically but lack the domain experience to catch subtle AI scheduling errors. Meanwhile, project team members worry about unfair black-box task allocation, executives risk underfunding the human side of change, and the German Works Council (*Betriebsrat*) watches closely for GDPR and surveillance compliance."

---

## Slide 7: Task 3B — Deep-Dive: Four Core Sources of Resistance
**Title**: Task 3B: Diagnosing the Four Psychological & Cognitive Sources of Resistance  
**Theoretical Anchor**: *Topic Proposal 2 Task 3 · Hypotheses `H1–H4` (`chancen-risiken.md`) & `[L05, L06, L09, L10]`*

### On-Slide Content
* **1. Fear of Replacement & Identity Loss (Emotional Resistance — `H1`)**
  * PMs traditionally derive pride from crafting schedules from scratch. Shifting to reviewing AI drafts (*"Task Stewardship"*, Lee et al. 2025 `[L10]`) triggers fear of obsolescence and emotional rejection *(Lecture 1.2.2)*.
* **2. Polarized Trust Crisis: Rejection vs. Blind Automation Bias (`[L05, L10, L11]`)**
  * *Under-Trust (Cynicism)*: One hallucinated resource or missed dependency causes veteran PMs to reject the entire system.
  * *Over-Trust (Complacency)*: In CHI '25 (`[L10]`), 83 of 319 knowledge workers cited trust in AI as their reason for skipping critical verification—leading directly to omitted constraints (`O6`).
* **3. Missing Skills Along the "Jagged Frontier" (`H2, H3` · `[L06]`)**
  * Employees lack mental models of *where* LLMs succeed (risk ideation) vs. *where* they fail (coupled calendar/resource math). Less experienced users achieve better drafts but overlook more model errors (`H3`).
* **4. Friction of Informal Structures & Perceived Time Loss *(Lecture 1.2.1 Slide 7 & `[L09]`)* **
  * *"On paper changes are easy; informal structures grown over time are resistant."* Learning prompt interaction and verifying diffs initially feels slower (echoing Becker et al. `[L09]`: 19% initial slowdown).

### Speaker Notes (Speaker 2 · ~1.3 min)
> "Digging deeper into Task 3, we identified four specific sources of resistance backed by both our course lectures and empirical literature:  
> First, **Fear of Replacement and Identity Crisis**: as Lee et al. (2025) show, generative AI shifts knowledge work from *authoring* to *task stewardship*. For a proud project manager, being told 'the AI writes the plan, you just check it' feels like a demotion unless we reframe their decision authority.  
> Second, a **Polarized Trust Crisis**: we either see total rejection after the AI makes its first scheduling mistake, or we see *Automation Bias*—where employees blindly accept AI suggestions without checking constraints.  
> Third, **Missing Skills along the Jagged Frontier**: verifying a complex schedule against budget reserves and resource limits (`H2`) is a completely different cognitive skill than writing a prompt.  
> Fourth, **Informal Structures and Learning Friction**: as Lecture 1.2.1 warns, informal habits grown over years resist formal paper changes, especially when initial learning slows people down."

---

## Slide 8: Task 3C — Mapping Resistance Across the Change Curve
**Title**: Task 3C: Navigating the Emotional Change Curve in Evolutionary Development  
**Theoretical Anchor**: *Lecture 2.1.3 (Slide 15: Shock → Rejection → Insight → Integration) & Lecture 2.1.2 (Behavior in Crisis)*

### On-Slide Content
* **The 4-Stage Emotional Reaction Curve** *(Lecture 2.1.3, Slide 15)*:
  ```
  Perceived Competence / Morale
    ^
    |          [2. REJECTION]                                [4. INTEGRATION]
    |             /      \                                      /
    |            /        \                                    /
    |   [1. SHOCK]         \                                  /
    |                       \         [3. INSIGHT]           /
    |                        \____________/_________________/
    +-------------------------------------------------------------------> Time
  ```
  1. **Stage 1: Shock** (*"Will PM-Agent replace my job?"*)  
     $\rightarrow$ *Symptom*: Paralysis; waiting for "100% certainty" before acting *(Lecture 2.1.2 Slide 11)*.  
     $\rightarrow$ *Intervention*: Clear executive pledge—AI has zero autonomous execution authority.
  2. **Stage 2: Rejection** (*"The AI doesn't understand our real projects! Informal workarounds are better."*)  
     $\rightarrow$ *Symptom*: Active opposition, nitpicking early LLM draft errors.  
     $\rightarrow$ *Intervention*: Showcase Python's deterministic rejection of bad AI drafts (`planung-verlauf.jpg`); recruit skeptical Senior PMs as rule-designers.
  3. **Stage 3: Insight** (*"Wait—it drafted 18 tasks and 8 risks in 3 minutes, and I caught the resource bottleneck!"*)  
     $\rightarrow$ *Symptom*: First *Trial-and-Error* experience in `KI-Lab` sandbox *(Lecture 2.1.2 Slide 10)*.  
     $\rightarrow$ *Intervention*: Safe experimentation without performance grading; peer coaching.
  4. **Stage 4: Integration** (*"AI handles the draft, Python checks the math, I lead the team."*)  
     $\rightarrow$ *Symptom*: Internalized new corporate culture & continuous Earned Value control loop.

### Speaker Notes (Speaker 2 · ~1.2 min)
> "In Lecture 2.1.3, Slide 15, we examined the four-phase curve of change processes: **Shock, Rejection, Insight, and Integration**.  
> When AI is announced, employees first experience **Shock**—fearing job loss and freezing up because, as Lecture 2.1.2 notes, humans naturally want a 100% guarantee before acting. Next comes **Rejection**, where resistance peaks and staff cling to informal legacy spreadsheets.  
> The turning point—the valley of **Insight**—cannot be reached by top-down orders. It happens through what Lecture 2.1.2 calls *Trial and Error in an intelligent culture of failure*: when a PM tests our system in the `KI-Lab` sandbox, sees Python catch the AI's scheduling error automatically, and realizes they are still the indispensable pilot in command. That insight paves the way to **Integration**. I now pass to Speaker 3 to explain our Success Factors and Step-by-Step Roadmap."

---

# PART 3 — SPEAKER 3 (10:00 – 15:00): Success Factors, Roadmap & Communication (Tasks 4 & 5a)

---

## Slide 9: Task 4A — Critical Success Factors: Bridging Hard & Soft Factors
**Title**: Task 4A: Analyzing Success Factors — Functional Side vs. Human Side  
**Theoretical Anchor**: *Lecture 1.2.2 (Stolzenberg & Heberle 2021), Lecture 1.2.3 (Hard vs. Soft Factors & Jost 2003), Lecture 1.3.1 (4 Theses) & `[L17]`*

### On-Slide Content
* **Stolzenberg & Heberle (2021): Why Technical Rollouts Fail Alone** *(Lecture 1.2.2, Slide 10)*:
  * **Functional Side (Hard Factors)**: Strategy, structures, systems, data pipelines, and `PM-Agent` software.
  * **Human Side (Soft Factors — *"Not projectable, yet decisive"*)**: Acceptance of functional content, persuasion of necessity, willingness to participate, and implementation support.
* **Four Empirical & Theoretical Pillars of Success**:
  1. **Leadership Role Models & Power Sharing** *(Jost 2003: **72% Culture Driver**; Thesis 4)*: Leaders visibly use `PM-Agent` in review meetings and share information transparently.
  2. **Self-Organization & Autonomy** *(Jost 2003: **44% Driver**; Lecture 2.1.2)*: Ensuring *Designability, Understandability, and Meaningfulness*—PMs can edit every table cell manually or via conversational diffs (`planung-gespraech.jpg`).
  3. **Transparent Communication & Coaching** *(Jost 2003: **43% Comms / 33% Feedback & Coaching**; Thesis 2)*: Dedicated budget for training, info sessions, and **Senior PM Multipliers** (*"Change Management is not for free"*).
  4. **Organizational Data Governance** *(PMI 2025 `[L17]`, $n = 2,000$)*: **45%** of organizations achieving advanced GenAI productivity gains prioritize cleaning internal project data first (vs. 29% of low-gain adopters).

### Speaker Notes (Speaker 3 · ~1.2 min)
> "Thank you, Speaker 2. For Task 4—analyzing critical success factors—we draw directly on Stolzenberg and Heberle (2021) and Jost (2003) from Lecture 1.2.  
> Stolzenberg and Heberle emphasize a crucial distinction: the **functional side** of change—our software, algorithms, and process charts—can be planned on paper. But the **human side**—acceptance, persuasion of necessity, and willingness to participate—cannot be dictated by code.  
> We therefore anchor our success factors in four empirical pillars:  
> First, **Leadership Role Modeling**: Jost (2003) shows that managers acting as role models is the number-one driver of corporate culture at **72%**, supported by Thesis 4 from Lecture 1.3.1 on sharing power and information.  
> Second, **Self-Organization (44% in Jost 2003)** and the three evolutionary principles from Lecture 2.1.2: *Designability, Understandability, and Meaningfulness*. In `PM-Agent`, the tool never locks the user in—they can modify tasks conversationally or edit the table by hand at any time.  
> Third, investing real time and money into **Internal Communication (43%), Coaching (33%), and Multipliers** (Thesis 2).  
> And fourth, **Data Governance**, backed by the 2025 PMI global survey `[L17]` of 2,000 organizations, which proved that high-performing AI adopters are 1.5 times more likely to prioritize cleaning internal project data."

---

## Slide 10: Task 4B — Quality Function Deployment (QFD): House of Quality
**Title**: Task 4B: Translating Stakeholder Fears into System Design via QFD  
**Theoretical Anchor**: *Lecture 2.2.3 (Quality Function Deployment — Yoji Akao / Benes & Groh 2017, Slides 21–26)*

### On-Slide Content
* **Applying Yoji Akao's QFD Method to Change Management**: Transforming qualitative employee requirements (*What?*) into quantitative technical & organizational specifications (*How?* & *How much?*):

| Stakeholder Requirement (*What?*) | Priority (1–10) | **How 1**: Deterministic Python `check_plan` | **How 2**: Human Approval Diff & Override | **How 3**: `KI-Lab` 25-Min Sandbox Training | **How 4**: Local Storage & Private Endpoint | **How 5**: Explainable Assignment Card | Target Value (*How much?*) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. No Fear of Job Replacement / Loss of Control** | **10** | ○ | **●● (10)** | ● (7) | | ○ (4) | **100%** decisions signed by human PM (`R7`) |
| **2. Zero Schedule / Resource Constraint Violations** | **9** | **●● (10)** | ● (7) | ● (7) | | ○ (4) | **0** unflagged errors reaching baseline (`O4`) |
| **3. Prevent Blind Trust (Automation Bias)** | **8** | ● (7) | **●● (10)** | **●● (10)** | | | **$\ge 50\%$ reduction** in unspotted AI errors (`O6`) |
| **4. Fair & Transparent Workload Distribution** | **8** | ● (7) | ○ (4) | | | **●● (10)** | **100%** tasks show skill match, buffer & backup |
| **5. Strict Data Privacy & Zero Surveillance** | **9** | | | ○ (4) | **●● (10)** | | **100%** local logs + mandatory GDPR consent |
| **Technical Importance Rating $\sum (\text{Priority} \times \text{Weight})$** | — | **242** | **305** | **249** | **122** | **156** | *Benchmark vs. MS Copilot `[L20]`*: **Superior on How 1, 2, 4, 5** |

*(Relationship Legend: `●●` Strongest = 10 · `●` Strong = 7 · `○` Fair = 4)*

### Speaker Notes (Speaker 3 · ~1.3 min)
> "To make sure our success factors are not just vague promises, we applied **Quality Function Deployment (QFD)—the House of Quality** by Yoji Akao and Benes & Groh (2017) from Lecture 2.2.3.  
> On the left (*the Whats*), we listed our stakeholders' five highest-priority demands, weighted from 1 to 10: no loss of human control, zero schedule violations, prevention of automation bias, fair workload allocation, and strict data privacy.  
> Across the top (*the Hows*), we deployed our five technical and organizational design features. Multiplying the customer priorities by the relationship weights reveals our highest-leverage change drivers: **Human Approval Diffs & Override (score 305)**, **`KI-Lab` Sandbox Training (249)**, and **Deterministic Python Verification (242)**.  
> Finally, in Step 5 of QFD—Benchmarking—our solution directly outperforms commercial off-the-shelf tools like Microsoft Copilot `[L20]` on deterministic constraint checking and on-premise privacy."

---

## Slide 11: Task 5 Overview — Map of Change & Action Plan Table
**Title**: Task 5 Overview: 5-Step Map of Change & Kemnitz Transformation Model  
**Theoretical Anchor**: *Lecture 1.3.2 (Map of Change Steps 1–5) & Lecture 1.3.3 (Kemnitz 2016 5 Modules)*

### On-Slide Content
* **Concretizing the Vision via the Map of Change** *(Lecture 1.3.2, Slides 9–14)*:
  * **Vision**: *Human-Centered, Evidence-Based AI Project Management*
  * **4 Dimensions $\times$ 3 Milestones (`M1: Month 1 Foundation` $\rightarrow$ `M2: Month 2–3 Sandbox & Pilot` $\rightarrow$ `M3: Month 4 Institutionalization`)** mapped to **Kemnitz's (2016) 5 Modules** (*Planning · Organization · HR Allocation · Leadership · Control*).
* **Step 5: Transfer into Action Plan Table** *(Lecture 1.3.2, Slide 14 exact format)*:

| Core Topic (Dimension & Kemnitz Module) | Exact Goal | Priority | Target End Date | Est. Effort | Interdependencies | Responsible Owner |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **1. Data & Tech Governance**<br>*(Planning & Org Module)* | Standardize PM templates `[L17]`; deploy local `PM-Agent` on institutional API with GDPR consent | **P1 (High)** | End of Month 1 (`M1`) | 40 h | Foundation for all topics | IT Lead & Data Protection Officer |
| **2. Vision & Multipliers**<br>*(Leadership Module)* | Align Works Council (*Betriebsrat*); onboard 4 Senior PMs as Change Multipliers *(Thesis 2)* | **P1 (High)** | End of Month 1 (`M1`) | 25 h | Parallel to Topic 1 | Executive Sponsor & PMO Lead |
| **3. `KI-Lab` Literacy Training**<br>*(HR Allocation Module)* | All PMs complete 25+25 min manual vs. AI sandbox & Walt Disney critique workshop | **P1 (High)** | End of Month 2 (`M2`) | 60 h | Requires Topics 1 & 2 | HR Development & Multipliers |
| **4. Guided Pilot Rollout**<br>*(Organization & Leadership)* | Run 3 real projects through `PM-Agent` (Planning $\rightarrow$ Execution $\rightarrow$ Control) with weekly coaching | **P2 (Med)** | End of Month 3 (`M2`) | 80 h | Requires Topic 3 | Pilot Project Managers |
| **5. Audit & Feedback Loop**<br>*(Control Module)* | Evaluate `O1–O9` metrics (esp. `O6` Automation Bias) & EVA (`SPI/CPI`); update rules & prompts | **P2 (Med)** | End of Month 4 (`M3`) | 30 h | Requires Topic 4 | PMO Quality Auditor |

### Speaker Notes (Speaker 3 · ~1.3 min)
> "Now let's examine Task 5: our step-by-step change strategy. To structure the implementation scientifically, we combined the **5-Step Map of Change** from Lecture 1.3.2 with **Kemnitz's (2016) 5-Module Transformation Model** from Lecture 1.3.3 (*Planning, Organization, HR Allocation, Leadership, and Control*).  
> First, we determined our dimensions, allocated sub-topics, aggregated them chronologically into five core issues, and set three milestones (`M1` to `M3`) converging toward our Vision.  
> Then, following Step 5 of the Map of Change on Slide 14 of Lecture 1.3, we transferred the core topics into this **Action Plan Table**—specifying the exact goal, priority, target end date, estimated effort in hours, interdependencies, and responsible owner for each work stream."

---

## Slide 12: Task 5A — Communication Plan: From Fear to Task Stewardship
**Title**: Task 5A: Multi-Channel Communication Plan Along Kotter's 8 Steps  
**Theoretical Anchor**: *Topic Proposal 2 Task 5a · Kotter (2006) "Our Iceberg Is Melting" · Lecture 1.3.1 (Theses 1, 2, 4)*

### On-Slide Content
* **Core Change Narrative (Justifying the Change)**:
  * **Why Change Now (Kotter Step 1 — Sense of Urgency)**: Rising project complexity and administrative overload leave PMs with no time for leadership and stakeholder management.
  * **The Promise (Kotter Step 3 — Change Vision)**: *"The AI Agent Proposes. Python Verifies. The Project Manager Decides."* AI removes tedious draft math; human authority is **elevated, not replaced**.
* **Phase-by-Phase Communication Matrix**:

| Change Phase (Kotter Steps) | Target Audience | Key Message & Justification | Format & Channel | Messenger (Jost 2003: 72% Role Model) |
| :--- | :--- | :--- | :--- | :--- |
| **Phase 1: Unfreeze**<br>*(Steps 1–3: Urgency, Guiding Team, Vision)* | All PMs, Engineers, Works Council | Transparency on AI capabilities & limits (*Jagged Frontier* `[L06]`); formal guarantee of **no job cuts & no performance surveillance** | Townhall + Co-signed Works Council Charter | Executive Sponsor & Works Council Chair |
| **Phase 2: Move**<br>*(Steps 4–6: Buy-in, Empower, Short-Term Wins)* | Senior & Junior PMs | Showcase **Short-Term Win**: real 4-round schedule convergence in 184s (`planung-verlauf.jpg`); show how Python blocks bad AI drafts | Live Demo Sessions + Peer Multiplier Workshops *(Thesis 2)* | Senior PM Multipliers (Peer-to-Peer) |
| **Phase 3: Refreeze**<br>*(Steps 7–8: Don't Let Up, New Culture)* | Entire Organization | Celebrate human catches of AI errors (*Intelligent Culture of Failure*, Lecture 2.1.2); share time-saved & EVA stability metrics | Monthly PMO Retrospective & Intranet Digest | PMO Lead & Pilot Project Teams |

* **Visual**: [`planung-gespraech.jpg`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/planung-gespraech.jpg) (Conversational plan adjustment showing transparent roles: *Agent · Python · Du/You*)

### Speaker Notes (Speaker 3 · ~1.2 min)
> "Focusing on the first pillar of our strategy—the **Communication Plan**—we align our messaging with John Kotter's 8-Step model from our course reading *Our Iceberg Is Melting* and Theses 2 and 4 from Lecture 1.3.1.  
> How do we explain and justify the change? In Phase 1, we create urgency not by threatening employees, but by addressing their daily pain point: administrative scheduling overload. Alongside the Works Council, leadership issues a binding charter guaranteeing zero job cuts and zero performance surveillance.  
> In Phase 2, instead of top-down propaganda, we use **Senior PM Multipliers** (Thesis 2) to demonstrate tangible **Short-Term Wins** (Kotter Step 6)—such as our 184-second schedule convergence run. Look at the screenshot on the bottom right (`planung-gespraech.jpg`): the user interface itself communicates the power balance by visually separating the three roles—*Agent*, *Python*, and *You*—and requiring an explicit click on *'Übernehmen' (Adopt)* before any change takes effect. Now I hand over to Speaker 4 for Training, Ethics, and Evaluation."

---

# PART 4 — SPEAKER 4 (15:00 – 20:00): Training, Ethics, Evaluation & Conclusion (Tasks 5b–5d)

---

## Slide 13: Task 5B — Training Concept: Building AI Literacy via `KI-Lab`
**Title**: Task 5B: Three-Stage AI Literacy Training in an Intelligent Learning Culture  
**Theoretical Anchor**: *Lecture 2.1.2 (Bünnagel 2013 Self-Organized Learning & Trial-and-Error) & Lecture 2.2.2 (Walt Disney Method)*

### On-Slide Content
* **Why Standard Software Training Fails**: Parasuraman & Manzey (2010) `[L11]` prove that basic tool instruction does **not** prevent Automation Bias. Employees need active **Trial-and-Error in an Intelligent Culture of Failure** *(Bünnagel 2013, Lecture 2.1.2 Slide 10)*.
* **Our Solution — The 3-Stage `KI-Lab` Training Program** ([`04-Prototyp/ki_lab`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/ki_lab/README.md)):
  1. **Stage 1: Cognitive Boundary Briefing (2 Hours)**
     * Teach the *Jagged Technological Frontier* `[L06]` & Left/Right Brain roles: when to trust the LLM (divergent risk brainstorming) vs. when to distrust it (coupled calendar/resource constraints `[L05]`).
  2. **Stage 2: Controlled Sandbox Simulation in `KI-Lab` (2 × 25 Minutes)**
     * Every PM solves two matched project planning & change-request cases (Case A & Case B, 25 min each): **one manually, one assisted by the institutional LLM (`gpt-6-sol`)**.
     * **Applying the Walt Disney Method** *(Lecture 2.2.2, Slide 15)* during AI prompting:
       * **Dreamer**: Use AI to brainstorm wide-ranging risks and alternative schedules.
       * **Realist**: Translate the draft into concrete resource calendars and reserve budgets.
       * **Critic**: Actively hunt for constraint violations, omitted tests, or unapproved reserve spending (`severe_errors` in [`baseline.md`](file:///D:/claude/KI-gestuetztes-Projektmanagement/02-Recherche/baseline.md)).
  3. **Stage 3: Individual Calibration & Coaching (1 Hour)**
     * Compare the trainee's self-reported time perception (`time_spent`) against actual stopwatch delta (`O1`) and review any unspotted AI draft errors (`O6`) using the 100-point rubric ([`bewertungsrubrik.md`](file:///D:/claude/KI-gestuetztes-Projektmanagement/03-Experiment/bewertungsrubrik.md)).

### Speaker Notes (Speaker 4 · ~1.3 min)
> "Thank you, Speaker 3. Moving to Task 5b—our **Training Concept for Building AI Literacy**—research by Parasuraman and Manzey `[L11]` warns us that conventional slide-based training does not reduce Automation Bias. Instead, we apply Bünnagel's (2013) concept from Lecture 2.1.2: **self-organized learning through trial and error in an intelligent culture of failure**.  
> To operationalize this, we built **KI-Lab**—a dedicated training and experimentation server embedded directly into our platform.  
> In Stage 1, trainees learn where the *Jagged Frontier* lies.  
> In Stage 2, every project manager enters the `KI-Lab` sandbox for two 25-minute rounds on realistic scheduling and change-control cases—one round without AI, and one round with our university LLM endpoint. During the AI round, we train them to apply the **Walt Disney Method from Lecture 2.2.2**: using the AI first as the *Dreamer* to generate risks, then stepping into the *Realist* role to align calendars, and finally acting as the *Critic* to catch deliberate constraint traps—such as double-booked engineers or unapproved budget overruns.  
> In Stage 3, trainees receive a private calibration debrief comparing their perceived speed against actual metrics, turning mistakes in the sandbox into lasting AI literacy."

---

## Slide 14: Task 5C — Ethical and Legal Considerations
**Title**: Task 5C: Ethical & Legal Governance — GDPR, EU AI Act & Algorithmic Fairness  
**Theoretical Anchor**: *Topic Proposal 2 Task 5c · Lecture 1.2.3 (Slide 18: Ethics & Morale in DACH) · EU AI Act Art. 14 `[L18]` & `[L14]`*

### On-Slide Content
* **1. Data Privacy & Sovereignty (GDPR / DSGVO Compliance)**:
  * **Strict Local Isolation**: Team profiles (`data/`), audit logs (`logs/`), and `KI-Lab` sessions remain strictly on local/internal storage (excluded via `.gitignore`).
  * **Institutional LLM Endpoint**: All prompts route exclusively through the university/enterprise endpoint (`OPENAI_BASE_URL`), preventing commercial cloud training on internal data.
  * **Mandatory Informed Consent**: Before any API call executes, the UI enforces an explicit consent confirmation naming the exact processing service ([`teilnahmeinformation.md`](file:///D:/claude/KI-gestuetztes-Projektmanagement/03-Experiment/teilnahmeinformation.md)).
* **2. EU AI Act Article 14 ("Human Oversight") `[L18]` & Legal Safeguards `[L14]`**:
  * Art. 14(4)(b) & (d) require technical measures to counter **Automation Bias** and allow humans to **override or disregard** AI outputs at any time.
  * `PM-Agent` enforces clear responsibility boundaries (`Criterion R7`): the AI cannot approve budget reserves or skip mandatory tests; it must flag escalations for the human Sponsor.
* **3. Algorithmic Fairness, Transparency & Anti-Surveillance**:
  * **Explainable Task Assignment** ([`planung-aufgabe.jpg`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/planung-aufgabe.jpg)): Every assignment displays the Agent's rationale alongside Python-verified skill levels, buffer days, dependencies, and alternative team members—preventing biased or opaque workload dumping.
  * **No Employee Surveillance**: `KI-Lab` scores and token logs are never used for HR performance appraisals (Works Council compliance).
* **Visual**: [`planung-aufgabe.jpg`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/planung-aufgabe.jpg) (Transparent task assignment card showing *"Why this person, and what depends on it?"*)

### Speaker Notes (Speaker 4 · ~1.3 min)
> "Slide 14 covers Task 5c: **Ethical and Legal Considerations**, which Lecture 1.2.3 highlights as increasingly vital for company success and survivability in DACH countries.  
> First, under **GDPR Data Privacy**, our system enforces privacy-by-design: sensitive team profiles and logs stay local, API calls route exclusively through our institutional endpoint rather than public consumer clouds, and the software blocks any AI call until explicit informed consent is confirmed.  
> Second, we align with **Article 14 of the EU AI Act on Human Oversight** `[L18]` and legal scholarship by Laux and Ruschemeier (2025) `[L14]`. Both emphasize that nominal human oversight fails without interface safeguards against automation bias. In our system, the AI is legally and technically prevented from making autonomous governance decisions—such as spending contingency reserves without Sponsor escalation (`R7`).  
> Third, regarding **Fairness**, look at the screenshot from `PM-Agent` (`planung-aufgabe.jpg`): for every single task, the system transparently answers *'Why this person?'* by displaying verified skill levels, exact buffer days, and alternative colleagues who could take over. This prevents opaque algorithmic bias and ensures fair, auditable workload distribution."

---

## Slide 15: Task 5D — Evaluation and Feedback Loops
**Title**: Task 5D: Dual-Loop Process Evaluation & Kemnitz Control Module  
**Theoretical Anchor**: *Syllabus 2.3 (Process Evaluation) · Lecture 1.3.3 (Slide 21: Kemnitz Control Module) · Metrics `O1–O9`*

### On-Slide Content
* **Kemnitz (2016) Control Module Logic** *(Lecture 1.3.3, Slide 21)*:  
  `Registration of Achieved Results` $\rightarrow$ `Target / Actual Comparison` $\rightarrow$ `Examination of Deviations` $\rightarrow$ `Corrective Measures or Fundamental Plan Revision (Audit)`.
* **Loop 1: Quantitative Change & AI Literacy Audit (`KI-Lab` Metrics `O1–O9`, [`analysis.py`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/ki_lab/analysis.py))**:

| Metric ID | Measured Dimension | Operationalization in `KI-Lab` / Audit | Target / Action Trigger |
| :--- | :--- | :--- | :--- |
| **`O1` & `O7`** | **Real vs. Perceived Time** | Stopwatch `time_delta_ai_minus_manual` vs. self-report `time_spent` (`[L09]`) | Detect & coach workflow friction early |
| **`O2` & `O3`** | **Plan & Risk Quality** | 100-pt blinded rubric: Dependencies (20), Resources (15), Milestones (15), Risks (50) | Maintain inter-rater reliability (`O9`) & quality $\uparrow$ |
| **`O4` & `O5`** | **Severe Constraint Errors** | Count of violated predecessors, double-booked staff, or skipped tests (`severe_errors`) | **Target = 0** in approved project baselines |
| **`O6`** | **Automation Bias Rate** | Errors present in `first_ai_draft` that survive into the human's `final` submission (`[L10]`) | If `O6 > 10%`, trigger targeted *Critic* re-training |

* **Loop 2: Operational Project Control & Re-Planning Loop (`PM-Agent`)**:
  * Continuous **Earned Value Analysis (0/100 method: `SPI` & `CPI`)** and automated schedule forecasting (*Prognose*).
  * When delays threaten the deadline, one click on *"Rest mit dem Agenten umplanen"* feeds deviations back into the planning module, closing the loop into **Lessons Learned**.
* **Visuals**: [`kontrolle.jpg`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/kontrolle.jpg) & [`kontrolle-earned-value.jpg`](file:///D:/claude/KI-gestuetztes-Projektmanagement/04-Prototyp/pm_agent/assets/screenshots/kontrolle-earned-value.jpg)

### Speaker Notes (Speaker 4 · ~1.3 min)
> "How do we know if our change strategy actually works? In Lecture 1.3.3, Kemnitz defines the **Control Module** as the logical completion of the management process—comparing target versus actual data, examining deviations, and initiating corrective plan revisions or audits.  
> We operationalize this through two continuous feedback loops:  
> **Loop 1 is our Change Adoption and Literacy Audit** using metrics `O1` through `O9` in `KI-Lab`. Instead of relying on subjective employee surveys, we measure real stopwatch time deltas (`O1`), 100-point blinded quality scores (`O2, O3`), and most importantly, **Metric `O6`—the Automation Bias Rate**: how often an error in the initial AI draft survives unspotted into the human's final submission. If `O6` rises, we immediately adjust our training and UI warnings.  
> **Loop 2 is our daily Operational Control Loop** inside `PM-Agent`, shown in the two screenshots on the right (`kontrolle.jpg` and `kontrolle-earned-value.jpg`). As actual hours are logged, Python calculates Earned Value metrics (`SPI` and `CPI`) and forecasts deadline deviations. With a single click, the PM launches a targeted re-planning loop with the Agent and captures lessons learned at project closure."

---

## Slide 16: Conclusion, Summary & Academic References
**Title**: Conclusion & Scientific Reference Register  
**Theoretical Anchor**: *Synthesis of Change Management Theory & Empirical AI Research*

### On-Slide Content
* **Four Key Takeaways of Our Change Strategy**:
  1. **Evolution over Revolution** *(Lecture 2.1)*: Build on proven PM methods (CPM, EVA, CCB) by pairing **Right-Brain LLM Ideation** with **Left-Brain Deterministic Python Verification** *(Lecture 2.2)*.
  2. **Manage the Human Side & Culture** *(Lecture 1.2)*: Overcome fear of replacement and automation bias through role-model leadership (**72% driver**, Jost 2003), QFD-driven system design, and transparent diff approvals.
  3. **Institutionalize an Intelligent Learning Culture** *(Lecture 2.1.2)*: Use **`KI-Lab`** and the **Walt Disney Method** for safe trial-and-error literacy building before live deployment.
  4. **Close the Control Loop** *(Lecture 1.3.3)*: Govern via GDPR-compliant local architecture, EU AI Act Art. 14 oversight, and quantitative metrics (`O1–O9`, `SPI/CPI`).
* **Core References**:
  * **Change Management Course Literature**: Bünnagel (2013); Benes & Groh (2017); Chies (2016); Jost (2003); Kemnitz (2016); Kotter & Rathgeber (2006); Lauer (2021); Schein (2010); Stolzenberg & Heberle (2021); Wien & Franzke (2014).
  * **Empirical & Regulatory PM Sources (`02-Recherche/literaturregister.md`)**:
    * `[L01]` Kelley & Walker (1959) *Critical-Path Planning* · `[L02]` Barcaui & Monat (2023) *GenAI vs. PMs* · `[L03]` Nyqvist et al. (2024) *ChatGPT in Risk Management* · `[L05]` Jain & Wetter (2025) *R-ConstraintBench* · `[L06]` Dell'Acqua et al. (2023) *Jagged Technological Frontier (HBS)* · `[L07]` Noy & Zhang (2023) *MIT GenAI Productivity* · `[L09]` Becker et al. (2025) *Developer Productivity RCT* · `[L10]` Lee et al. (2025) *GenAI & Critical Thinking (CHI '25)* · `[L11]` Parasuraman & Manzey (2010) *Automation Bias* · `[L14]` Laux & Ruschemeier (2025) *Automation Bias in the AI Act* · `[L15]` Watt (2014) *Project Management* · `[L16]` NASA (2020) *Schedule Management Handbook* · `[L17]` PMI (2025) *Enabling PM Transformation with GenAI* · `[L18]` EU (2024) *Regulation 2024/1689 (EU AI Act) Art. 14* · `[L19, L20]` Microsoft (2026) *Copilot for Project Responsible AI FAQ*.

### Speaker Notes (Speaker 4 · ~1.1 min)
> "To conclude: integrating AI into the workplace is not a software installation—it is a socio-technical change process.  
> First, by choosing an **evolutionary approach** that pairs Right-Brain LLM ideation with Left-Brain deterministic Python verification, we prevent technical chaos.  
> Second, by addressing Lauer's triad and translating stakeholder fears into system guarantees via the **QFD House of Quality**, we win human acceptance.  
> Third, by turning our **`KI-Lab` sandbox** into a safe trial-and-error training ground using the Walt Disney Method, we build real AI literacy against Automation Bias.  
> And fourth, by anchoring governance in GDPR, EU AI Act Article 14, and Kemnitz's Control Module metrics `O1` through `O9`, we ensure that the project manager always stays in command: *The AI Agent Proposes. Python Verifies. The Project Manager Decides.*  
> Thank you very much for your attention—we look forward to your questions and discussion!"
