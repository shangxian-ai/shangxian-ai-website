# -*- coding: utf-8 -*-
"""Build the Shangxian static site (index / guide / transparency / about) + assets."""
import json
import pathlib
from opencc import OpenCC

cc = OpenCC("s2t")
ROOT = pathlib.Path(__file__).resolve().parent.parent
(ROOT / "assets").mkdir(exist_ok=True)

PRODUCT = "https://enterprise.quseit.com/"

T = {}


def k(key, zh, en):
    T[key] = (zh, en)


# ---------- 通用 ----------
k("brand", "尚贤", "Shangxian")
k("nav.home", "首页", "Home")
k("nav.guide", "教程", "Guide")
k("nav.promise", "承诺", "Promise")
k("nav.faq", "FAQ", "FAQ")
k("nav.about", "关于", "About")
k("nav.ext", "（新窗口打开）", "(opens in a new tab)")
k("nav.product", "下载使用", "Download")
k("dl.windows", "Windows 版", "Windows")
k("dl.mac", "Mac 版", "Mac")
k("footer.tag", "对老师免费的教学智能体 — 面向全球的老师", "A teaching agent, free for teachers — worldwide")
k("footer.company", "澳门尚贤智启科技有限公司", "Shangxian Zhiqi Technology Co., Ltd. (Macao)")
k("footer.contact_label", "联系邮箱", "Contact")
k("footer.address_label", "地址", "Address")
k("footer.xhs_label", "小红书", "Xiaohongshu")
k("footer.xhs_val", "尚贤智启", "尚贤智启")
k("footer.tt_label", "TikTok", "TikTok")
k("footer.tt_val", "ShangxianAI", "ShangxianAI")
k("footer.todo", "（待填）", "(to be filled)")
k("footer.rights", "© 2026 澳门尚贤智启科技有限公司", "© 2026 Shangxian Zhiqi Technology Co., Ltd. (Macao)")

# ---------- index ----------
k("index.title", "尚贤 — 对老师免费的教学智能体", "Shangxian — a teaching agent free for teachers")
k("index.desc", "对老师免费的教学智能体，面向全球的老师。备课、批改、教务：应用免费、不设积分、无到期；token 自带或由赞助池代付。",
  "A teaching agent that is free for teachers worldwide. Lesson prep, grading and admin: the app is free, with no credits and no expiry; bring your own API key or apply for sponsored tokens.")
k("home.eyebrow", "对老师免费 · 面向全球的老师", "Free for teachers · Worldwide")
k("home.h1", "尚贤，教师专用智能体", "Shangxian — an agent built for teachers")
k("home.slogan", "备课、批改、教务，交给它；省下的时间，还给老师。", "Lesson prep, grading and admin — hand them to the agent; the hours you save, back to you.")
k("home.cta", "下载使用", "Download")
k("hero.alt", "界面截图：尚贤智能体工作台，上方是「Hello, teacher! What would you like to do today?」与任务输入框，下方是场景标签（备课、作业与测评、写作助手、教材助手、教学评估）",
  "Screenshot of the Shangxian workspace: a \"Hello, teacher! What would you like to do today?\" prompt above a task input box and scenario tabs for course preparation, homework & assessment, writing assistant, textbook assistant and teaching evaluation")
k("how.alt", "插画：一位老师坐在桌边，旁边是一张写着「Teaching Agent」「Free」的卡片，下方是备课、批改、教务三摞材料",
  "Illustration: a teacher at a desk beside a card reading Teaching Agent and Free, with stacks for Lesson Prep, Grading and Admin")
k("home.scenes.kicker", "它帮老师做什么", "What it does")
k("home.scenes.h2", "三件最耗时间的活", "Three tasks that eat the most time")
k("home.scene1.h", "备课与教案", "Lesson prep & plans")
k("home.scene1.b", "说出学段、学科和课题，先出一版能改的教学设计：目标、重难点、教学环节、板书与作业。",
  "Say the grade, subject and topic. Get an editable first draft: objectives, key points, lesson flow, board plan and homework.")
k("home.scene2.h", "批改与评语", "Grading & comments")
k("home.scene2.b", "贴入题目和学生的答题要点，得到等级建议、错因归类、讲评要点和学生评语草稿。",
  "Paste the question and the student's answer. Get a suggested mark, error patterns, feedback points and a comment draft.")
k("home.scene3.h", "教务杂活", "Admin chores")
k("home.scene3.b", "通知、家长会讲稿、班级小结、活动方案、迎检材料 —— 不用再从空白页开始。",
  "Notices, parent-meeting scripts, class summaries, activity plans, inspection paperwork — no more starting from a blank page.")
k("home.scenes.note", "AI 写的都是草稿：老师核对修改后再用；批改结果只作辅助，不作为学生的最终评价。",
  "AI output is a draft — teachers review and edit it before use. Grading output is advisory only and never a student's final assessment.")
k("home.how.kicker", "如何使用", "How to use")
k("home.how.h2", "三步用上尚贤智能体", "Three steps to get started")
k("home.how.1h", "第一步 · 安装尚贤智能体", "Step 1 · Install Shangxian")
k("home.how.1b", "从入口打开，按页面提示注册并登录。", "Open the entry and sign up or sign in as prompted.")
k("home.how.2h", "第二步 · 设置 LLM API Key", "Step 2 · Set your LLM API key")
k("home.how.2b", "填入你自己的模型 API Key；还没有？可以先申请试用额度。",
  "Paste your own model API key — or apply for trial credit first.")
k("home.how.3h", "第三步 · 在智能体对话框中对话", "Step 3 · Chat in the agent dialog")
k("home.how.3b", "说出要它做的事，即可安排智能体干活。",
  "Say what you need in the chat box, and the agent gets to work.")
k("home.how.link", "看详细教程 →", "Full guide →")
k("home.why.kicker", "为什么可以这样", "Why it can work")
k("home.why.h2", "应用不加价，账本公开", "No markup on the app. Open books.")
k("home.why.1", "公司承担开发与运维，不在应用上加价。", "The company pays for development and operations, and adds no markup to the app.")
k("home.why.2", "token 由老师自付，或由企业赞助、个人定向捐赠覆盖。", "Tokens are paid by the teacher, or covered by corporate sponsorship and directed donations.")
k("home.why.3", "每季度公开一页账本：用量、代付开支、赞助收入、结余。", "Every quarter we publish a one-page ledger: usage, sponsored spend, sponsorship income, balance.")
k("home.why.link", "看我们的承诺 →", "See our promise →")
k("home.end.h2", "现在就可以试一下", "Try it now")
k("home.end.b", "对老师免费 · 面向全球的老师", "Free for teachers · Worldwide")
k("home.end.link", "获取私有部署方案", "Get a private deployment plan")
k("home.skills.kicker", "它还会这些", "And more")
k("home.skills.h2", "教学技能广场", "Teaching skills gallery")
k("home.skills.sub", "在入口里直接说你要做什么就行。", "Just say what you need inside the entry.")
k("home.skills.link", "看看怎么用 →", "See how it works →")

