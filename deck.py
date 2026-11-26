"""Single content source for the slides and the handout.

Edit text here, then run `python build_pptx.py` and `python build_handout.py`.
Numbers come from the IPM repository (origin/main) and the course lectures;
see REFERENCES. Speaker notes target ~150 words per slide (5 min per speaker).
"""

TEAM = ["Minglu Li", "Fuqiang Zhang", "Zhaoze Yu", "Jie Pan"]  # speaker 1-4 in this order

# Highlight markup for slide text: {!problem} red, {+solution} green, {?open question} blue.
# bar = the one-line takeaway under each title: ("P"|"S"|"Q", text).

STAR = "* preprint or only the abstract was checked"

SLIDES = [
    # ---------------------------------------------------------------- Speaker 1
    dict(
        kind="title", speaker=1,
        title="AI in Project Management: A Change Strategy",
        subtitle="Rolling out a human-in-the-loop planning agent in a mid-sized engineering company",
        meta="Topic Proposal 2 · Change Management WS 2026/27 · HSBI · 3 December 2026",
        motto="The agent proposes. Python verifies. The project manager decides.",
        question="How can a company introduce an AI planning agent so that people use it, trust it to the right degree and stay in control?",
        method="Case study (fictional company, real prototype) · course frameworks · literature register · own test runs",
        notes=(
            "Good afternoon. We chose Topic Proposal 2: designing a change strategy for AI in the workplace. "
            "Our example is a fictional mid-sized engineering company with about fifty people working in projects. "
            "It wants to introduce an AI planning assistant for its project managers. "
            "The tool is real: we built it this semester in the IPM module, so the run data you will see "
            "come from our own prototype, not from a vendor brochure. "
            "Our question is simple: how can the company introduce such a tool so that people actually use it, "
            "trust it to the right degree, and stay in control of their projects? "
            "The motto on this slide is the design principle of the tool and also the core message of our change strategy. "
            "We will go in four parts: first the current process and the AI use case, then SWOT and resistance, "
            "then success factors and the roadmap, and finally training, ethics and evaluation."
        ),
    ),
    dict(
        kind="need", speaker=1,
        title="Why change, and why evolutionary",
        bar=[("P", "Replanning takes days; autonomous AI is unsafe"),
             ("S", "Evolution: AI as one checked step, roles stay")],
        need_head="Demand for change (analysis scheme, lecture 2.1.3)",
        need=[
            ("Governance & compliance", "GDPR, works council co-determination, AI transparency"),
            ("Strategy & risk", "Many parallel projects; {!deadlines slip, risks are found late}"),
            ("Performance", "Replanning after a change request takes {!days, not minutes}"),
            ("People & organisation", "PMs spend {!hours on arithmetic}; juniors lack planning experience"),
        ],
        chosen=("Evolution (chosen)",
                "Keep critical-path planning, the change board and the PM role. {+Add AI as one step inside the existing process.}"),
        rejected=("Revolution (rejected)",
                  "Let an autonomous AI plan the projects. {!Fails outside its 'jagged frontier' and on combined constraints.}"),
        sources="Kemnitz 2016; Dell'Acqua et al. 2023; Jain & Wetter 2025*",
        notes=(
            "Why should the company change at all? We used the analysis scheme from lecture 2.1.3 with its four design fields. "
            "In governance, an AI tool that processes staff data touches GDPR and the works council. "
            "In strategy and risk, the company runs many projects in parallel, deadlines slip and risks show up late. "
            "In performance, a single change request means recalculating the schedule by hand, which takes days. "
            "And for people, experienced PMs spend their time on arithmetic, while juniors lack experience. "
            "These pain points are assumptions of our case, but they match the standard process descriptions. "
            "The second decision is how to change. We choose evolution, not revolution. "
            "We keep the proven methods and roles and add AI as one step. "
            "A revolution, letting an AI plan on its own, is not credible: research shows that people with AI make more mistakes "
            "on tasks outside the model's abilities, and language models break rules when several constraints combine."
        ),
    ),
    dict(
        kind="flow", speaker=1,
        title="Today: four manual planning steps",
        bar=[("P", "Every change means replanning by hand"),
             ("S", "AI drafts in each step; people decide")],
        steps=[
            ("Schedule & dependencies", "PM links work packages in a network and computes the critical path",
             "Recomputed by hand after every change", "Draft work breakdown and sequence"),
            ("Resources", "Assign people, level their hours, avoid double booking",
             "Absences and skills tracked in spreadsheets", "Propose assignments by skill and hours"),
            ("Risks", "Brainstorming and checklists, probability times impact",
             "Quality depends on who is in the room", "Draft a broader risk list"),
            ("Change control", "Assess time, cost and scope; change board or sponsor decides",
             "Impact analysis too slow for weekly decisions", "Simulate what-if options"),
        ],
        sources="Kelley & Walker 1959; Watt 2014, ch. 10, 11, 16, 17; NASA 2020",
        notes=(
            "This is the current process, taken from standard project management sources. "
            "Step one: the PM links work packages in a network and computes the critical path. That method dates back to 1959. "
            "Step two: resources. People are assigned, their hours are levelled and double bookings are removed. "
            "Step three: risks, usually from brainstorming and checklists. "
            "Step four: change control. Every change request is assessed for time, cost and scope, and a change board or the sponsor decides. "
            "The pain points in red are what we assume for our company: every change means recalculating by hand, "
            "absences and skills live in spreadsheets, and the risk list depends on who attends the meeting. "
            "The green lines show where AI can help: drafting the breakdown, proposing assignments, widening the risk list, "
            "and quickly simulating what-if options. "
            "Notice what is not on this list: the decision itself. That stays with people."
        ),
    ),
    dict(
        kind="tobe", speaker=1,
        title="To-be: agent proposes, Python verifies, PM decides",
        bar=[("P", "LLMs break rules on dates and capacity"),
             ("S", "Python checks every draft; the PM decides")],
        roles=[
            ("Agent drafts", "Right hemisphere: divergent, creative drafting"),
            ("Python checks", "Left hemisphere: rules, dates; {!errors go back}"),
            ("PM decides", "Adopts or rejects a computed diff"),
        ],
        table_head=["Round", "Agent", "Python check"],
        table=[
            ["1", "First draft: 17 tasks, 220 h", "Ends {!8 working days after deadline}"],
            ["2", "Tasks re-cut and reassigned: 18 tasks, 214 h", "Still {!2 working days late}"],
            ["3", "One dependency changed", "{+0 errors, 0 warnings}"],
            ["4", "Risks added, plan submitted", "Accepted: {+3 working days buffer}"],
        ],
        caption="One real run on 11 Nov 2026: 4 rounds, 184 s, model claude-opus-5-5. Project and team are fictional.",
        image="assets/pm-gantt.png",
        image_caption="The accepted plan: ends 15 Dec, deadline line on the right, critical path below. Screenshot of our prototype; UI text translated from German.",
        sources="Own prototype PM-Agent (IPM module); lecture 2.2.1",
        notes=(
            "Here is the target process. We map it to the two brain hemispheres from lecture 2.2.1. "
            "The language model plays the right hemisphere: it drafts, associates and explores options. "
            "Python plays the left hemisphere: it computes dates, the critical path and workloads, and checks the rules. "
            "Language models are unreliable at exactly this arithmetic, so in our tool the model never computes a date. "
            "The project manager makes the final decision, looking at a difference between the old and new plan that Python computed. "
            "The table is one real run of our prototype, and on the right you see the plan it produced. The first draft ended eight working days after the deadline. "
            "Python sent it back with the reason, the agent re-cut and reassigned tasks, and after four rounds and about three minutes "
            "the plan had three days of buffer and no warnings. "
            "This is one run with a fictional project, not a statistic. But it shows the principle that our whole change strategy relies on."
        ),
    ),
    # ---------------------------------------------------------------- Speaker 2
    dict(
        kind="swot", speaker=2,
        title="SWOT: introducing the planning agent",
        bar=[("P", "Outside its frontier, AI lowers accuracy"),
             ("S", "Use AI only with rule checks and trained critics")],
        S=["{+Python rejects hard errors} before a person sees the plan",
           "The PM sees a computed diff and {+keeps the final decision}",
           "Data stored locally; prompts with team data go only to the institution's own endpoint"],
        W=["Combined constraints still break LLM schedules: score (WAUC) up to 0.97 drops to {!0.18–0.92} [Jain & Wetter 2025*]",
           "Our own test: absence replanned in {!only 2 of 3 runs}, with no buffer and weaker skill fit; run 3 ended {!4 days late}",
           "AI countermeasures are generic and less practical [Nyqvist et al. 2024]"],
        O=["Inside the frontier: {+25 % faster, over 40 % higher quality} [Dell'Acqua et al. 2023]",
           "Weaker performers gain most: {++43 % vs +17 %} [Dell'Acqua et al. 2023]",
           "AI risk lists scored {+8.6 vs 5.7} for experts [Nyqvist et al. 2024]"],
        T=["Outside the frontier: {!60–70 % correct with AI vs 84.5 % without} [Dell'Acqua et al. 2023]",
           "Automation bias: {!more trust, less critical checking} [Lee et al. 2025]",
           "Time illusion: {!felt 20 % faster, measured 19 % slower} [Becker et al. 2025*]"],
        sources=STAR + ". Own test: 3 runs with gpt-6-sol, 23 Nov 2026.",
        notes=(
            "Our SWOT focuses on the AI implementation. Every point has a source. "
            "Strengths are in the design: hard errors never reach a person, the manager decides on a computed diff, and team data is stored locally and sent only to the institution's endpoint. "
            "Weaknesses: language models still break rules when constraints combine. In a 2025 benchmark, the scheduling score dropped from up to 0.97 to as low as 0.18. "
            "We saw this in our own tool: when one team member was absent, the agent redistributed work in only two of three runs, "
            "and even then without buffer and with a weaker skill fit. "
            "Opportunities: in the Harvard and BCG field experiment, consultants with AI were 25 percent faster with over 40 percent better quality, "
            "and the weaker half gained most. In a blind test, AI risk lists beat experts. "
            "Threats: the same experiment found that on a task outside the model's abilities, people with AI were right less often than people without. "
            "People who trust AI check less, and developers felt faster while they were measurably slower. "
            "So the opportunities are real, but only if people keep checking."
        ),
    ),
    dict(
        kind="stakeholders", speaker=2,
        title="Stakeholders: power and interest",
        bar=[("P", "Senior PMs, works council and DPO can block it"),
             ("S", "Involve them first: rules, works agreement, DPIA")],
        quadrants=[
            ("Manage closely", "high power · high interest", [
                ("Senior PMs", "{!fear losing their status as experts}"),
                ("Works council", "{!no monitoring of employees}"),
                ("Data protection officer", "{!personal data leaving the company}"),
            ]),
            ("Keep satisfied", "high power · lower interest", [
                ("Executive sponsor", "expects one-click automation, {!underestimates training}"),
                ("IT security", "API keys, endpoint, logs"),
            ]),
            ("Keep informed", "lower power · high interest", [
                ("Junior PMs", "eager; gain most, {!need practice spotting AI errors}"),
                ("Team members", "fair assignment, no surveillance"),
            ]),
            ("Monitor", "lower power · lower interest", [
                ("Customers", "reliable delivery dates"),
            ]),
        ],
        sources="Power/interest grid; positions and concerns are assumptions of our case",
        notes=(
            "Who is affected, and how much influence do they have? We placed the stakeholders on a power and interest grid. "
            "Top left are the groups we must manage closely. Senior project managers have the most influence on whether colleagues use the tool, "
            "and they are most likely to see it as a threat to their expertise. "
            "The works council co-determines technical systems that are suitable for monitoring employees. Our tool processes skills and workload per person, "
            "so without the works council there is no rollout. "
            "The data protection officer cares about personal data, because team names, skills and absences go into the prompts. "
            "The sponsor has power but less day-to-day interest, and often expects automation at the push of a button. "
            "Junior PMs are keen. Research suggests weaker performers gain most from AI; we assume they also need the most practice in spotting its errors. "
            "Team members care about fair assignment and about not being watched. "
            "Customers only see the result: reliable dates."
        ),
    ),
    dict(
        kind="resist", speaker=2,
        title="Sources of resistance",
        bar=[("P", "Fear, distrust, over-trust, skills gap, no time"),
             ("S", "Answer each with a role, rule, training or budget")],
        head=["Source", "Starting point (Lauer 2021)", "Evidence", "Our response"],
        widths=[2.2, 2.3, 3.9, 3.7],
        rows=[
            ["Fear of replacement", "Individual: roles", "Work shifts from doing to checking AI output (survey) [Lee et al. 2025]",
             "Senior PMs define the check rules; the decision stays with the PM"],
            ["Lack of trust", "Culture", "AI countermeasures less specific than experts' [Nyqvist et al. 2024]",
             "Every number is computed by Python and shown as a diff"],
            ["Over-trust", "Individual: behaviour", "More trust, less checking [Lee et al. 2025; Parasuraman & Manzey 2010*]",
             "Warnings stay visible; critic training in KI-Lab"],
            ["Missing skills", "Individual: skills", "Checking rules becomes the core skill (our hypothesis)",
             "Three-stage training concept (slide 13)"],
            ["\"No time for this\"", "Structure: resources", "Change is not free: it needs time and money (Thesis 2)",
             "Training hours budgeted; pilot before rollout"],
        ],
        sources=STAR + ". Stolzenberg & Heberle 2021 (Thesis 2).",
        notes=(
            "Where does resistance come from? We sorted it by Lauer's three starting points: individual, structure and culture. "
            "Fear of replacement is about roles. A survey of knowledge workers describes a shift from doing the work to checking and integrating AI output. "
            "Our response is to give senior PMs a new role: they define the rules the Python check enforces. "
            "Lack of trust is cultural. Experts rightly notice that AI countermeasures are generic, "
            "so we never ask people to trust the model's numbers; every number comes from Python. "
            "The opposite problem is over-trust: the more people trust AI, the less they check. So warnings stay on screen until someone confirms them. "
            "Missing skills: checking dependencies and capacity becomes the core skill, which is the focus of our training. "
            "And finally the structural objection, 'we have no time'. Thesis 2 from the lecture says it clearly: change is not free. "
            "So the time for training is planned into the budget."
        ),
    ),
    dict(
        kind="curve", speaker=2,
        title="Along the change curve",
        bar=[("P", "Morale drops right after the announcement"),
             ("S", "One leadership action per phase")],
        phases=[
            ("Shock", "\"The AI will plan instead of me.\"", "Explain why; show what stays the same"),
            ("Rejection", "\"It gets our projects wrong.\"", "Let critics test it in KI-Lab; turn objections into check rules"),
            ("Insight", "\"It saves me the arithmetic.\"", "Pilot projects, peer coaching, share first wins"),
            ("Integration", "\"Agent drafts first, I decide last.\"", "Embed in process and templates; keep measuring"),
        ],
        sources="Change curve, lecture 2.1.3; Bünnagel 2013 (culture of error)",
        notes=(
            "Resistance changes over time. The lecture shows the emotional curve: shock, rejection, insight and integration. "
            "For each phase we planned what leaders do. "
            "In shock, people hear 'the AI will plan instead of me'. Leaders explain why the company changes and, just as important, what stays the same. "
            "In rejection, people say 'it gets our projects wrong', and sometimes they are right. "
            "So we invite the critics into KI-Lab and turn their objections into new rules for the Python check. "
            "This follows Bünnagel's idea of a culture of error: mistakes are allowed and used for learning. "
            "Insight comes from pilot projects, when people notice they no longer do the arithmetic themselves. "
            "In integration, the agent is part of the templates and the normal process, and we keep measuring. "
            "That brings me to my colleague, who explains what makes this work."
        ),
    ),
    # ---------------------------------------------------------------- Speaker 3
    dict(
        kind="success", speaker=3,
        title="Success factors",
        bar=[("P", "The human side cannot be programmed"),
             ("S", "Role models, open communication, clean data")],
        functional=("Functional side", ["Tool, data and own AI endpoint", "Integration into planning and change control", "Planning, implementation, evaluation"]),
        human=("Human side", ["Acceptance of the content", "Conviction that the change is necessary", "Willingness to take part", "Support during implementation"]),
        stats=[
            ("72 %", "Managers as role models", "Senior PMs use the agent in their own reviews"),
            ("44 %", "Self-organisation", "Teams decide when to ask the agent"),
            ("43 %", "Internal communication", "Open about limits and data flows"),
            ("33 %", "Feedback & coaching", "KI-Lab debriefs, not appraisals"),
        ],
        pmi="{+45 % vs 29 %}: organisations with advanced AI gains prioritise {+cleaning their project data} more often [PMI 2025]",
        sources="Stolzenberg & Heberle 2021; Jost 2003 (drivers of corporate culture); PMI 2025",
        notes=(
            "What decides success? Stolzenberg and Heberle separate the functional side from the human side. "
            "The functional side is the tool, the data and the process. We have that. "
            "The human side cannot be programmed: acceptance, conviction that the change is necessary, willingness to take part, and support. "
            "To act on the human side we used Jost's drivers of corporate culture. "
            "Seventy-two percent name managers as role models. So senior PMs use the agent in their own plan reviews, in front of their teams. "
            "Forty-four percent name self-organisation: teams decide when to ask the agent; nothing is overwritten automatically. "
            "Internal communication and coaching follow, and we answer them with openness about limits and with KI-Lab debriefs that are never used for appraisals. "
            "One more factor is data. PMI found that organisations with advanced AI gains clean their project data far more often. "
            "That is why data readiness is the first item on our roadmap."
        ),
    ),
    dict(
        kind="qfd", speaker=3,
        title="QFD: from employee needs to design",
        bar=[("P", "Employee needs are vague and compete"),
             ("S", "Top 3: rule check, warnings, approval gate")],
        params=["Approval gate", "Python rule check", "Visible warnings", "KI-Lab training", "Local data, own endpoint", "Explained assignment"],
        reqs=[
            ("Stay in control of decisions", 9, [9, 3, 3, 0, 0, 1]),
            ("Plans are correct", 9, [1, 9, 3, 0, 0, 0]),
            ("Notice AI mistakes", 8, [3, 3, 9, 9, 0, 0]),
            ("Privacy, no surveillance", 8, [0, 0, 0, 0, 9, 3]),
            ("Fair assignments", 6, [0, 3, 0, 0, 1, 9]),
        ],
        targets=["100 % adopted by a PM", "0 hard errors reach review", "100 % acknowledged", "100 % of PMs before pilot", "DPIA + works agreement", "Reason + alternative per task"],
        sources="Simplified house of quality (no roof, no benchmark), lecture 2.2.3 (Benes & Groh 2017). Weights and targets are our proposal.",
        notes=(
            "To turn these needs into concrete design decisions we used Quality Function Deployment from lecture 2.2.3. "
            "Our customers are the employees. Their requirements are on the left, with weights from one to nine. "
            "Across the top are the design parameters of the tool and the rollout. "
            "In each cell, nine means a strong relationship, three medium and one weak. "
            "The bottom row multiplies weights by relationships. "
            "The Python rule check scores highest, followed by visible warnings and the human approval gate. "
            "So these three get the most attention in the rollout: they address control, correctness and automation bias at the same time. "
            "The last row sets measurable targets, for example zero hard errors reaching a human review, "
            "and a works agreement plus a data protection impact assessment before the pilot. "
            "This is a simplified house of quality: we left out the roof and the competitor benchmark, because there is no comparable tool to benchmark against. "
            "The weights are our proposal; in a real company we would collect them in a workshop with the affected staff."
        ),
    ),
    dict(
        kind="roadmap", speaker=3,
        title="Roadmap: Kotter's eight steps and action plan",
        bar=[("P", "Pilots before data and training lose trust"),
             ("S", "Data and governance first, training before pilots")],
        kotter=[("1", "Urgency"), ("2", "Guiding team"), ("3", "Vision"), ("4", "Communicate"),
                ("5", "Empower"), ("6", "Short-term wins"), ("7", "Don't let up"), ("8", "New culture")],
        milestones=[("M1 Foundation · month 1", 0, 4), ("M2 Pilot & training · months 2–3", 4, 6), ("M3 Integration · month 4", 6, 8)],
        head=["Core topic", "Goal", "Prio", "End", "Effort", "Depends on", "Owner"],
        widths=[2.1, 3.9, 0.7, 0.9, 0.9, 1.5, 2.1],
        rows=[
            ["Data & governance", "Clean templates; local setup; consent; works agreement", "P1", "M1", "40 h", "–", "IT lead, DPO"],
            ["Alignment & comms", "Kick-off with sponsor and works council; recruit multipliers", "P1", "M1", "25 h", "–", "Sponsor, senior PMs"],
            ["KI-Lab training", "All PMs: manual vs AI round, critic role, debrief", "P1", "M2", "60 h", "Data, comms", "HR development"],
            ["Pilot projects", "3 pilots through all nine project steps, weekly coaching", "P2", "M2", "80 h", "Training", "Pilot PMs"],
            ["Evaluation & audit", "Measure KPIs, adjust rules, decide on rollout", "P2", "M3", "30 h", "Pilots", "PMO lead"],
        ],
        sources="Kotter & Rathgeber 2006; map of change and action plan, lecture 1.3.2. Effort in hours is an estimate.",
        notes=(
            "Now the step-by-step strategy. Our backbone is Kotter's eight steps from 'Our Iceberg Is Melting'. "
            "We grouped them into three milestones over four months. "
            "In month one, the foundation: create urgency, form the guiding team with the sponsor, senior PMs and the works council, "
            "agree on the vision, and communicate it. "
            "Months two and three empower people through training and pilots and produce short-term wins. "
            "In month four we keep going and anchor the new way of working in the culture. "
            "Below is the action plan in the format of the last step of the map of change, lecture 1.3.2: "
            "core topic, goal, priority, end date, effort, dependencies and an owner. "
            "Data and governance come first because everything depends on them. "
            "Training comes before the pilots, and the pilot results decide whether we roll out further. "
            "The effort figures are our estimates, about 235 hours in total."
        ),
    ),
    dict(
        kind="table", speaker=3,
        title="Communication plan",
        bar=[("P", "Each group fears something different"),
             ("S", "One core message, tailored per audience")],
        lead="Core message: \"The agent proposes. Python verifies. You decide.\"",
        head=["Audience", "Key message", "Channel", "When", "Sender"],
        widths=[2.2, 3.9, 2.6, 1.3, 2.1],
        rows=[
            ["All staff", "AI drafts, people decide. Here is why we change.", "Kick-off town hall, FAQ page", "Month 1", "Sponsor with works council"],
            ["Senior PMs", "Your experience becomes the rule set", "Workshops, multiplier role", "Month 1", "Change lead"],
            ["Junior PMs & teams", "Every assignment is explained; {+no performance tracking}", "Team meetings, live demo", "Months 1–2", "Senior PM multipliers"],
            ["Works council & DPO", "Data flows, logs and limits {+disclosed up front}", "Formal consultation, works agreement", "Before pilot", "IT lead, DPO"],
            ["Management", "Short-term wins and honest limits", "Monthly milestone report", "Months 2–4", "Change lead"],
        ],
        sources="Kotter & Rathgeber 2006 (steps 4 and 6); Stolzenberg & Heberle 2021 (Theses 2 and 4: multipliers, share information)",
        notes=(
            "How do we explain and justify the change? Our core message is the same sentence everyone has now heard several times: "
            "the agent proposes, Python verifies, you decide. It is short, it is true, and the tool proves it on screen. "
            "The plan addresses each group differently. "
            "All staff hear it at a kick-off where the sponsor and the works council appear together. That joint appearance matters more than any slide. "
            "Senior PMs become multipliers, as Thesis 2 suggests. We tell them their experience becomes the rule set. "
            "Junior PMs and teams learn that every assignment shows its reason and an alternative person, and that the tool does not track performance. "
            "The works council and the data protection officer get the data flows and limits before the pilot, not after. "
            "And management gets monthly reports with short-term wins, Kotter's step six, but also with honest limits. "
            "My colleague continues with training."
        ),
    ),
    # ---------------------------------------------------------------- Speaker 4
    dict(
        kind="training", speaker=4,
        title="Training concept: AI literacy in KI-Lab",
        bar=[("P", "People over-trust AI and misjudge time saved"),
             ("S", "Plan by hand vs with AI, then hunt AI errors")],
        stages=[
            ("1", "Framing", "60 min", "Where AI helps and where it fails: the jagged frontier; what the Python check does and does not catch"),
            ("2", "KI-Lab practice", "2 × 25 min", "Same person plans one case by hand and one with AI; raters score both without knowing which is which"),
            ("3", "Debrief", "30 min", "Compare {+felt and measured time}; review {+which AI errors were kept}"),
        ],
        hats=[
            ("Dreamer", "Let the agent brainstorm risks and options"),
            ("Realist", "Fit the draft to real calendars, skills and absences"),
            ("Critic", "Hunt the agent's errors: dependencies, double booking, invented approvals"),
        ],
        sources="Own prototype KI-Lab (IPM module); Walt Disney method, lecture 2.2.2; Bünnagel 2013; Dell'Acqua et al. 2023",
        notes=(
            "AI literacy is built by doing, not by reading slides. Our training has three stages. "
            "Stage one, framing, takes an hour: where AI helps, where it fails, and what our Python check catches and what it does not. "
            "Stage two uses KI-Lab, which we built in the IPM module. Each person plans one case by hand and a comparable case with AI, "
            "twenty-five minutes each. Raters score both plans without knowing which one used AI. "
            "Stage three is the debrief: people compare how much time they felt they saved with the time that was measured, "
            "and see which AI errors they let through. "
            "During the AI round we use the Walt Disney method from lecture 2.2.2. "
            "As dreamer, let the agent brainstorm. As realist, fit the draft to real calendars and skills. "
            "As critic, hunt for the agent's mistakes. The critic role is the most important, because it trains exactly the skill that prevents automation bias."
        ),
    ),
    dict(
        kind="ethics", speaker=4,
        image="assets/pm-task.png",
        image_caption="Why this person, what depends on the task, who else could do it. Screenshot of our prototype; UI text translated from German.",
        title="Ethical and legal considerations",
        bar=[("P", "Personal team data; likely high-risk (AI Act)"),
             ("S", "Works agreement, DPIA, human oversight")],
        cards=[
            ("Data privacy (GDPR)", ["Data stored locally; prompts with team data go only to the institution's endpoint", "Legal basis in the works agreement, not consent alone", "Impact assessment {+(DPIA) before the pilot}"]),
            ("Human oversight", ["Task allocation by skills: {!likely high-risk} (AI Act Annex III 4(b))", "We treat Art. 14 as binding: warnings stay until confirmed", "Reject the proposal or edit the plan by hand"]),
            ("Fairness, no surveillance", ["Reason, skill level and alternative person for every task", "Usage and KI-Lab data {+never used for appraisals}", "Works agreement (BetrVG § 87 (1) no. 6)"]),
        ],
        sources="EU AI Act Art. 14, Annex III (2024); GDPR Art. 35, 88; BetrVG § 87; Laux & Ruschemeier 2025*; own prototype PM-Agent. " + STAR,
        notes=(
            "Three ethical and legal topics. First, data privacy. Team names, skills and absences are personal data. "
            "Our tool stores them locally, but the prompts that contain them go to the institution's own AI endpoint, so we disclose that data flow. "
            "Consent alone is a weak legal basis at work, because employees depend on their employer, "
            "so the works agreement sets the basis, and a data protection impact assessment comes before the pilot. "
            "Second, human oversight. The AI Act lists systems that allocate tasks based on personal characteristics as high-risk, and our tool assigns tasks by skill. "
            "So we treat Article 14 as binding. Legal research adds that a human in front of a screen is not enough against automation bias. "
            "So warnings stay visible and the manager can always reject or edit by hand. "
            "Third, fairness. The screenshot shows how every assignment explains itself: the reason, the skill level, what depends on it and who else could take it over. "
            "And because the works council co-determines systems suitable for monitoring staff, a works agreement rules out using the data for appraisals."
        ),
    ),
    dict(
        kind="evaluation", speaker=4,
        title="Evaluation and feedback loops",
        bar=[("Q", "No participant data yet: does it work?"),
             ("S", "Planned KPIs with triggers; O6 = adopted AI errors")],
        cycle=["Target vs actual", "Examine deviations", "Correct or revise plan", "Audit, then plan again"],
        head=["KPI", "What it measures", "Trigger"],
        widths=[2.3, 4.0, 2.6],
        rows=[
            ["O1 Time delta", "Planning time with vs without AI (KI-Lab log)", "–"],
            ["O2/O3 Quality", "100-point rubric, two blind raters", "Below manual → review rules"],
            ["{+O6 Adopted AI errors}", "Errors from the AI draft still in the final plan", "High → critic retraining"],
            ["O7 Felt vs measured", "Reflection form vs O1", "Gap → debrief"],
            ["SPI / CPI", "Schedule and cost performance in pilots", "SPI < 0.9 → replan with agent"],
            ["Pulse survey", "Acceptance and trust, monthly, 5 questions", "Drop → adjust communication"],
        ],
        caption="No participant data yet: these KPIs and triggers are planned, not results.",
        image="assets/pm-forecast.png",
        image_caption="Forecast in our prototype: a slip leads straight to replanning with the agent. Fictional project, no progress entered. Screenshot of our prototype; UI text translated from German.",
        sources="Control module, lecture 1.3.3 (Kemnitz 2016); KPI set from our IPM study design; thresholds are our proposal",
        notes=(
            "How do we know whether the change works? We use the control module from Kemnitz's transformation model: "
            "compare target and actual, examine deviations, correct or revise the plan, and audit, which becomes the start of new planning. "
            "The KPIs come from the study design of our IPM project. "
            "O1 measures the real time difference. O2 and O3 measure plan and risk quality with a rubric and two blind raters. "
            "The most important is O6: how many errors from the AI draft survive into the final plan. That is automation bias, measured. "
            "If O6 is high, people repeat the critic training. O7 compares felt and measured time. "
            "In the pilots we add earned value: the tool already computes SPI and CPI, and if SPI drops below 0.9, the rest is replanned with the agent. "
            ""
            "The screenshot shows the forecast loop in our tool: when the deadline is at risk, one click loads the remaining work into replanning with the agent. "
            "To be clear: we have no participant data yet. These are planned measures."
        ),
    ),
    dict(
        kind="conclusion", speaker=4,
        title="Conclusion",
        points=[
            ("Evolution, not revolution", "AI becomes one step inside the existing planning process; roles and methods stay."),
            ("Trust by design", "Python checks, people decide. Resistance is answered with roles, rules and training."),
            ("Measure, then scale", "KI-Lab and pilot KPIs decide the rollout, not enthusiasm."),
        ],
        limits="Limits: fictional company · prototype tested in single runs, no participant data yet · several sources are preprints or were checked only as abstracts",
        open=["Do trained PMs really catch more AI errors? O6 is not measured yet",
              "Is skill-based task allocation high-risk under the AI Act? We assume yes; needs legal review",
              "Are our QFD weights right? They should come from a staff workshop"],
        closing="Thank you. Questions?",
        notes=(
            "To conclude, three messages. "
            "First, evolution, not revolution. The AI becomes one step in the planning process the company already knows; "
            "the critical path, the change board and the project manager stay. "
            "Second, trust by design. We do not ask people to trust the model. Python checks the rules and people make the decisions. "
            "Resistance is answered with new roles for senior PMs, with rules built from their objections, and with training. "
            "Third, measure, then scale. KI-Lab and the pilot KPIs decide whether the company rolls out further. "
            "Our limits: a fictional company, single test runs, no participant data yet, and some sources checked only as abstracts. "
            "Three questions stay open: do trained managers catch more AI errors, is the tool high-risk under the AI Act, and are our QFD weights right. "
            "Thank you. We are happy to take your questions."
        ),
    ),
]

