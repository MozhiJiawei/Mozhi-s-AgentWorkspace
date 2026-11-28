# 快速开始

使用这个 workspace 的正确方式，不是记住一组脚本命令，而是让 Agent Runtime 认识它，然后用自然语言把任务交给 Agent。

这个 workspace 会把 skills、文档、门禁和临时产物约定组织在一起，让 Agent 知道“有哪些能力可用”“什么时候该组合哪些能力”“产物应该放在哪里”。

## 1. 配置 Agent Runtime

### 1.1 Codex

Codex 当前是本 workspace 的主要运行入口。

推荐接入方式：

1. 克隆本仓库并初始化 skill submodules。

   ```powershell
   git clone https://github.com/MozhiJiawei/Mozhi-s-AgentWorkspace.git
   cd Mozhi-s-AgentWorkspace
   git submodule update --init --recursive
   ```

2. 在 Codex App 中选择“使用现有文件夹”。
3. 添加刚刚克隆的 `Mozhi-s-AgentWorkspace` 目录作为 workspace。
4. 进入 workspace 后，让 Codex 先阅读仓库约定，再开始具体任务。

Codex 会通过以下文件认识 workspace：

- `AGENTS.md`：workspace 级 agent 指令、skill 暴露规则和使用约束。
- `README.md`：面向人类读者的仓库入口。
- `skills/*/SKILL.md`：每个 skill 的能力说明和触发规则。
- `skills/*/docs.manifest.yml`：每个 skill 暴露给文档站的说明入口。

首次进入后，可以先这样问：

```text
请先阅读这个 workspace 的 README.md 和 AGENTS.md，告诉我当前有哪些 skills，以及它们分别适合什么场景。
```

### 1.2 OpenClaw

当前尚未提供 OpenClaw 接入流程。请使用本页的 Codex 接入步骤；OpenClaw 适配仍在计划中。

## 2. 依赖配置

首次使用某个 skill 前，不需要自己先研究怎么装依赖。更合理的方式是让 Agent 阅读对应 skill 的依赖说明，运行依赖检查，并根据检查结果把环境处理到可用。

如果你准备使用某个 skill，再这样问：

```text
我要使用 ppt-deep-search，请先阅读它的依赖说明，运行依赖检查；如果缺依赖，请直接帮我处理到可用。
```

各 skill 的依赖说明入口：

| Skill | 依赖说明 |
| --- | --- |
| `aurora-tun-bypass` | [依赖说明](/skills/aurora-tun-bypass/dependencies) |
| `ppt-deep-search` | [依赖说明](/skills/ppt-deep-search/dependencies) |
| `html-report-gen` | 初始接入，运行 `python skills/html-report-gen/verify_dependencies.py` 检查离线测试材料。[依赖说明](/skills/html-report-gen/dependencies) |
| `create-single-page-tech-report` | [依赖说明](/skills/create-single-page-tech-report/dependencies) |
| `web-article-capture` | [依赖说明](/skills/web-article-capture/dependencies) |
| `grobid-docling-pdf` | [依赖说明](/skills/grobid_pdf_skill/dependencies) |
| `gh-issue-comment-monitor` | [依赖说明](/skills/gh-issue-comment-monitor/dependencies) |
| `send-qq-email` | [依赖说明](/skills/send-qq-email/dependencies) |

## 3. 使用方式

使用时，不需要先决定“我要调哪个脚本”。你只需要描述想完成的任务，Agent 会根据场景判断要不要调用一个或多个 skills。

下面的示例按“典型场景、典型 Prompt、预期调用的 Skills、预期产物”组织。

### 3.1 从 PDF 论文生成 HTML 报告

你已有一篇论文 PDF，希望直接生成可滚动阅读的中文技术报告。明确要求可编辑 `.pptx` 时使用 PowerPoint 生成流程，一页技术汇报使用 `create-single-page-tech-report`。

Prompt 示例：

- `请解析这篇论文 PDF，再用论文原图解释主要机制与实验结果，生成可滚动阅读的中文 HTML 技术报告。`