# 教学技能广场：取自 assets/library.json 的 education 分类（构建时校验）
SKILLS = [
    ("anthropic-k12-lesson-planning", "香港 K-12 教案", "K-12 lesson plans (HK)",
     "按香港课程指引，出目标、重难点、环节与学情观察。",
     "Aligned to Hong Kong EDB/CDC guides: objectives, key points, lesson flow, observation."),
    ("anthropic-k12-lesson-differentiation", "分层教学改编", "Differentiated lessons",
     "把一份现成教案改成适合不同水平学生的分层版。",
     "Adapt an existing lesson for below, at and above grade-level students."),
    ("eduai-k12-lesson-planing", "K-12 教案（新课标）", "K-12 lesson plans (MOE)",
     "按内地新课标，出教案、学生材料与观察表。",
     "China MOE-aligned plan, student materials and observation form."),
    ("deeptutor-lesson-plan-studio", "单节课教案", "Single-lesson studio",
     "目标、成功标准、导入、练习、出口条、分层与材料。",
     "Objectives, success criteria, hook, practice, exit ticket, differentiation."),
    ("teacher-homework-design", "分层作业设计", "Layered homework",
     "可批改、限时的分层作业，附学生卷与教师答案。",
     "Gradeable, time-budgeted homework with a student sheet and teacher key."),
    ("deeptutor-exam-blueprint", "组卷与模拟测", "Exam & quiz builder",
     "按主题或考纲生成题型分布、难度与答案解析。",
     "Mixed item types, difficulty spread, answer key with explanations."),
    ("deeptutor-rubric-builder", "评分量规", "Rubric builder",
     "为作业、项目、展示或写作生成清晰的评分标准。",
     "Criteria, performance levels and scoring guidance for any assignment."),
    ("deeptutor-essay-feedback", "作文反馈", "Essay feedback",
     "按评分标准给出结构化反馈，不代写、只批改。",
     "Structured, rubric-based critique of writing, never a rewrite."),
    ("eduai-grading-from-photo", "拍照批改讲题", "Grade from a photo",
     "拍下作业题，按「识题→讲解→追问→变式」批改。",
     "Photograph a homework question for a 5-stage Socratic grading loop."),
    ("eduai-breaks-down-problems", "AI 讲题", "Problem breakdown",
     "先定位卡点，用年级语言拆解，再用变式确认。",
     "Find the sticking point, explain in grade-level language, confirm with a twist."),
    ("eduai-fix-and-review-mistakes", "错题订正", "Mistake review",
     "从改正答案升级到找出错误模式与复习安排。",
     "Turn corrected answers into error patterns and spaced-review plans."),
    ("eduai-recall-task", "背诵记忆任务", "Recall tasks",
     "把要背的内容变成可复述、可间隔复习的小任务。",
     "Turn material to memorise into retrievable, spaced-review tasks."),
    ("deeptutor-flashcard-deck", "记忆闪卡", "Flashcard deck",
     "把笔记或章节变成 Q/A、填空卡片，可导入 Anki。",
     "Turn notes or a chapter into Q/A and cloze cards, ready for Anki."),
    ("teacher-class-analysis", "班级学情分析", "Class analysis",
     "用测验分数与错题数据，给出有证据的教学判断。",
     "Turn score distributions and error data into evidence-based teaching decisions."),
    ("teacher-parent-report", "家长反馈报告", "Parent reports",
     "写给家长的反馈报告与沟通话术。",
     "Feedback reports and messages for parents."),
    ("teacher-dynamic-courseware-kg", "交互知识图谱课件", "Interactive courseware",
     "围绕一个知识点生成可交互的 HTML 课件。",
     "HTML courseware for one knowledge point, built on a knowledge graph."),
    ("deeptutor-concept-explainer", "概念讲解", "Concept explainer",
     "由浅入深讲清一个概念，配类比与理解检查。",
     "Explain a hard concept with progressive depth, analogy and a quick check."),
    ("deeptutor-socratic-tutor", "苏格拉底式辅导", "Socratic tutor",
     "用追问引导思考，而不是直接给答案。",
     "Teach by asking guiding questions instead of handing over answers."),
    ("deeptutor-public-speaking-rehearsal", "演讲演练", "Public-speaking rehearsal",
     "从结构、表达到问答，陪练一场演讲或展示。",
     "Coach structure, delivery, timing, slides and Q&A."),
    ("deeptutor-study-habit-coach", "学习习惯教练", "Study-habit coach",
     "用小计划、摩擦检查和复盘，帮学生养成习惯。",
     "Tiny plans, friction checks and short reflections to build consistency."),
    ("deeptutor-exam-anxiety-reset", "考前焦虑疏导", "Exam anxiety reset",
     "用稳定情绪、分清轻重和短计划应对考试焦虑。",
     "Grounding, triage and a short plan when panic blocks study."),
    ("deeptutor-friendship-conflict-roleplay", "同学冲突演练", "Friendship conflict roleplay",
     "演练道歉与边界，处理同伴矛盾。",
     "Rehearse respectful apologies and boundaries."),
    ("eduai-parenting-psychology", "育儿心理支持", "Parenting psychology",
     "面对孩子行为与管教难题，给年龄合适的建议。",
     "Age-appropriate guidance for behaviour and discipline struggles."),
    ("deeptutor-guitar-practice-coach", "吉他练习陪练", "Guitar practice coach",
     "给和弦、节奏、转换与曲目安排练习。",
     "Practice sessions for chords, rhythm, transitions and songs."),
    ("deeptutor-python-playground-coach", "Python 入门陪练", "Python beginner coach",
     "用可运行的小挑战、提示与调试问题教初学者。",
     "Tiny runnable challenges, hints and debugging questions."),
    ("edulab-packager", "离线课件包", "Offline lesson pack",
     "把课件打成可拷进 U 盘、无网也能用的文件夹。",
     "Package a lesson as a self-contained folder for offline classrooms."),
    ("training-courseware", "培训课件设计", "Training courseware",
     "课程设计、故事板、练习与合格标准；规则可机器校验。",
     "Course design, storyboard, exercises and pass criteria, machine-checkable."),
    ("addie-grill-me", "ADDIE 教学设计", "ADDIE course design",
     "用 ADDIE 五阶段拷问、打磨一份课程设计。",
     "Grill a course design through the five ADDIE phases."),
    ("quseit-resume-hr-diagnose", "简历诊断", "Resume diagnosis",
     "按岗位描述，从六个维度诊断并改写简历。",
     "Senior-HR review against a JD, across six dimensions."),
    ("qpy-handbook", "QPython 开发手册", "QPython handbook",
     "查 QSL4A/SL4A 能力，生成可运行的脚本骨架。",
     "Look up QSL4A/SL4A facades and generate runnable scaffolding."),
]
for _slug, _zt, _et, _zb, _eb in SKILLS:
    k("skill.%s.h" % _slug, _zt, _et)
    k("skill.%s.b" % _slug, _zb, _eb)
_LIB = json.loads((ROOT / "assets" / "library.json").read_text(encoding="utf-8"))
_EDU = {it["slug"] for it in _LIB["items"]
        if it.get("category") == "education" and it.get("state") == "PUBLISHED"}
_unknown = [s[0] for s in SKILLS if s[0] not in _EDU]
assert not _unknown, "skill not in education category: %s" % _unknown

# ---------- guide ----------
k("guide.title", "使用教程 — 尚贤", "Guide — Shangxian")
k("guide.desc", "三步用上尚贤智能体：安装、设置 LLM API Key、在对话框中对话。", "Three steps to using Shangxian: install, set your LLM API key, and chat with the agent.")
k("guide.eyebrow", "使用教程", "Guide")
k("guide.h1", "三步用上尚贤智能体", "Use it in three steps")
k("guide.intro", "对老师免费。安装、设置 LLM API Key、开始对话 —— 三步用上尚贤智能体。", "Free for teachers. Install, set your LLM API key, and start talking — three steps.")
k("guide.s1.h", "第一步 · 安装尚贤智能体", "Step 1 · Install Shangxian")
k("guide.s1.b", "点导航栏的「下载使用」，选择 Windows 或 Mac 版本下载安装；打开尚贤智能体后登录。", "Click “Download” in the navigation bar, choose the Windows or Mac version, install it, then open Shangxian and sign in.")
k("guide.s2.h", "第二步 · 设置 LLM API Key", "Step 2 · Set your LLM API Key")
k("guide.s2.b", "两种方式，任选其一。", "Two options — pick one.")
k("guide.s2.a.h", "方式一 · 自带 API Key（BYOK）", "Option 1 · Bring your own API key (BYOK)")
k("guide.s2.a.b", "到模型厂商的开放平台注册并实名，创建一个 API Key，充少量费用，然后把 Key 填进尚贤智能体。",
  "Sign up and verify your identity on your model vendor's developer platform, create an API key, top up a small amount, then paste the key into Shangxian.")
