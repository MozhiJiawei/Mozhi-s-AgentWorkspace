# Mozhi's Agent Workspace

<p align="center">
  <strong>从偶现的 AI 灵光一闪，<br>到稳定的 Agent 生产力。</strong>
</p>

<p align="center">
  <a href="https://docs.haohaoxiaoyu.top/">文档站</a>
  ·
  <a href="./docs/workspace/getting-started.md">快速开始</a>
  ·
  <a href="#已注册-skills">Skills</a>
  ·
  <a href="./docs/workspace/concepts.md">核心概念</a>
</p>

<p align="center">
  <img alt="docs" src="https://img.shields.io/badge/docs-VitePress-2ea44f">
  <img alt="skills" src="https://img.shields.io/badge/skills-submodules-blue">
  <img alt="gate" src="https://img.shields.io/badge/gate-pre--commit-orange">
  <img alt="workspace" src="https://img.shields.io/badge/workspace-agent--ready-24292f">
</p>

可复用的 Agent skills 工作区，用来沉淀高质量技术规划、软件开发和日常工作技能。

Mozhi's Agent Workspace 把来源理解研究、交互式 HTML 报告生成、论文 PDF 解析、Issue 跟进、邮件发送和架构画图等 skills 组织到同一个可维护、可发布、可校验的工作区里。

| 架构目标 | 说明 |
| --- | --- |
| 贴合工作场景 | 面向真实产出深度定制 PPT 风格、论文推荐算法和日常流程，让 Agent 交付更贴近工作现场、可以直接复用。 |
| 编排与技能分离 | Workspace 负责编排、文档和门禁；Skill 仓库保持独立开发，按统一 manifest、依赖复核和文档规范持续演进。 |
| Runtime 无关 | 不绑定单一 Agent Runtime，Skill 能力以通用约定沉淀；当前暂仅支持 Codex，计划适配 OpenClaw 等主流运行环境。 |

## 从这里开始