预期调用的 Skills：

- `grobid-docling-pdf`
- `html-report-gen`

预期产物：

- 论文结构化 XML 和图表图片索引
- `html-report-gen/index.html`、`AST.md`、相对路径资源和浏览器实测结果

### 3.2 从网页或已有文档生成 HTML 报告

你已有新闻、网页或文字材料，希望用 HTML 报告讲清关键变化及其证据。

Prompt 示例：

- `请用这份 Markdown 材料制作可滚动阅读的中文 HTML 业务报告，说明关键判断和来源。`
- `请把这个仓库的分析结果整理成一份 HTML 技术报告，交付浏览器可打开的目录及实测结果。`

预期调用的 Skills：

- `html-report-gen`
- 网页需要抓取正文或原图时，使用 `web-article-capture`

预期产物：

- `html-report-gen/index.html`、`AST.md`、相对路径资源和浏览器实测结果

### 3.3 PPT 深度研究

你希望先确认要研究的来源，再理解技术方法、可用图表和证据边界。即使来源已经给定，Agent 也会先请你确认拟使用的来源，确认后开始抓取或解析。

材料就绪后，负责深搜的 Agent 会将它们交给无继承上下文的 `source_understanding_report_writer` 子 Agent。该角色按 `html-report-gen` 制作报告，完成独立中文文案审校和浏览器实测，再将产物交回深搜 Agent，由它向你交付。

Prompt 示例：

- `请对这篇论文做 PPT深度研究。先让我确认来源，再交付 Source Understanding HTML 报告。`
- `请基于这些材料进行 PPT深度研究，先让我确认来源。交付可从目录打开的 HTML 报告、大纲和相对路径资源。`

预期调用的 Skills：

- `ppt-deep-search`
- 根据来源类型使用 `grobid-docling-pdf` 或 `web-article-capture`
- `html-report-gen`

预期产物：

- 来源确认和抓取或解析结果
- 同一工作根目录下 `html-report-gen/` 中的 `index.html`、`AST.md`、相对路径资源和浏览器实测结果。报告交付后研究流程结束。

### 3.4 GitHub Issue 跟进

典型场景：你需要跟进某个 GitHub Issue，但不想每次重复读取完整讨论历史。

Prompt 示例：

- `请检查 MozhiJiawei/Mozhi-s-AgentWorkspace#3 有没有新的 issue 评论，只处理上次之后的新回复。`
- `请读取这个 GitHub Issue 的最新 5 条评论，并在处理完成后更新本地 checkpoint。`

预期调用的 Skills：

- `gh-issue-comment-monitor`

预期产物：

- 本轮新增评论
- updates 文件
- checkpoint 状态
- 对新回复的摘要或后续处理建议

### 3.5 QQ 邮箱发邮件

典型场景：你希望 Agent 帮你组织邮件内容，并通过 QQ 邮箱发送。

Prompt 示例：

- `请用 QQ 邮箱 SMTP dry-run 一封测试邮件，并把 .eml 快照写到 .tmp/runs/<run-id>/send-qq-email/。`
- `请检查我的 QQ 邮箱 SMTP 环境变量是否齐全，不要真实发送邮件。`

预期调用的 Skills：

- `send-qq-email`

预期产物：

- `.eml` 邮件快照
- 发送结果
- SMTP 配置检查结果
- 邮件主题、正文和收件人记录

### 3.6 Aurora TUN 进程绕过

典型场景：ChatGPT 等应用必须继续走 Aurora 的 TUN 全局代理，但游戏或本地应用需要按进程直连。

Prompt 示例：

- `请用 aurora-tun-bypass 把梦幻西游排除在 Aurora 的 TUN 全局代理外，但保留 ChatGPT 走代理；先识别进程名，再备份并修改规则。`
- `请只检查 Aurora 当前的 TUN 进程直连规则，不要修改配置。`

预期调用的 Skills：

- `aurora-tun-bypass`

预期产物：

- 脱敏路由检查结果
- 加密候选配置
- 写入前时间戳备份
- 摘要与 round-trip 校验结果