k("guide.s2.a.tip", "API Key 等同你的钱包：不要发给别人，不要截图分享。", "An API key is your wallet: never share it, never screenshot it.")
k("guide.s2.b.h", "方式二 · 申请试用额度", "Option 2 · Apply for trial credit")
k("guide.s2.b.b", "填一份申请表单，人工审核通过后由赞助池代付 token。名额有限。",
  "Fill in the application form. Applications are reviewed by a human; once approved, the sponsorship pool pays for your tokens. Places are limited.")
k("guide.s2.btn", "填写申请表单", "Open the application form")
k("guide.s2.todo", "（表单链接待补）", "(form link to be added)")
k("guide.s3.h", "第三步 · 在对话框中对话", "Step 3 · Chat in the agent dialog")
k("guide.s3.b", "不管哪个场景，开口时说清三件事：给谁做（学段、学科或场合）、做什么、要到什么程度（篇幅、语气、格式）。先要初稿，再在初稿上改，不必重写要求。",
  "Whichever scenario you are in, say three things up front: who it is for (grade, subject or occasion), what to produce, and how far to go (length, tone, format). Ask for a first draft, then edit the draft — never rewrite the request from scratch.")
k("guide.ex1.label", "备课", "Lesson prep")
k("guide.ex1.q", "七年级数学，一元一次方程的应用，45 分钟。要有生活中的例子，和 3 道分层练习。",
  "Grade 7 maths, applications of linear equations in one variable, 45 minutes. Include everyday examples and 3 tiered practice questions.")
k("guide.ex2.label", "批改与评语", "Grading & comments")
k("guide.ex2.q", "这是学生的解答和评分标准。请给等级建议、错因归类、讲评要点，再写一句 30 字以内的评语。",
  "Here is a student's solution and the marking rubric. Give a suggested grade, classify the error, outline the feedback points, and write a comment of one sentence.")
k("guide.ex3.label", "教务杂活", "Admin chores")
k("guide.ex3.q", "周五下午初二（3）班家长会，40 分钟。写一份发言稿：先说本学期班级情况，再说两件需要家长配合的事。",
  "Parent meeting this Friday for Grade 8, Class 3, 40 minutes. Draft a speech: first this term's class update, then two things parents need to help with.")
k("guide.s4.h", "四条常识", "Four ground rules")
k("guide.s4.1", "AI 写的都是草稿：老师核对、修改后再用，不把 AI 的答案直接当学生作业答案。",
  "Everything AI writes is a draft: review and edit before use, and never hand a student AI output as the homework answer.")
k("guide.s4.2", "批改结果只作辅助，不作为学生的最终评价。", "Grading output is advisory only — never a student's final assessment.")
k("guide.s4.3", "不要把学生姓名、证件号、电话等个人信息贴进去；只贴与任务有关的题面和答案。",
  "Never paste students' names, ID numbers, phone numbers or other personal data. Paste only the question and answer text the task needs.")
k("guide.s4.4", "不要把 API Key 发给别人。", "Never share your API key with anyone.")
k("guide.next.link", "还有问题？看 FAQ →", "More questions? Read the FAQ →")

# ---------- transparency ----------
k("tr.title", "承诺 — 尚贤", "Our promise — Shangxian")
k("tr.desc", "尚贤智能体的承诺：不卖课、不导流、不卖数据；钱从哪来、花到哪去，账本按季度公开。", "Shangxian's promise: no course sales, no lead-gen, no selling data; where the money comes from, where it goes, and a quarterly open ledger.")
k("tr.eyebrow", "承诺", "Promise")
k("tr.h1", "我们的承诺", "Our promise")
k("tr.intro", "三件事公开：钱从哪来、花到哪去、用量是多少。", "Three things in the open: where money comes from, where it goes, and how much is used.")
k("tr.stance", "在能赚钱的地方，我们选择不赚老师的钱。", "Where we could profit, we choose not to — not from teachers.")
k("tr.p.h", "不做什么", "What we don't do")
k("tr.p.b", "不卖课、不导流、不卖数据、不投广告。应用本身不加价。", "No course sales, no lead-gen, no selling data, no ads. No markup on the app.")
k("tr.m.h", "钱从哪来", "Where the money comes from")
k("tr.m.b", "只有两种：企业赞助、个人定向捐赠。本站不做公开募捐 —— 未取得公开募捐资格的机构与个人，不得自行开展公开募捐。赞助不换取数据，也不影响产品功能。",
  "Two sources only: corporate sponsorship and directed donations from individuals. This site does not run public fundraising — organisations and individuals without a public-fundraising licence may not fundraise from the public on their own. Sponsorship buys no data and changes no product feature.")
k("tr.s.h", "花到哪去", "Where it goes")
k("tr.s.b", "只用于一项：为老师代付 token（赞助池）。", "One use only: paying teachers' token bills through the sponsorship pool.")
k("tr.l.h", "公开账本", "Open ledger")
k("tr.l.b", "每季度一页。列：用量、代付 token 开支、赞助收入、结余。首期报告在第一个完整季度结束后发布。",
  "One page per quarter: usage, sponsored token spend, sponsorship income, balance. The first report is published after the first full quarter.")
k("tr.table.h1", "季度", "Quarter")
k("tr.table.h2", "用量", "Usage")
k("tr.table.h3", "代付 token", "Sponsored token spend")
k("tr.table.h4", "赞助收入", "Sponsorship income")
k("tr.table.h5", "结余", "Balance")
k("tr.table.empty", "首期报告待发布（第一季度结束后更新）", "First report pending — updated after the first full quarter")
k("tr.c.h", "想赞助？", "Want to sponsor?")
k("tr.c.b", "写信到页脚公开的联系邮箱，说明想赞助的金额与用途（例如「给 100 位老师代付 token」）。我们会回一份用途说明与季度账本。",
  "Write to the contact email listed in the footer with the amount and what you want it used for (e.g. \"tokens for 100 teachers\"). We reply with a use note and the quarterly ledger.")
k("tr.c.btn", "写信给我们", "Write to us")
k("tr.back", "回首页 →", "Back to home →")

# ---------- about ----------
k("ab.title", "FAQ — 尚贤", "FAQ — Shangxian")
k("ab.desc", "尚贤智能体常见问题：免费怎么算、数据去哪、用哪一家模型、怎么申请试用额度。", "Shangxian FAQ: how free works, where your data goes, which models are used, and how to apply for trial credit.")
k("ab.eyebrow", "FAQ", "FAQ")
k("ab.h1", "常见问题", "Frequently asked questions")
k("ab.intro", "免费怎么算、数据去哪、怎么申请试用额度 —— 这里一次说清。", "How free works, where your data goes, how to apply for trial credit — answered here.")
k("ab.vision", "AI 重构万物，老师本应走在时代前面，却常成为商业盈利的目标。尚贤智能体把备课、批改、教务交给 AI，不靠收割老师运转，让老师专注真正重要的事：教今天的学生与 AI 打交道。",
  "AI is reshaping everything. Teachers ought to be leading the way, yet they often end up as targets for commercial profit. Shangxian hands lesson prep, grading and admin to the AI agent and runs without making money off teachers, so teachers can focus on what really matters: teaching today's students how to engage with AI.")
k("ab.who.h", "谁在做", "Who runs this")
k("ab.who.b", "澳门尚贤智启科技有限公司。", "Shangxian Zhiqi Technology Co., Ltd. (Macao).")
k("ab.what.h", "是什么", "What it is")
k("ab.what.b", "尚贤智能体是一个给老师用的教学智能体：备课、批改、教务。对老师免费开放，面向全球，首站港澳；界面支持简体中文、繁体中文与英文。",
  "Shangxian is a teaching agent for teachers: lesson prep, grading and admin. Free for teachers worldwide, starting with Hong Kong and Macao; the interface supports Simplified Chinese, Traditional Chinese and English.")