| 我想要... | 入口 |
| --- | --- |
| 使用已有 skill | [已注册 Skills](#已注册-skills) |
| 理解工作区模型 | [核心概念](./docs/workspace/concepts.md) |
| 运行文档站 | [文档服务器](./docs/operations/docs-server.md) |
| 接入或维护 skill | [Skill 子仓协议](./docs/reference/skill-repo-protocol.md) |
| 检查仓库健康状态 | [Pre-Commit Gates](./docs/operations/pre-commit-gates.md) |

## 快速开始

```powershell
git submodule update --init --recursive
npm install
npm run docs:dev
python scripts/pre_commit_gate.py
```

本地文档站地址：

```text
http://127.0.0.1:5173/
```

## 仓库结构

```text
.
|-- AGENTS.md          # agent 可读的 skill 注册表和使用约束
|-- README.md          # 面向人类读者的 GitHub 入口
|-- .codex/            # Codex 原生子 agent 的主仓级配置
|-- deploy/            # 资料服务器、统一网关和服务部署
|-- docs/              # 主仓文档和统一文档站
|-- skills/            # skill 子仓；每个 skill 拥有自己的文档
|-- scripts/           # 主仓检查脚本和文档编排脚本
`-- .tmp/              # runs 保存默认临时工作；retained 保存用户指定的长期本地工作
```

## 文档模型

这个工作区遵循一条边界：

```text
主仓负责：
- 工作区协议
- 文档服务器
- Skills
- 依赖与文档门禁

Skill 子仓负责：
- 使用说明
- 示例
- 限制
- 排障
- 依赖验证
```

统一文档站把这些内容聚合到同一个发布面里，但不会让主仓变成每个 skill 正文的权威来源。

## 已注册 Skills

完整索引由文档服务器从各 skill 子仓生成；当前已接入的 skill 包括：

| Skill | 用途 |
| --- | --- |
| `aurora-tun-bypass` | 直接维护 Aurora Slim 官方「绕过应用」名单，预演并备份配置，重连后核对进程直连规则。 |
| `ppt-deep-search` | 先由用户确认来源，再抓取或解析材料，交付 Source Understanding HTML 报告。 |
| `web-article-capture` | 抓取网页正文文本和原始正文图片，生成下游可复用的 source package。 |
| `html-report-gen` | 从论文、技术文档或解析材料制作可滚动阅读的 HTML 分析报告。 |
| `create-single-page-tech-report` | 根据论文、技术新闻、访谈或文案制作和修订一页可编辑的中文 PowerPoint，用原图或自绘技术图讲清问题、方法与证据。 |
| `grobid-docling-pdf` | 将论文或技术 PDF 解析成结构化 XML 和图表图片。 |
| `gh-issue-comment-monitor` | 增量监控 GitHub Issue 评论。 |
| `send-qq-email` | 通过 QQ 邮箱 SMTP 发送或 dry-run 邮件，并生成快照。 |

普通技术汇报交付 HTML 报告。明确要求可编辑 `.pptx` 时使用 PowerPoint 生成流程，一页技术汇报使用 `create-single-page-tech-report`。

## Skill Prompt 示例

下面这些 prompt 可以作为快速入口。完整说明仍以各 skill 子仓自己的文档为准。

### `skills/aurora-tun-bypass`

- `请用 aurora-tun-bypass 把梦幻西游加入 Aurora 官方绕过应用，先核对进程名并预演，备份后写入，保留已有名单和网站。`
- `请核对 Aurora 官方绕过名单和当前生效的进程直连规则，只检查，不修改配置。`

### `skills/gh-issue-comment-monitor`

- `请检查 MozhiJiawei/Mozhi-s-AgentWorkspace#3 有没有新的 issue 评论，只处理上次之后的新回复。`
- `请读取这个 GitHub Issue 的最新 5 条评论，并在处理完成后更新本地 checkpoint。`

### `skills/html-report-gen`

- `请根据这篇论文制作可滚动阅读的 HTML 技术报告，用原图解释主要机制、实验结果和适用范围。`
- `请把这份 Markdown 分析做成中文 HTML 报告，实测目录跳转和图表交互，交付 index.html、AST.md 和本地资源。`

### `skills/create-single-page-tech-report`

- `请把这篇论文按问题、方法、效果整理成一页中文技术洞察 PPT，优先使用论文原图，并交付可编辑 PPTX、预览图和校验摘要。`
- `请把这份技术发布材料做成一页事件快报，用一句话标题总结事件，突出量化结果，并在底部给出面向技术决策者的洞察启示。`
- `请根据这份没有配图的技术提纲做一页可编辑的中文 PPT，画出关键机制，让听众看懂方案解决了什么问题。`

### `skills/ppt-deep-search`

- `请对这篇论文做 PPT深度研究。先让我确认研究来源，再交付 Source Understanding HTML 报告。`
- `请基于这些材料进行 PPT深度研究。确认拟使用的来源后，交付可打开的 index.html、AST.md 和相对路径资源。`

### `skills/web-article-capture`

- `请使用 web-article-capture 抓取这些网页的正文和正文图片，把 source package 写到 .tmp/runs/<run-id>/web-article-capture/。`
- `请把这篇官方博客渲染后的正文、图表和原始图片链接整理成 source.md，并运行 validate_capture_package.py 校验。`

### `skills/grobid_pdf_skill`

- `请解析这篇论文 PDF，输出结构化 XML 和图表图片索引，用于后续分析。`
- `请把这篇论文 PDF 的正文、引用、参考文献、图和表整理成 agent 可消费的结构化结果。`

### `skills/send-qq-email`

- `请用 QQ 邮箱 SMTP dry-run 一封测试邮件，并把 .eml 快照写到 .tmp/runs/<run-id>/send-qq-email/。`
- `请检查我的 QQ 邮箱 SMTP 环境变量是否齐全，不要真实发送邮件。`

## 维护

资料服务器的文档站、统一网关和CCN任务服务部署统一由`deploy/resource-server/`维护；服务器只接收本仓生成的发布包，不直接维护部署源码。

```powershell
python deploy/resource-server/scripts/release.py deploy --component docs --output-dir .tmp/runs/<run-id>/release
```

修改 skill 资料前，先阅读 [文档架构需求](./docs/documentation-architecture-requirements.md)。其中的 `Skill 资料页面要求` 定义 `能力展示`、`使用方式`、`依赖说明`、`架构概览` 四个必选页面的写作要求，也是 Agent 补写或审查资料时的参考入口。

提交仓库改动前，运行统一门禁：

```powershell
python scripts/pre_commit_gate.py
```

该入口会编排文档漂移检查、skill 依赖复核检查、注册表检查和 README prompt 示例覆盖检查。准备提交时不要绕过它单独挑选检查项。

接入带 Codex 原生子 agent 的 skill 时，先运行 `python scripts/check_codex_agents_config.py --update`，由脚本把子仓 `.codex/agents/*.toml` 同步到主仓 `.codex/config.toml`，再运行统一门禁。

## 原则

- Skill 文档留在对应 skill 子仓。
- 主仓文档只解释工作区级协议和入口。
- 默认工作产物写入本次 `.tmp/runs/<run-id>/`；只有用户明确指定某项长期工作时，才直接使用 `.tmp/retained/<work-name>/`，同一工作不同时使用两者。
- 文档站是统一发布面，不是第二份正文来源。
- 每次提交前都应通过统一 pre-commit gate。