# Appendix slide and handout. Course sources first, then IPM register IDs (02-Recherche/literaturregister.md).
REFERENCES = [
    "Benes, G. M. E.; Groh, P. E. (2017): Grundlagen des Qualitätsmanagements, 4th ed. Hanser, Leipzig.",
    "Bünnagel, W. (2013): Selbstorganisiertes Lernen im Unternehmen. Springer Gabler, Heidelberg.",
    "Jost, H. R. (2003): Unternehmenskultur: Wie weiche Faktoren zu harten Fakten werden. Orell Füssli, Zürich.",
    "Kemnitz, M. C. (2016): Transformationsmodell nachhaltiger Unternehmensführung durch Unternehmensentwicklung. Springer Vieweg, Wiesbaden.",
    "Kotter, J.; Rathgeber, H. (2006): Our Iceberg Is Melting. St. Martin's Press, New York.",
    "Lauer, T. (2021): Change Management. Springer, Berlin.",
    "Stolzenberg, K.; Heberle, K. (2021): Change Management, 4th ed. Springer, Berlin.",
    "[L01] Kelley, J. E.; Walker, M. R. (1959): Critical-Path Planning and Scheduling. Proc. Eastern Joint Computer Conference, 160 ff.",
    "[L03] Nyqvist, R.; Peltokorpi, A.; Seppänen, O. (2024): Can ChatGPT exceed humans in construction project risk management? ECAM 31(13), 223–243. doi:10.1108/ECAM-08-2023-0819",
    "[L05]* Jain, R.; Wetter, M. (2025): R-ConstraintBench: Evaluating LLMs on NP-Complete Scheduling. arXiv:2508.15204",
    "[L06] Dell'Acqua, F. et al. (2023): Navigating the Jagged Technological Frontier. HBS Working Paper 24-013.",
    "[L09]* Becker, J. et al. (2025): Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. arXiv:2507.09089",
    "[L10] Lee, H.-P. et al. (2025): The Impact of Generative AI on Critical Thinking. CHI '25. doi:10.1145/3706598.3713778",
    "[L11]* Parasuraman, R.; Manzey, D. H. (2010): Complacency and Bias in Human Use of Automation. Human Factors 52(3), 381–410.",
    "[L14]* Laux, J.; Ruschemeier, H. (2025): Automation Bias in the AI Act. European Journal of Risk Regulation 16, 1519–1534.",
    "[L15] Watt, A. (2014): Project Management, 2nd ed. BCcampus, CC BY 4.0.",
    "[L16] NASA (2020): NASA Schedule Management Handbook, NASA/SP-2010-3403, Rev. 1.",
    "[L17] Project Management Institute (PMI) (2025): Enabling Project Management Transformation With GenAI.",
    "[L18] Regulation (EU) 2024/1689 (AI Act), Art. 14 Human oversight; Annex III no. 4(b).",
    "Regulation (EU) 2016/679 (GDPR), Art. 35 and 88. Betriebsverfassungsgesetz (BetrVG), § 87 (1) no. 6.",
    "Own prototype: PM-Agent and KI-Lab, github.com/minglu-prime/KI-gestuetztes-Projektmanagement (runs of 11 and 23 Nov 2026).",
    STAR + ".",
]