k("ab.why.h", "为什么对老师免费", "Why it is free for teachers")
k("ab.why.b", "应用本身对老师不收钱，也不设积分。token 由老师自带（BYOK），或由赞助池代付；教育机构的私有化部署为付费服务。",
  "The app itself costs nothing for teachers and has no credits. Tokens are either brought by the teacher (BYOK) or paid by the sponsorship pool; private deployment for education institutions is a paid service.")
k("ab.about.h", "关于尚贤智能体", "About Shangxian")
k("ab.f1.q", "免费是真的免费吗？", "Is \"free\" really free?")
k("ab.f1.a", "是 —— 对老师免费：应用不收钱，不设积分，没有到期日。token 按「自带 API Key」或「申请试用额度」两种方式解决。教育机构的私有化部署为付费服务（另行报价与签约），不影响老师个人使用。",
  "Yes — free for teachers: the app charges nothing, has no credits, and never expires. Tokens go two ways: bring your own API key or apply for trial credit. Private deployment for education institutions is a paid service (quoted and contracted separately); it does not affect individual teachers' free use.")
k("ab.f2.q", "为什么不设积分、也没有到期日？", "Why no credits and no expiry date?")
k("ab.f2.a", "成本模型不同：应用不加价，token 由老师自付或赞助池代付。所以不需要用积分墙控制成本，也不需要一张逼你续费的时间表。",
  "The cost model is different: no markup on the app, and tokens are paid by the teacher or by the sponsorship pool. So we need no credit wall to control cost — and no deadline to push you into renewing.")
k("ab.f3.q", "我的数据会去哪里？", "Where does my data go?")
k("ab.f3.a", "本站是静态介绍页，不收集你的信息。产品内的数据处理以产品中的说明为准。自带 API Key 时，请求直接发给你选的模型厂商。建议不要把学生的个人信息贴进任何 AI 工具。",
  "This site is a static introduction page and collects nothing about you. Data handling inside the product is described in the product itself. With your own API key, requests go straight to the model vendor you chose. Please don't paste students' personal data into any AI tool.")
k("ab.f4.q", "用哪一家模型？", "Which model do you use?")
k("ab.f4.a", "自带 API Key 时，由你自己选；用试用额度的，由赞助池决定。", "With your own API key, you choose. With trial credit, the sponsorship pool decides.")
k("ab.f5.q", "现在有真实用户的案例吗？", "Do you have real user cases yet?")
k("ab.f5.a", "还没有可以公开的案例。我们不放编造的证言和数字 —— 产品可以当场下载试用，好用与否你自己判断。",
  "Not yet — there are no public cases. We don't publish invented testimonials or numbers. The product can be downloaded and tried right now; judge it yourself.")
k("ab.f6.q", "学校或科组想统一开通，怎么联系？", "Our school or department wants to roll it out — how do we reach you?")
k("ab.f6.a", "写信到联系邮箱，注明学校、人数与需求。", "Write to the contact email with the school name, number of teachers and what you need.")
k("ab.f7.q", "怎么申请试用额度？", "How do I apply for trial credit?")
k("ab.f7.a", "看教程第二步，填写申请表。人工审核，通过后发放。", "See step 2 of the guide and fill in the application form. A human reviews it; credit is granted once approved.")
k("ab.f8.q", "学校或机构想私有化部署，收费吗？", "Is private deployment for a school or institution paid?")
k("ab.f8.a", "教育机构的私有化部署为付费服务（另行报价与签约），不影响老师个人免费使用。想了解方案，请写信到联系邮箱，注明学校/机构、人数与需求。",
  "Private deployment for education institutions is a paid service, quoted and contracted separately; it does not affect individual teachers' free use. To discuss a plan, write to the contact email with your school or institution, number of users and needs.")
k("ab.contact.h", "联系我们", "Contact us")
k("ab.contact.b", "写信给我们。", "Write to us.")
k("ab.contact.btn", "写信给我们", "Write to us")
k("ab.back", "回首页 →", "Back to home →")

Z = {key: v[0] for key, v in T.items()}
i18n = {"zh-Hant": {}, "en": {}}
for key, (zh, en) in T.items():
    i18n["zh-Hant"][key] = cc.convert(zh)
    i18n["en"][key] = en

CORP = "https://corp.shangxian.ai/"
# (href, 文案键, 页面 id, 是否外链)
NAV = [("index.html", "nav.home", "index", False), ("guide.html", "nav.guide", "guide", False),
       ("about.html", "nav.faq", "about", False)]
TITLE = {"index": "index.title", "guide": "guide.title", "transparency": "tr.title", "about": "ab.title"}
DESC = {"index": "index.desc", "guide": "guide.desc", "transparency": "tr.desc", "about": "ab.desc"}


def el(tag, key, cls=None):
    c = ' class="%s"' % cls if cls else ""
    return '<%s%s data-i18n="%s">%s</%s>' % (tag, c, key, Z[key], tag)


ICONS = {
    "prep": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/>',
    "grade": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>',
    "admin": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>',
    "free": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>',
    "key": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 7a2 2 0 012 2m4 0a6 6 0 01-7.743 5.743L11 17H9v2H7v2H4a1 1 0 01-1-1v-2.586a1 1 0 01.293-.707l5.964-5.964A6 6 0 1121 9z"/>',
    "gift": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v13m0-13V6a2 2 0 112 2h-2zm0 0V5.5A2.5 2.5 0 109.5 8H12zm-7 4h14M5 12a2 2 0 110-4h14a2 2 0 110 4M5 12v7a2 2 0 002 2h10a2 2 0 002-2v-7"/>',
    "ledger": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 17v-2m3 2v-4m3 4v-6m2 10H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>',
    "company": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/>',
    "shield": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/>',
    "play": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>',
    "book": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"/>',
    "chat": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z"/>',
    "help": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.228 9c.549-1.165 2.03-2 3.772-2 2.21 0 4 1.343 4 3 0 1.4-1.278 2.575-3.006 2.907-.542.104-.994.54-.994 1.093m0 3h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>',
    "mail": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/>',
}


def icon(name):
    return ('<svg width="24" height="24" fill="none" stroke="currentColor" viewBox="0 0 24 24" '
            'aria-hidden="true">%s</svg>') % ICONS[name]


TITLE_DECO = ('<div class="title-decoration" aria-hidden="true"><svg viewBox="0 0 120 4" '
              'xmlns="http://www.w3.org/2000/svg"><path d="M0,2 Q30,0 60,2 T120,2" stroke="#0F1C3F" '
              'stroke-width="2" fill="none" opacity="0.3"/></svg></div>')


def deco():
    return (
        '<div class="ink-bg" aria-hidden="true"></div>\n'
        '<div class="ink-dot dot-1" aria-hidden="true"></div>\n'
        '<div class="ink-dot dot-2" aria-hidden="true"></div>\n'
        '<div class="ink-dot dot-3" aria-hidden="true"></div>\n'
        '<div class="ink-dot dot-4" aria-hidden="true"></div>\n'
        '<div class="ink-seal seal-1" aria-hidden="true"></div>\n'
        '<div class="ink-seal seal-2" aria-hidden="true"></div>\n'
        '<div class="bamboo-texture bamboo-1" aria-hidden="true"></div>\n'
        '<div class="bamboo-texture bamboo-2" aria-hidden="true"></div>'
    )


def nav_item(href, key, pid, ext, active):
    if ext:
        return ('<a href="%s" class="nav-link is-external" target="_blank" rel="noopener">'
                '<span data-i18n="%s">%s</span><span class="ext-arrow" aria-hidden="true">↗</span>'
                '<span class="sr-only" data-i18n="nav.ext">%s</span></a>') % (href, key, Z[key], Z["nav.ext"])
    cur = ' aria-current="page"' if pid == active else ""
    return '<a href="%s" class="nav-link" data-i18n="%s"%s>%s</a>' % (href, key, cur, Z[key])


