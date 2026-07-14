# 🐢 GameTurtleSoup · 海龟汤

> 让 AI Agent 当你的海龟汤主持人，在阴影里陪你揭开血淋淋的真相。

一套专为「海龟汤」（情境推理游戏）设计的 AI Agent 技能包集合，面向 OpenClaw / Claude 等技能系统。它通过独创的**双 Agent 信息隔离架构**，让一位有血有肉的主持人负责演绎氛围，一位冷酷的裁判负责逻辑判定，两者互不接触，从机制上杜绝剧透。

一碗汤端上来，真相藏在汤底。你只负责问，是或不是。

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Skills](https://img.shields.io/badge/Skills-3-orange)
![License](https://img.shields.io/badge/skill--creator-Apache%202.0-green)

---

## 🚧 为什么主持人和裁判必须分开

让 AI 来当海龟汤主持人，最容易踩两个坑，而它们恰好是传统单 Agent 玩法的老毛病：

- **坑一：主持人自己漏题。** 一个 Agent 同时握着汤面和汤底，对话越拉越长，上下文里堆满真相碎片，它迟早会「嘴漏」——把关键信息不知不觉揉进台词，玩家还没提问就被剧透一脸。玩着玩着就没悬念了。
- **坑二：主持人幻觉乱答。** 单 Agent 自己判是非，没有客观裁判盯着。一旦对话疲劳或上下文污染，它可能给出与真相矛盾的「是 / 否」：玩家明明猜错了它说「是」，明明猜对了它说「不是」。游戏逻辑一旦崩坏，后面全盘作废。

本项目的解法不是「在提示词里叮嘱它别漏」，而是**物理隔离**——主持人和裁判是两个独立 Agent，互不接触：

| | 传统单 Agent | 本项目双 Agent |
|---|---|---|
| 谁持真相 | 主持人自己 | 只有裁判（`game_master.py`） |
| 谁判是非 | 主持人自己 | 独立裁判 LLM，`temperature=0` |
| 漏题风险 | 上下文越长越容易漏 | 主持人根本没有答案，想漏也漏不了 |
| 幻觉风险 | 疲劳后可能乱判 | 是非不在主持人手里，它无权回答对错 |
| 玩家自由度 | 受限于主持人理解力 | 任意自然语言提问，裁判语义匹配 |

主持人只做两件事：把裁判的 YES / NO / IRRELEVANT 翻译成有人味的台词，以及在解锁线索时撒一点气味、温度、光线的感官作料。**对错由裁判说了算，氛围由主持人来演。** 于是玩家可以随便问、自由问（高自由度），而游戏逻辑始终被一个不掺感情的裁判兜着（不崩坏）。这才是让 AI 海龟汤既好玩、又不会翻车的关键。

---

## ✨ 项目特色

1. **🎭 双 Agent 信息隔离**：主持人绝不接触谜题答案，裁判绝不接触角色演绎。判定全部由脚本完成，主持人只负责润色输出，从根本上杜绝主持人「嘴漏」剧透。
2. **🌅 末日三问机制**：创新的新手辅助系统。每道汤开局先公布三个布尔底层设定（世界观、人类、生死），帮玩家迅速锁定推理范围，告别无头苍蝇式提问。
3. **🧠 LLM 动态线索判定**：基于 `trigger_condition` 的语义判断，玩家提问无需命中硬编码关键词。裁判 AI 理解自然语言即可解锁对应线索。
4. **📦 JSON 驱动的题库系统**：谜题完全数据化，结构清晰。解构师 Agent 可把任意故事自动解构为配置表并一键注入题库，题库可持续生长。
5. **🖋️ 沉浸式角色演绎**：主持人有完整人设、情感基调与感官渲染规则，回复简短如刀，给你紧张、刺激、又甜蜜的推理体验。

---

## 📁 目录结构

```text
GameTurtleSoup/
├── fannygolden/                    # 芬妮·戈尔登：海龟汤游戏主持人技能
│   ├── SKILL.md                     # 技能定义（人设、游戏流程、工具注册）
│   ├── scripts/
│   │   ├── game_master.py           # 游戏裁判引擎（调用 LLM 做逻辑判定）
│   │   └── skill_add_soup.py        # 谜题数据库写入工具
│   └── references/
│       └── soup_database.json       # 谜题题库（当前含 8 道谜题）
│
├── soup-deconstructor/             # 海龟汤解构师技能
│   ├── SKILL.md                     # 技能定义
│   └── references/
│       ├── schema.md                # JSON Schema 规范（含末日三问字段）
│       └── templates.md             # 按题材分类的 clue 拆解模板
│
├── skill-creator/                   # 技能创建器（Anthropic 官方工具，Apache 2.0）
│   ├── SKILL.md
│   ├── scripts/
│   │   ├── init_skill.py            # 初始化新技能目录
│   │   ├── package_skill.py         # 打包技能为 .skill 文件
│   │   └── quick_validate.py        # 快速校验技能
│   ├── references/
│   │   ├── workflows.md
│   │   └── output-patterns.md
│   └── LICENSE.txt                  # Apache License 2.0
│
├── _temp_soup.json                  # 临时谜题文件（解构师生成后供注入工具读取）
└── 安装方式.txt                     # 安装说明
```

---

## 🚀 快速开始

### 1. 环境配置

需要 Python 3.8 及以上，并安装 `requests` 依赖：

```bash
pip install requests
```

随后配置大模型 API 环境变量（裁判 Agent 需要调用轻量级 LLM）：

| 变量名 | 作用 | 默认值 |
|--------|------|--------|
| `OPENAI_API_KEY` | 大模型 API 密钥 | 无（必填） |
| `OPENAI_API_BASE` | API 基础 URL | `https://api.openai.com/v1` |
| `JUDGE_MODEL` | 裁判模型名称 | `gpt-3.5-turbo`（推荐 DeepSeek 等高性价比模型） |

Windows PowerShell 示例：

```powershell
$env:OPENAI_API_KEY="sk-你的密钥"
$env:OPENAI_API_BASE="https://api.deepseek.com/v1"
$env:JUDGE_MODEL="deepseek-chat"
```

### 2. 安装技能

把整个 `GameTurtleSoup` 目录放入 OpenClaw 的技能安装目录即可：

- `fannygolden` 作为**游戏 Agent**，OpenClaw 会读取其 `SKILL.md` 加载主持人。
- `soup-deconstructor` 作为**录入工具 Agent**，用于批量生成并注入新谜题。
- `skill-creator` 用于辅助开发新的技能包（可选）。

安装完成后，直接对 Agent 发起对话，游戏就会开始。

### 3. 开局第一碗汤

在终端进入 `fannygolden` 目录，先做一次脱机测试，确认裁判引擎跑通：

```bash
# 开始游戏，拿到汤面
python scripts/game_master.py --action start

# 判定玩家的提问，返回 YES / NO / IRRELEVANT
python scripts/game_master.py --action judge --question "女人是不是听不见？"

# 查看当前进度
python scripts/game_master.py --action status
```

回到对话界面，对主持人说一句「玩个海龟汤」，她会带你入场。

---

## 🎭 三大技能模块

### 1. fannygolden · 芬妮·戈尔登（海龟汤主持人）

一位金发的、充满偶像做派、俏皮傲娇的「女友」型主持人，称呼玩家为**分析员**，同时是精英阶层家族的大小姐。她在阴影中引导你揭开血淋淋的真相。

- **触发词**：海龟汤、玩个推理游戏、悬疑游戏、情境推理、海龟汤主持人
- **双 Agent 架构**：
  - **主持人 Agent**（当前会话）：负责演绎、宣判、渲染氛围，绝不直接接触谜题答案。
  - **裁判 Agent**：由 `game_master.py` 调用轻量级 LLM，负责逻辑判定。
- **信息隔离原则**：主持人绝对不可直接接触谜题答案，所有判定由脚本完成，主持人只负责润色输出。
- **注册工具** `add_soup_to_database`：把 AI 生成的新谜题 JSON 写入并合并到 `soup_database.json`。

她有自己的演绎规则。YES 时赞赏却阴冷，暗示离深渊更近；NO 时遗憾、轻微嘲弄，指出方向错误；IRRELEVANT 时冷漠、不耐烦，警告不要浪费时间。解锁线索时她会愉悦，增加气味、温度、光线等感官细节。回复控制在 50 字以内，禁绝一切 AI 感。

### 2. soup-deconstructor · 海龟汤解构师

把用户提供的原始海龟汤故事（汤面加汤底），自动解构为符合游戏状态机逻辑的 JSON 配置表。

- **触发词**：解构海龟汤、海龟汤JSON、海龟汤配置、海龟汤剧本生成、生成汤底
- **工作流**：
  1. **提炼基础信息与世界观**：生成标题、难度、汤面、汤底、通关寄语，并依据汤底判定末日三问。
  2. **核心逻辑拆分**：把真相拆成 2 到 6 个线索，每个线索带 `trigger_condition`。复杂故事拆 5 到 6 个，简单故事拆 2 到 4 个。
  3. **生成 soup_id**：格式 `{genre}_{3位序号}`，如 `hospital_001`。
  4. **执行入库**：先把 JSON 写入 `_temp_soup.json`，再调用 `add_soup_to_database` 工具读取、合并、写回数据库。
  5. **档案管理员播报**：注入成功后用冷静、仪式感的口吻说「新档案已封存。这道汤现在已经可以供主持人随机抽取了。」

### 3. skill-creator · 技能创建器

来自 Anthropic 官方的 skill-creator，采用 Apache License 2.0。它辅助你创建新的 AI Agent 技能包，提供初始化、校验、打包能力。

- **init_skill.py**：初始化一个全新的技能目录骨架。
- **quick_validate.py**：快速校验技能结构是否合规。
- **package_skill.py**：把技能打包成 `.skill` 文件，便于分发。

---

## 🎮 游戏流程与玩法

### 完整一局游戏

```bash
# 1. 开场：返回汤面文本与当前状态
python scripts/game_master.py --action start [--soup-id "soup_1"]

# 2. 玩家提问：返回判定结果与线索解锁
python scripts/game_master.py --action judge --question "玩家的问题"

# 3. 查看状态：返回已解锁线索列表与进度百分比
python scripts/game_master.py --action status

# 4. 揭晓真相：当所有核心线索解锁后，返回完整真相
python scripts/game_master.py --action reveal

# 5. 重置游戏：开始新一局
python scripts/game_master.py --action reset
```

`judge` 命令的返回结构：

```json
{
  "result": "YES|NO|IRRELEVANT",
  "hit_clue_id": "clue_x 或 null",
  "unlocked_narrative": "解锁的线索描述（如有）"
}
```

主持人拿到这个判定结果后，会用自己的口吻润色回复。她不会复述脚本输出，而是把 YES、NO、IRRELEVANT 翻译成符合人设的情绪与氛围。

### 🌅 末日三问（新手友好）

当玩家提问包含「末日三问」或「世界观加人类加死」等关键词时，主持人会**直接公布三条底层设定**，无需调用 LLM 判定：

| 问题 | 字段 | true 含义 | false 含义 |
|------|------|-----------|-----------|
| 这是正常世界吗 | `normal_world` | 正常现实 | 含科幻 / 奇幻 / 超自然 |
| 主角是人类吗 | `human_protagonist` | 主角是人 | 动物 / 物品 / 非人类 |
| 有人死了吗 | `anyone_dead` | 有人死亡 | 无人死亡 |

这三问是新手的第一根拐杖。它把无穷的可能性收窄成一个可推理的舞台，让你从合理的方向切入，而不是在虚无里乱撞。

---

## 📋 谜题数据结构

每道汤都是一个 JSON 对象，关键字段如下：

| 字段 | 类型 | 说明 |
|------|------|------|
| `soup_id` | string | 谜题 ID，格式 `{genre}_{3位序号}`，如 `hospital_001` |
| `title` | string | 中文标题，5 字以内，带悬念 |
| `difficulty` | string | `简单` / `中等` / `困难` |
| `soup_face` | string | 汤面描述，悬疑感强，不暴露真相 |
| `truth` | string | 汤底客观真相，精炼完整 |
| `victory_narrative` | string | 通关寄语，20 至 30 字，有文学性 |
| `doomsday_three` | object | 末日三问，三个布尔值（见下） |
| `core_clues` | array | 核心线索 ID 数组，全部解锁即通关 |
| `clues` | object | 每个线索含 `name` 与 `trigger_condition` |

末日三问的三个布尔字段：

| 字段 | true | false |
|------|------|-------|
| `normal_world` | 正常现实 | 含科幻 / 奇幻 / 超自然 |
| `human_protagonist` | 主角是人 | 非人类 |
| `anyone_dead` | 有人死亡 | 无人死亡 |

注意，末日三问依据**汤底**（`truth`）判定，而非汤面（`soup_face`）的表象。

一个最小示例：

```json
{
  "logic_001": {
    "title": "半根火柴",
    "difficulty": "简单",
    "soup_face": "沙漠深处躺着一具男尸，手里捏着半根折断的火柴。周围没有别人的足迹。怎么死的？",
    "truth": "他和朋友坐热气球飞过沙漠，漏气下坠，扔光东西还得抽签决定谁跳下去。他抽中那半根短火柴，从高空坠落摔死。",
    "victory_narrative": "死神在万米高空抛下了那半根残木，而他伸手接住了命运。",
    "doomsday_three": {
      "normal_world": true,
      "human_protagonist": true,
      "anyone_dead": true
    },
    "core_clues": ["clue_1", "clue_2"],
    "clues": {
      "clue_1": {
        "name": "高空坠落",
        "trigger_condition": "玩家猜测死者是从高空（如飞机、热气球）掉下来摔死的，所以周围才没有足迹。"
      },
      "clue_2": {
        "name": "抽签规则",
        "trigger_condition": "玩家猜测这半根火柴是用来抽签的，死者抽中了死签。"
      }
    }
  }
}
```

---

## 📚 题库一览

`soup_database.json` 当前收录 8 道谜题，覆盖古风、经典、逻辑、民俗、末日、犯罪、心理、家庭等题材：

| soup_id | 标题 | 难度 | 题材 | 核心线索数 |
|---------|------|------|------|------------|
| `gufeng_001` | 盛夏之寒 | 中等 | 古风命案 | 3 |
| `classic_001` | 海鸥肉 | 困难 | 经典海龟汤 | 3 |
| `logic_001` | 半根火柴 | 简单 | 逻辑推理 | 2 |
| `transfer_001` | 转运珠 | 困难 | 民俗悬疑 | 4 |
| `monster_001` | 枪声之后 | 困难 | 末日怪物 | 4 |
| `anchor_001` | 完美现场 | 困难 | 犯罪推理 | 5 |
| `mental_001` | 归家 | 困难 | 心理惊悚 | 6 |
| `doll_001` | 布偶之殇 | 困难 | 家庭悲剧 | 6 |

想加新汤？把你的故事丢给解构师，它会自动生成配置表并注入题库。

---

## 🏗️ 技术架构

### 双 Agent 与信息隔离

整套系统的核心是一堵墙：**主持人不碰答案，裁判不碰演绎**。

```text
玩家提问
   │
   ▼
┌─────────────┐    调用脚本     ┌─────────────┐
│  主持人 Agent │ ────────────▶ │  裁判 Agent  │
│  (fannygolden)│                │ (game_master) │
│  演绎 / 氛围  │ ◀──────────── │  逻辑判定    │
└─────────────┘   返回判定结果   └─────────────┘
   │                                  │
   │  只看到判定结果                  │  只看到题库与问题
   │  看不到 truth                    │  不做人设演绎
   ▼                                  ▼
给玩家的润色回复                    YES / NO / IRRELEVANT
```

主持人 Agent 永远拿不到 `truth` 字段，它只接收裁判返回的判定结果与解锁描述。这意味着即便主持人的提示词被审查，也不会泄露答案。判定逻辑全部沉淀在 `game_master.py` 与题库 JSON 里，可审计、可复现。

> 关于「为什么必须分开」的完整说明（漏题、幻觉乱答、自由度与不崩坏），见[上文开篇](#-为什么主持人和裁判必须分开)。

### LLM 动态线索判定

每条线索带一个 `trigger_condition`，是一段写给裁判 AI 的自然语言判断标准，例如「玩家猜测死者是从高空掉下来摔死的」。裁判 LLM 拿到玩家问题后，逐条比对 trigger_condition，判定是否命中。无需硬编码关键词，玩家怎么问都行，只要语义对上就解锁。

---

## ⚙️ 环境变量配置

裁判 Agent 通过标准 OpenAI 兼容接口调用 LLM，可接 OpenAI、DeepSeek 等任意兼容服务：

| 变量名 | 作用 | 默认值 | 必填 |
|--------|------|--------|------|
| `OPENAI_API_KEY` | 大模型 API 密钥 | 无 | ✅ |
| `OPENAI_API_BASE` | API 基础 URL | `https://api.openai.com/v1` | 否 |
| `JUDGE_MODEL` | 裁判模型名称 | `gpt-3.5-turbo` | 否 |

裁判只做是非判定，对模型能力要求不高，推荐用高性价比模型控制成本。

---

## 📄 许可证

- `skill-creator/`：Apache License 2.0（来自 Anthropic 官方，详见 `skill-creator/LICENSE.txt`）
- `fannygolden/` 与 `soup-deconstructor/`：本项目自有模块，未附带独立许可证文件。如需商用或二次分发，请先联系作者确认。

---

## 🙏 致谢

- 海龟汤（Turtle Soup）这一情境推理游戏形式，感谢无数网友与推理社区的创作与传承。
- `skill-creator` 模块来自 Anthropic 官方开源工具，按 Apache 2.0 协议引入。
- 感谢所有为题库贡献故事与测试反馈的玩家。

愿你在这碗汤里，尝到推理的快感，也尝到人心的温度。