def nav_links(active):
    return "\n      ".join(nav_item(href, key, pid, ext, active) for href, key, pid, ext in NAV)


def footer_links():
    out = []
    for href, key, pid, ext in NAV:
        if ext:
            out.append('<a href="%s" target="_blank" rel="noopener">'
                       '<span data-i18n="%s">%s</span><span class="ext-arrow" aria-hidden="true">↗</span>'
                       '<span class="sr-only" data-i18n="nav.ext">%s</span></a>' % (href, key, Z[key], Z["nav.ext"]))
        else:
            out.append('<a href="%s" data-i18n="%s">%s</a>' % (href, key, Z[key]))
    return "\n          ".join(out)


def logo(extra=""):
    cls = "logo" + ((" " + extra) if extra else "")
    return ('<a class="%s" href="index.html"><span class="logo-icon" aria-hidden="true"></span>'
            '<span data-i18n="brand">%s</span></a>') % (cls, Z["brand"])


ICON_WIN = '<svg class="dl-ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M0 3.45 9.75 2.1v9.45H0zM10.95 1.95 24 0v11.55H10.95zM0 12.75h9.75v9.45L0 20.55zM10.95 12.75H24V24l-13.05-1.8z"/></svg>'
ICON_MAC = '<svg class="dl-ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>'


def dl_menu(btn_cls, key="nav.product", wrap_cls=""):
    cls = "dl-menu" + ((" " + wrap_cls) if wrap_cls else "")
    return (
        '<span class="%s">'
        '<button type="button" class="%s" data-i18n="%s">%s</button>'
        '<span class="dl-panel" role="menu">'
        '<a role="menuitem" href="#" class="dl-item">' + ICON_WIN + '<span data-i18n="dl.windows">%s</span></a>'
        '<a role="menuitem" href="#" class="dl-item">' + ICON_MAC + '<span data-i18n="dl.mac">%s</span></a>'
        '</span></span>'
    ) % (cls, btn_cls, key, Z[key], Z["dl.windows"], Z["dl.mac"])


def header(active):
    return (
        '<header class="navbar">\n'
        '  <div class="container navbar-content">\n'
        '    %s\n'
        '    <nav class="nav-menu" aria-label="Primary">\n      %s\n    </nav>\n'
        '    <div class="nav-actions">\n'
        '      <div class="lang" role="group" aria-label="語言 / Language">\n'
        '        <button type="button" data-lang="zh-Hans">简</button>\n'
        '        <button type="button" data-lang="zh-Hant">繁</button>\n'
        '        <button type="button" data-lang="en">EN</button>\n'
        '      </div>\n'
        '      %s\n'
        '      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" '
        'aria-label="打开菜单 / Menu"><span class="menu-bars" aria-hidden="true"></span></button>\n'
        '    </div>\n'
        '  </div>\n'
        '</header>'
    ) % (logo(), nav_links(active), dl_menu("btn btn-primary btn-sm", "nav.product", "nav-cta"))


def mobile_menu(active):
    # 菜单必须放在 header 之外：.navbar 有 backdrop-filter，会成为 position:fixed 的包含块，
    # 放在里面会导致全屏遮罩被限制在导航条高度内。
    return (
        '<div class="mobile-menu" id="mobile-menu" hidden>\n'
        '  <div class="mobile-menu-panel" role="dialog" aria-modal="true" aria-label="菜单 / Menu">\n'
        '    <div class="mobile-menu-header">\n'
        '      %s\n'
        '      <button class="menu-close" type="button" aria-label="关闭菜单 / Close">✕</button>\n'
        '    </div>\n'
        '    <nav class="mobile-menu-nav" aria-label="Mobile">\n      %s\n      </nav>\n'
        '    %s\n'
        '  </div>\n'
        '</div>'
    ) % (logo(), nav_links(active), dl_menu("btn btn-primary btn-block"))


def footer():
    return (
        '<footer class="footer">\n'
        '  <div class="container">\n'
        '    <div class="footer-content">\n'
        '      <div class="footer-section">\n'
        '        %s\n'
        '        <p data-i18n="footer.tag">%s</p>\n'
        '      </div>\n'
        '      <div class="footer-section">\n'
        '        <nav class="footer-nav" aria-label="Footer">\n'
        '          %s\n'
        '        </nav>\n'
        '      </div>\n'
        '      <div class="footer-section">\n'
        '        <p class="footer-co" data-i18n="footer.company">%s</p>\n'
        '        <p><span data-i18n="footer.contact_label">%s</span>：'
        '<span data-sx-email data-i18n="footer.todo">%s</span></p>\n'
        '        <p><span data-i18n="footer.address_label">%s</span>：'
        '<span data-sx-address data-i18n="footer.todo">%s</span></p>\n'
        '        <p><span data-i18n="footer.xhs_label">%s</span>：'
        '<span data-i18n="footer.xhs_val">%s</span></p>\n'
        '        <p><span data-i18n="footer.tt_label">%s</span>：'
        '<span data-i18n="footer.tt_val">%s</span></p>\n'
        '      </div>\n'
        '    </div>\n'
        '    <div class="footer-bottom">\n'
        '      <p data-i18n="footer.rights">%s</p>\n'
        '    </div>\n'
        '  </div>\n'
        '</footer>'
    ) % (logo("logo-light"), Z["footer.tag"], footer_links(),
         Z["footer.company"], Z["footer.contact_label"], Z["footer.todo"],
         Z["footer.address_label"], Z["footer.todo"],
         Z["footer.xhs_label"], Z["footer.xhs_val"], Z["footer.tt_label"], Z["footer.tt_val"],
         Z["footer.rights"])


def shell(page_id, active, main_html):
    return (
        '<!DOCTYPE html>\n'
        '<html lang="zh-Hans" data-page="%s">\n'
        '<head>\n'
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '  <title>%s</title>\n'
        '  <meta name="description" content="%s" data-i18n-desc="%s">\n'
        '  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700'
        '&family=Noto+Serif+SC:wght@400;500;600;700&display=swap">\n'
        '  <link rel="stylesheet" href="assets/style.css">\n'
        '</head>\n'
        '<body>\n'
        '<a class="skip-link" href="#main">跳到正文</a>\n'
        '%s\n'
        '%s\n'
        '%s\n'
        '<main id="main">\n%s\n</main>\n'
        '%s\n'
        '<script src="assets/site.js"></script>\n'
        '</body>\n'
        '</html>\n'
    ) % (page_id, Z[TITLE[page_id]], Z[DESC[page_id]], DESC[page_id], deco(), header(active),
         mobile_menu(active), main_html, footer())


def sec_head(badge_key, title_key, title_id=None, sub_key=None):
    tid = ' id="%s"' % title_id if title_id else ""
    out = [
        '<div class="sec-head fade-in-up">',
        '  <div class="section-badge" data-i18n="%s">%s</div>' % (badge_key, Z[badge_key]),
        '  <h2 class="section-title" data-i18n="%s"%s>%s</h2>' % (title_key, tid, Z[title_key]),
        '  ' + TITLE_DECO,
    ]
    if sub_key:
        out.append('  <p class="section-subtitle" data-i18n="%s">%s</p>' % (sub_key, Z[sub_key]))
    out.append('</div>')
    return "\n".join(out)


def page_head(badge_key, title_key, sub_key=None):
    out = [
        '  <div class="page-head">',
        '    <div class="container">',
        '      <div class="sec-head fade-in-up">',
        '        <div class="section-badge" data-i18n="%s">%s</div>' % (badge_key, Z[badge_key]),
        '        <h1 class="section-title page-title" data-i18n="%s">%s</h1>' % (title_key, Z[title_key]),
        '        ' + TITLE_DECO,
    ]
    if sub_key:
        out.append('        <p class="section-subtitle" data-i18n="%s">%s</p>' % (sub_key, Z[sub_key]))
    out += ['      </div>', '    </div>', '  </div>']
    return "\n".join(out)


def icon_card(icon_name, h_key, b_key):
    return (
        '        <article class="card product-card fade-in-up">\n'
        '          <div class="product-icon-wrapper"><div class="product-icon">%s</div>'
        '<div class="icon-glow"></div></div>\n'
        '          <h3 class="product-title" data-i18n="%s">%s</h3>\n'
        '          <p class="product-description" data-i18n="%s">%s</p>\n'
        '          <div class="card-pattern"></div>\n'
        '        </article>\n'
    ) % (icon(icon_name), h_key, Z[h_key], b_key, Z[b_key])


def numbered_card(num, icon_name, h_key, b_key):
    return (
        '        <article class="card product-card fade-in-up">\n'
        '          <div class="product-number">%s</div>\n'
        '          <div class="product-icon-wrapper"><div class="product-icon">%s</div>'
        '<div class="icon-glow"></div></div>\n'
        '          <h3 class="product-title" data-i18n="%s">%s</h3>\n'
        '          <p class="product-description" data-i18n="%s">%s</p>\n'
        '          <div class="card-pattern"></div>\n'
        '        </article>\n'
    ) % (num, icon(icon_name), h_key, Z[h_key], b_key, Z[b_key])


def note_card(num, key):
    return (
        '        <article class="card product-card note-card fade-in-up">\n'
        '          <div class="product-number">%s</div>\n'
        '          <p class="product-description" data-i18n="%s">%s</p>\n'
        '        </article>\n'
    ) % (num, key, Z[key])


def skill_card(slug):
    return (
        '          <div class="skill-chip">\n'
        '            <h3 class="skill-name" data-i18n="skill.%s.h">%s</h3>\n'
        '            <p class="skill-desc" data-i18n="skill.%s.b">%s</p>\n'
        '          </div>\n'
    ) % (slug, Z["skill.%s.h" % slug], slug, Z["skill.%s.b" % slug])


def skills_marquee():
    cards = "".join(skill_card(s[0]) for s in SKILLS)
    return (
        '        <div class="marquee-track">\n'
        '          <div class="marquee-group">\n%s          </div>\n'
        '          <div class="marquee-group marquee-clone" aria-hidden="true">\n%s          </div>\n'
        '        </div>\n'
    ) % (cards, cards)


def row_card(dt_key, dd_html):
    return (
        '      <div class="card row-card fade-in-up">\n'
        '        <dt data-i18n="%s">%s</dt>\n'
        '        <dd>%s</dd>\n'
        '      </div>\n'
    ) % (dt_key, Z[dt_key], dd_html)


def step_card(num, h_key, body_html, step_id=None):
    sid = ' id="%s"' % step_id if step_id else ""
    badge = '        <div class="product-number">%s</div>\n' % num if num else ''
    return (
        '      <li class="card step-card fade-in-up"%s>\n'
        '%s'
        '        <div class="step-body">\n'
        '          <h2 class="step-title" data-i18n="%s">%s</h2>\n%s'
        '        </div>\n'
        '      </li>\n'
    ) % (sid, badge, h_key, Z[h_key], body_html)


# ================= index =================
index_main = (
    '  <section class="hero">\n'
    '    <div class="container hero-grid">\n'
    '      <div class="hero-content fade-in-up">\n'
    '        <p class="eyebrow" data-i18n="home.eyebrow">%s</p>\n'
    '        <h1 class="hero-title"><span class="u" data-i18n="home.h1">%s</span></h1>\n'
    '        <div class="brush-divider" aria-hidden="true"></div>\n'
    '        <p class="hero-slogan" data-i18n="home.slogan">%s</p>\n'
    '        <div class="hero-buttons center">\n'
    '          %s\n'
    '        </div>\n'
    '      </div>\n'
    '      <figure class="hero-art fade-in-up">\n'
    '        <img src="assets/dashboard.png" width="1879" height="1212" alt="%s" data-i18n-alt="hero.alt" decoding="async" fetchpriority="high">\n'
    '      </figure>\n'
    '    </div>\n'
    '    <div class="hero-decoration" aria-hidden="true"><svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">'
    '<path d="M20,50 Q50,20 80,50 T20,50" fill="none" stroke="#0F1C3F" stroke-width="2" stroke-dasharray="5,3"/></svg></div>\n'
    '  </section>\n\n'
    '  <section class="section section-tint" aria-labelledby="scenes-h">\n'
    '    <div class="container">\n'
    '      %s\n'
    '      <div class="cards cards-3">\n%s      </div>\n'
    '      <p class="fineprint" data-i18n="home.scenes.note">%s</p>\n'
    '    </div>\n'
    '  </section>\n\n'
    '  <section class="section" aria-labelledby="how-h">\n'
    '    <div class="container">\n'
    '      %s\n'
    '      <div class="how-grid">\n'
    '        <div class="how-box fade-in-up">\n'
    '          <div class="how-step">\n'
    '            <div class="how-num">01</div>\n'
    '            <div class="how-body">\n'
    '              <h3 class="how-h" data-i18n="home.how.1h">%s</h3>\n'
    '              <p class="how-b" data-i18n="home.how.1b">%s</p>\n'
    '            </div>\n'
    '          </div>\n'
    '          <div class="how-step">\n'
    '            <div class="how-num">02</div>\n'
    '            <div class="how-body">\n'
    '              <h3 class="how-h" data-i18n="home.how.2h">%s</h3>\n'
    '              <p class="how-b" data-i18n="home.how.2b">%s</p>\n'
    '            </div>\n'
    '          </div>\n'
    '          <div class="how-step">\n'
    '            <div class="how-num">03</div>\n'
    '            <div class="how-body">\n'
    '              <h3 class="how-h" data-i18n="home.how.3h">%s</h3>\n'
    '              <p class="how-b" data-i18n="home.how.3b">%s</p>\n'
    '            </div>\n'
    '          </div>\n'
    '        </div>\n'
    '        <figure class="how-art fade-in-up">\n'
    '          <picture>\n'
    '            <source srcset="assets/shangxian-hero-en.webp" type="image/webp">\n'
    '            <img src="assets/shangxian-hero-en.png" width="1200" height="900" alt="%s" data-i18n-alt="how.alt" loading="lazy" decoding="async">\n'
    '          </picture>\n'
    '        </figure>\n'
    '      </div>\n'
    '      <p class="more"><a class="text-link" href="guide.html" data-i18n="home.how.link">%s</a></p>\n'
    '    </div>\n'
    '  </section>\n\n'
    '  <section class="section section-tint" aria-labelledby="skills-h">\n'
    '    <div class="container">\n'
    '      %s\n'
    '      <div class="marquee fade-in-up">\n'
    '%s'
    '      </div>\n'
    '      <p class="more"><a class="text-link" href="guide.html" data-i18n="home.skills.link">%s</a></p>\n'
    '    </div>\n'
    '  </section>\n\n'
    '  <section class="cta-band">\n'
    '    <div class="container cta-in fade-in-up">\n'
    '      <h2 class="section-title" data-i18n="home.end.h2">%s</h2>\n'
    '      <p data-i18n="home.end.b">%s</p>\n'
    '      <div class="hero-buttons center">\n'
    '        %s\n'
    '        <a class="btn btn-outline-light" href="about.html#deploy" data-i18n="home.end.link">%s</a>\n'
    '      </div>\n'
    '    </div>\n'
    '  </section>'
) % (
    Z["home.eyebrow"], Z["home.h1"], Z["home.slogan"], dl_menu("btn btn-primary", "home.cta"),
    Z["hero.alt"],
    sec_head("home.scenes.kicker", "home.scenes.h2", "scenes-h"),
    "".join(numbered_card("0%d" % i, name, "home.scene%d.h" % i, "home.scene%d.b" % i)
            for i, name in ((1, "prep"), (2, "grade"), (3, "admin"))),
    Z["home.scenes.note"],
    sec_head("home.how.kicker", "home.how.h2", "how-h"),
    Z["home.how.1h"], Z["home.how.1b"], Z["home.how.2h"], Z["home.how.2b"], Z["home.how.3h"], Z["home.how.3b"],
    Z["how.alt"],
    Z["home.how.link"],
    sec_head("home.skills.kicker", "home.skills.h2", "skills-h", "home.skills.sub"),
    skills_marquee(),
    Z["home.skills.link"],
    Z["home.end.h2"], Z["home.end.b"], dl_menu("btn btn-light", "home.cta"), Z["home.end.link"],
)

# ================= guide =================
def example(n):
    return (
        '          <div class="example"><span class="label" data-i18n="guide.ex%d.label">%s</span>'
        '<p data-i18n="guide.ex%d.q">%s</p></div>\n'
        % (n, Z["guide.ex%d.label" % n], n, Z["guide.ex%d.q" % n])
    )


def rule(n):
    return '            <li data-i18n="guide.s4.%d">%s</li>\n' % (n, Z["guide.s4.%d" % n])


guide_step1 = (
    '          <p data-i18n="guide.s1.b">%s</p>\n'
) % (Z["guide.s1.b"],)

guide_step2 = (
    '          <p data-i18n="guide.s2.b">%s</p>\n'
    '          <div class="opt">\n'
    '            <h3 data-i18n="guide.s2.a.h">%s</h3>\n'
    '            <p data-i18n="guide.s2.a.b">%s</p>\n'
    '            <p class="tip" data-i18n="guide.s2.a.tip">%s</p>\n'
    '          </div>\n'
    '          <div class="opt">\n'
    '            <h3 data-i18n="guide.s2.b.h">%s</h3>\n'
    '            <p data-i18n="guide.s2.b.b">%s</p>\n'
    '            <div class="btn-row">\n'
    '              <a class="btn btn-primary btn-sm" href="#" data-sx-apply data-i18n="guide.s2.btn">%s</a>\n'
    '              <span class="todo-note" data-sx-todo data-i18n="guide.s2.todo">%s</span>\n'
    '            </div>\n'
    '          </div>\n'
) % (Z["guide.s2.b"], Z["guide.s2.a.h"], Z["guide.s2.a.b"], Z["guide.s2.a.tip"],
     Z["guide.s2.b.h"], Z["guide.s2.b.b"], Z["guide.s2.btn"], Z["guide.s2.todo"])

guide_step3 = (
    '          <p data-i18n="guide.s3.b">%s</p>\n'
    '          <div class="examples">\n%s          </div>\n'
) % (Z["guide.s3.b"], "".join(example(i) for i in range(1, 4)))

guide_step4 = (
    '          <ul class="feature-list">\n%s          </ul>\n'
) % "".join(rule(i) for i in range(1, 5))


guide_main = (
    '%s\n'
    '  <div class="container content">\n'
    '    <ol class="steps">\n%s%s%s%s    </ol>\n'
    '    <p class="more"><a class="text-link" href="about.html" data-i18n="guide.next.link">%s</a></p>\n'
    '  </div>'
) % (
    page_head("guide.eyebrow", "guide.h1", "guide.intro"),
    step_card("01", "guide.s1.h", guide_step1),
    step_card("02", "guide.s2.h", guide_step2, "token"),
    step_card("03", "guide.s3.h", guide_step3),
    step_card("", "guide.s4.h", guide_step4),
    Z["guide.next.link"],
)

# ================= transparency =================
tr_main = (
    '%s\n'
    '  <div class="container content">\n'
    '    <p class="stance" data-i18n="tr.stance">%s</p>\n'
    '    <dl class="rows">\n%s%s%s    </dl>\n'
    '    <h2 class="sub-h" data-i18n="tr.l.h">%s</h2>\n'
    '    <p class="lead" data-i18n="tr.l.b">%s</p>\n'
    '    <div class="card table-card fade-in-up">\n'
    '      <table class="table">\n'
    '        <thead><tr>\n'
    '          <th data-i18n="tr.table.h1">%s</th>\n'
    '          <th data-i18n="tr.table.h2">%s</th>\n'
    '          <th data-i18n="tr.table.h3">%s</th>\n'
    '          <th data-i18n="tr.table.h4">%s</th>\n'
    '          <th data-i18n="tr.table.h5">%s</th>\n'
    '        </tr></thead>\n'
    '        <tbody><tr><td colspan="5" class="empty" data-i18n="tr.table.empty">%s</td></tr></tbody>\n'
    '      </table>\n'
    '    </div>\n'
    '    <div class="card cta-card fade-in-up">\n'
    '      <h2 class="sub-h" data-i18n="tr.c.h">%s</h2>\n'
    '      <p data-i18n="tr.c.b">%s</p>\n'
    '      <div class="btn-row"><a class="btn btn-primary btn-sm" href="#" data-sx-mailto '
    'data-i18n="tr.c.btn">%s</a></div>\n'
    '    </div>\n'
    '    <p class="more"><a class="text-link" href="index.html" data-i18n="tr.back">%s</a></p>\n'
    '  </div>'
) % (
    page_head("tr.eyebrow", "tr.h1", "tr.intro"),
    Z["tr.stance"],
    row_card("tr.p.h", '<p data-i18n="tr.p.b">%s</p>' % Z["tr.p.b"]),
    row_card("tr.m.h", '<p data-i18n="tr.m.b">%s</p>' % Z["tr.m.b"]),
    row_card("tr.s.h", '<p data-i18n="tr.s.b">%s</p>' % Z["tr.s.b"]),
    Z["tr.l.h"], Z["tr.l.b"],
    Z["tr.table.h1"], Z["tr.table.h2"], Z["tr.table.h3"], Z["tr.table.h4"], Z["tr.table.h5"], Z["tr.table.empty"],
    Z["tr.c.h"], Z["tr.c.b"], Z["tr.c.btn"], Z["tr.back"],
)

# ================= about =================
def faq(n, anchor=None):
    aid = ' id="%s"' % anchor if anchor else ""
    return (
        '      <details class="card faq-item fade-in-up"%s><summary data-i18n="ab.f%d.q">%s</summary>'
        '<p class="ans" data-i18n="ab.f%d.a">%s</p></details>\n'
        % (aid, n, Z["ab.f%d.q" % n], n, Z["ab.f%d.a" % n])
    )


about_who_dd = (
    '<p data-i18n="ab.who.b">%s</p>\n'
    '        <dl class="kv">\n'
    '          <div><dt data-i18n="footer.address_label">%s</dt>'
    '<dd><span data-sx-address data-i18n="footer.todo">%s</span></dd></div>\n'
    '          <div><dt data-i18n="footer.contact_label">%s</dt>'
    '<dd><span data-sx-email data-i18n="footer.todo">%s</span></dd></div>\n'
    '          <div><dt data-i18n="footer.xhs_label">%s</dt>'
    '<dd><span data-i18n="footer.xhs_val">%s</span></dd></div>\n'
    '          <div><dt data-i18n="footer.tt_label">%s</dt>'
    '<dd><span data-i18n="footer.tt_val">%s</span></dd></div>\n'
    '        </dl>'
) % (Z["ab.who.b"], Z["footer.address_label"], Z["footer.todo"], Z["footer.contact_label"], Z["footer.todo"],
     Z["footer.xhs_label"], Z["footer.xhs_val"], Z["footer.tt_label"], Z["footer.tt_val"])

about_main = (
    '%s\n'
    '  <div class="container content">\n'
    '    <div class="faq">\n%s    </div>\n'
    '    <h2 class="sub-h" data-i18n="ab.about.h">%s</h2>\n'
    '    <p class="lead" data-i18n="ab.vision">%s</p>\n'
    '    <dl class="rows">\n%s%s%s    </dl>\n'
    '    <div class="card cta-card fade-in-up">\n'
    '      <h2 class="sub-h" data-i18n="ab.contact.h">%s</h2>\n'
    '      <p data-i18n="ab.contact.b">%s</p>\n'
    '      <div class="btn-row"><a class="btn btn-primary btn-sm" href="#" data-sx-mailto '
    'data-i18n="ab.contact.btn">%s</a></div>\n'
    '    </div>\n'
    '    <p class="more"><a class="text-link" href="index.html" data-i18n="ab.back">%s</a></p>\n'
    '  </div>'
) % (
    page_head("ab.eyebrow", "ab.h1", "ab.intro"),
    "".join(faq(i) for i in range(1, 8)) + faq(8, "deploy"),
    Z["ab.about.h"],
    Z["ab.vision"],
    row_card("ab.who.h", about_who_dd),
    row_card("ab.what.h", '<p data-i18n="ab.what.b">%s</p>' % Z["ab.what.b"]),
    row_card("ab.why.h", '<p data-i18n="ab.why.b">%s</p>' % Z["ab.why.b"]),
    Z["ab.contact.h"], Z["ab.contact.b"], Z["ab.contact.btn"], Z["ab.back"],
)

# ---------- write HTML ----------
PAGES = {
    "index.html": ("index", "index", index_main),
    "guide.html": ("guide", "guide", guide_main),
    "transparency.html": ("transparency", "transparency", tr_main),
    "about.html": ("about", "about", about_main),
}
for fn, (page_id, active, main) in PAGES.items():
    (ROOT / fn).write_text(shell(page_id, active, main), encoding="utf-8")

# ---------- write site.js ----------
site_js = (
    "/* 尚贤智能体 — 静态站。上线前把下面三项填好（留空会显示「待填」/ 链接禁用）。 */\n"
    "window.SX_CONFIG = {\n"
    "  productUrl: \"https://enterprise.quseit.com/\",\n"
    "  applyFormUrl: \"\",   // TODO: Google Form 申请表单链接\n"
    "  contactEmail: \"ceo@shangxian.ai\",\n"
    "  address: \"澳门氹仔明德大马路澳门大学聚贤楼1楼1010室（澳门大学创新创业中心入驻公司）\"\n"
    "};\n\n"
    "window.SX_I18N = " + json.dumps(i18n, ensure_ascii=False, indent=1) + ";\n\n"
    """(function () {
  "use strict";
  document.documentElement.classList.add("js");
  var CONFIG = window.SX_CONFIG || {};
  var I18N = window.SX_I18N || {};
  var PAGE = document.documentElement.getAttribute("data-page") || "index";
  var LANGS = ["zh-Hans", "zh-Hant", "en"];
  var nodes = Array.prototype.slice.call(document.querySelectorAll("[data-i18n]"));
  var altNodes = Array.prototype.slice.call(document.querySelectorAll("[data-i18n-alt]"));
  var descNode = document.querySelector("meta[data-i18n-desc]");
  nodes.forEach(function (n) { n.setAttribute("data-zh", n.innerHTML); });
  altNodes.forEach(function (n) { n.setAttribute("data-alt-zh", n.getAttribute("alt") || ""); });
  var PAGE_KEY = { index: "index", guide: "guide", transparency: "tr", about: "ab" };
  var origTitle = document.title;
  var origDesc = descNode ? descNode.getAttribute("content") : "";

  function trim(s) { return (s || "").replace(/^\\s+|\\s+$/g, ""); }

  function applyConfig() {
    var email = trim(CONFIG.contactEmail);
    var addr = trim(CONFIG.address);
    var form = trim(CONFIG.applyFormUrl);
    Array.prototype.forEach.call(document.querySelectorAll("[data-sx-email]"), function (el) {
      if (email) el.textContent = email;
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-sx-address]"), function (el) {
      if (addr) el.textContent = addr;
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-sx-mailto]"), function (a) {
      if (email) { a.setAttribute("href", "mailto:" + email); a.classList.remove("is-todo"); }
      else { a.setAttribute("href", "#"); a.classList.add("is-todo"); }
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-sx-apply]"), function (a) {
      if (form) {
        a.setAttribute("href", form);
        a.setAttribute("target", "_blank");
        a.setAttribute("rel", "noopener");
        a.classList.remove("is-todo");
      } else {
        a.setAttribute("href", "#");
        a.classList.add("is-todo");
      }
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-sx-todo]"), function (el) {
      el.hidden = !!form;
    });
  }

  function apply(lang) {
    document.documentElement.lang = lang;
    nodes.forEach(function (n) {
      var key = n.getAttribute("data-i18n");
      var v = lang === "zh-Hans" ? n.getAttribute("data-zh") : (I18N[lang] && I18N[lang][key]);
      if (typeof v === "string") n.innerHTML = v;
    });
    var dict = I18N[lang];
    var pk = PAGE_KEY[PAGE] || PAGE;
    document.title = (dict && dict[pk + ".title"]) || origTitle;
    if (descNode) descNode.setAttribute("content", (dict && dict[pk + ".desc"]) || origDesc);
    altNodes.forEach(function (n) {
      var akey = n.getAttribute("data-i18n-alt");
      var av = lang === "zh-Hans" ? n.getAttribute("data-alt-zh") : (dict && dict[akey]);
      if (typeof av === "string") n.setAttribute("alt", av);
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-lang]"), function (b) {
      b.setAttribute("aria-pressed", String(b.getAttribute("data-lang") === lang));
    });
    applyConfig();
  }

  function detect() {
    var q = "";
    try { q = new URLSearchParams(location.search).get("lang") || ""; } catch (e) {}
    if (LANGS.indexOf(q) !== -1) return q;
    var saved = "";
    try { saved = localStorage.getItem("sx-lang") || ""; } catch (e) {}
    if (LANGS.indexOf(saved) !== -1) return saved;
    return "en";
  }

  apply(detect());
  Array.prototype.forEach.call(document.querySelectorAll("[data-lang]"), function (b) {
    b.addEventListener("click", function () {
      var l = b.getAttribute("data-lang");
      try { localStorage.setItem("sx-lang", l); } catch (e) {}
      apply(l);
    });
  });

  /* ---------- 移动端菜单 ---------- */
  var menu = document.getElementById("mobile-menu");
  var toggle = document.querySelector(".menu-toggle");
  var closeBtn = document.querySelector(".menu-close");
  function setMenu(open) {
    if (!menu || !toggle) return;
    menu.hidden = !open;
    toggle.setAttribute("aria-expanded", String(open));
    document.body.classList.toggle("menu-open", open);
  }
  if (toggle) toggle.addEventListener("click", function () { setMenu(menu.hidden); });
  if (closeBtn) closeBtn.addEventListener("click", function () { setMenu(false); if (toggle) toggle.focus(); });
  if (menu) {
    menu.addEventListener("click", function (e) { if (e.target === menu) setMenu(false); });
    Array.prototype.forEach.call(menu.querySelectorAll("a"), function (a) {
      a.addEventListener("click", function () { setMenu(false); });
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && menu && !menu.hidden) { setMenu(false); if (toggle) toggle.focus(); }
  });

  /* ---------- 滚动淡入 ---------- */
  var items = Array.prototype.slice.call(document.querySelectorAll(".fade-in-up"));
  var reduce = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  if (reduce || !("IntersectionObserver" in window)) {
    items.forEach(function (n) { n.classList.add("visible"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("visible"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -6% 0px", threshold: 0.05 });
    items.forEach(function (n) { io.observe(n); });
  }
})();
""")

(ROOT / "assets" / "site.js").write_text(site_js, encoding="utf-8")

print("written:", sorted(p.name for p in ROOT.iterdir()))
print("keys:", len(T))
