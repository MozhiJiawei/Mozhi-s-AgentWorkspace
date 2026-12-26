# AGENTS.md

本文件只保存 skills 的暴露说明和使用约束，不保存仓库说明。

当任务涉及修改仓库代码、调整目录结构、更新工程约定或处理非 skill 内容时，agent 应先阅读 `README.md`。

## 临时工作区与正式工作区

```text
.tmp/
├── runs/
│   └── <run-id>/   # 一次用户工作的临时根目录
│       └── <skill-or-producer>/   # 按需组织，非强制
└── retained/
    └── <work-name>/   # 用户明确指定的长期本地工作根目录
```

- 默认使用 `.tmp/runs/<run-id>/` 作为一次性工作根目录；仅在需要生成产物时创建。`<run-id>` 固定采用 `YYYYMMDD-HHmmss-<任务标题>`，时间取目录首次创建时的北京时间（`Asia/Shanghai`），如 `20260909-153000-查找临时目录命名要求`。
- 任务标题优先读取当前 Codex 会话的真实标题：先读取环境变量 `CODEX_THREAD_ID`，再调用 `mcp__codex_app__read_thread`（`threadId` 传入该值，`turnLimit: 1`、`includeOutputs: false`），使用返回的 `thread.title`。不得根据 `list_threads` 的排序、`active` 状态或工作目录猜测当前会话。
- 标题保留中文和有意义的技术名称，不翻译成英文缩写；仅做文件名所需清理：将 Windows 非法字符 `\ / : * ? " < > |` 和控制字符替换为 `-`，去掉首尾空白及末尾句点。环境变量缺失、接口不可用或标题为空（含清理后为空）时，依据用户请求生成“动作 + 工作对象”的中文短标题，如“优化临时目录命名规则”；不得使用随机串、会话 ID 或 `temp`、`test`、`work` 等泛称替代任务标题。
- 同一次工作中的 Skill、Loop、子 Agent、插件和工具共用一个 run root；后续轮次、重试和恢复工作沿用已创建的目录，任务标题变化时也不自动重命名。子 Agent 直接使用父 Agent 传入的工作根目录，不按自己的会话标题另建目录。首次创建时如与另一项工作重名，在末尾依次追加 `-02`、`-03`，不得覆盖或混用已有目录。
- 只有用户明确指定长期本地工作时，才使用 `.tmp/retained/<work-name>/` 或其指定路径。`runs` 与 `retained` 不得混用；checkpoint、增量游标或恢复状态本身不构成使用 `retained` 的理由。
- 草稿、日志、下载、构建输出、中间结果及未确定保留方式的交付物，都写入当前工作根目录。内部可按 Skill 或产物类型自由组织；Skill、Loop 和工具声明的临时路径均视为其子路径。不得写入凭据。
- 修改现有代码、文档、Skill 或 Loop 时，直接修改 `.tmp/` 外的正式位置，过程产物仍留在当前工作根目录。用户要求正式保存、纳入仓库或指定输出路径时，只升格最终产物；这不代表获得提交、推送、发布或发送外部消息的授权。

## Codex Custom Agent 调用约束

- 使用 `spawn_agent` 启动 custom `agent_type` 时，不要设置 `fork_turns: "all"`；完整历史 fork 会继承父 agent 类型，不能同时选择 custom agent。
- 默认使用 `fork_turns: "none"`。启动子 Agent 时，`message` 必须显式传递工作区绝对路径、当前工作根目录绝对路径（run root 或 retained work root）、该 Agent 独占的输出路径，以及所需输入和约束；不得依赖子 Agent 猜测当前目录。
- 子 Agent 继续委派时，必须原样传递同一工作根目录，并为后代分配不互相覆盖的输出路径。如任务需要写产物却未收到工作根目录，应向父 Agent 索取，不得自行新建 run 或 retained 目录。
- 只有确实需要部分对话上下文时，才使用正整数字符串形式的有限 `fork_turns`。

## Pre-Commit Gates

- agent 每次提交代码前，都必须运行统一门禁入口：`python scripts/pre_commit_gate.py`
- 只要任一门禁失败，就不要提交，先修复失败项。
- 具体门禁项由 `scripts/pre_commit_gate.py` 统一编排；不要绕过这个入口单独挑选运行。

## PowerPoint 正文页参考线

在本工作区新建或改版 PPT 时，单页和多页的正文页都遵循 [PPT 参考线](skills/create-single-page-tech-report/references/layout.md#正文页参考线)。标题在上横线以上，正文、图表、洞察和来源全部位于上横线以下、左右及底部边界以内。可复制 `skills/create-single-page-tech-report/assets/PPT模板.pptx` 作为底稿。保留用户指定的修订范围和封面、目录、封底等专用版式。

单页技术汇报使用下方完整 Skill。其他 PPT 仅复用参考线规则，交付前运行 `python skills/create-single-page-tech-report/scripts/validate_single_page_report.py <pptx-path> --guides-only`，含专用版式时用 `--slides 3-8,10-12` 这样的实际正文页码范围。配合逐页渲染检查，不把多页稿限制成单页。

## Registered Skills

### `skills/aurora-tun-bypass`

- 加载路径：`skills/aurora-tun-bypass/SKILL.md`
- skill 名称：`aurora-tun-bypass`
- 主要用途：直接检查、备份、修改和恢复 Aurora Slim 官方「绕过应用」进程名单，重连后核对活动直连规则

当任务满足以下任一条件时，agent 应加载并使用这个 skill：

- 用户要求把游戏或应用排除在 Aurora TUN 全局或智能代理之外
- 用户要求添加、移除、迁移或验证 Aurora 官方绕过应用，或管理 `process_name` 直连项
- 用户要求检查、备份、修改或恢复 Aurora Slim 的 `box-settings.json` 进程名单
- 用户明确提到 `aurora-tun-bypass` 或 `aurora_tun_bypass.py`

使用这个 skill 时：

- 先读取 `skills/aurora-tun-bypass/SKILL.md`
- 修改真实配置前必须获得用户授权，并先 dry-run；所有候选配置、备份和日志必须写入当前工作根目录下的 `aurora-tun-bypass/`
- 直接维护 `%APPDATA%\Aurora Slim\box-settings.json` 的 `bypass_apps.excluded_processes`，按明确需求修改 `enabled`。保留网站、包名及其他设置。无需界面自动化，不使用内存注入、常驻维护器或登录启动项
- 写入后区分已保存和已生效。重连后用 `verify` 核对官方回环控制器的 `/rules`，需要检查实际流量时附加 `--connections`。找不到官方字段时停止写入
- 不要输出完整配置或连接明细，不要把用户配置、账号、节点或备份提交到仓库

### `skills/gh-issue-comment-monitor`

- 加载路径：`skills/gh-issue-comment-monitor/SKILL.md`
- skill 名称：`gh-issue-comment-monitor`
- 主要用途：监控 GitHub Issue 评论更新，只拉取相对本地 checkpoint 的最新回复，避免反复加载完整 issue 历史

当任务满足以下任一条件时，agent 应加载并使用这个 skill：

- 用户要求重新检查某个 GitHub Issue 是否有新回复
- 用户要求读取 issue 最新评论、最新回复或新增评论
- 用户要求监控、跟进、轮询某个 GitHub Issue 评论区
- 用户希望避免重复读取完整 issue 历史，只处理新评论或最新评论
- 用户明确提到 `gh-issue-comment-monitor`、`check_issue_updates.py` 或 `get_latest_comments.py`

当任务只是创建 issue、修改代码、处理 PR 评论或需要完整 issue 背景重建时，不应仅依赖这个 skill；只有在需要轻量获取 issue 评论增量时使用。

使用这个 skill 时：

- 先读取 `skills/gh-issue-comment-monitor/SKILL.md`
- 一次性检查时，checkpoint 和 updates 都写入本次 `.tmp/runs/<run-id>/gh-issue-comment-monitor/`；只有用户明确把 Issue 跟进指定为长期工作时，才改用其 `.tmp/retained/<work-name>/gh-issue-comment-monitor/`，并停止为该工作创建 run
- 优先使用该 skill 的脚本读取增量评论；只有缺少 checkpoint 或任务确实需要重建上下文时，才读取完整 issue 历史
- 只有在已成功处理返回评论后，才使用 `--update-state` 更新本地 checkpoint

### `skills/html-report-gen`

- 加载路径：`skills/html-report-gen/SKILL.md`
- skill 名称：`html-report-gen`
- 主要用途：把论文、技术文档或已解析的材料做成可滚动阅读的 HTML 分析报告，用原始图表和交互图解释方法、实验证据和适用范围。
- 普通技术汇报和 HTML 报告走本 skill。明确要求可编辑 `.pptx` 时使用 PowerPoint 生成流程，明确要求一页技术汇报时使用 `create-single-page-tech-report`。明确要求 PPT 深度研究时，先走 `ppt-deep-search` 的来源确认和处理流程。
- 先读取 `skills/html-report-gen/SKILL.md`。按该 skill 完成无继承上下文的中文审校与浏览器实测，交付 `index.html`、`AST.md` 和相对路径资源。单独使用时，产物默认写入当前工作根目录下的 `html-report-gen/`。

### `skills/create-single-page-tech-report`

- 加载路径：`skills/create-single-page-tech-report/SKILL.md`
- skill 名称：`create-single-page-tech-report`
- 主要用途：将技术论文、技术进展、新闻访谈、提纲或文案制作或修订为严格一页的可编辑中文 PowerPoint 技术洞察汇报，按材料选用原图或自绘技术图

当任务满足以下任一条件时，agent 应加载并使用这个 skill：

- 用户要求生成或修订一页式、单页或 one-slide 技术汇报 PPTX
- 用户要求把技术论文按“问题 → 方法 → 效果”压缩成一页中文技术洞察
- 用户要求制作包含一句话事件标题、量化证据和底部洞察启示的单页技术快报
- 用户明确提到 `create-single-page-tech-report` 或 `validate_single_page_report.py`

普通 HTML 汇报使用 `html-report-gen`。明确要求“PPT深度研究”或 Source Understanding 审阅时，先使用 `ppt-deep-search`。

使用这个 skill 时：

- 先读取 `skills/create-single-page-tech-report/SKILL.md`
- 草稿、渲染预览、校验日志和阶段性文件必须写入当前工作根目录下的 `create-single-page-tech-report/`
- 必须交付可编辑 `.pptx` 和渲染预览，不能只交付图片；仅当用户明确指定正式路径时才把最终文件写入仓库正式目录
- 交付前必须运行 `python skills/create-single-page-tech-report/scripts/validate_single_page_report.py <pptx-path>`，并人工复核标题语义、证据边界、字体字号、溢出、遮挡和图表清晰度

### `skills/ppt-deep-search`

- 加载路径：`skills/ppt-deep-search/SKILL.md`
- skill 名称：`ppt-deep-search`
- 主要用途：先由用户确认拟使用的来源，保留抓取与解析结果，再由独立报告子 Agent 使用 `html-report-gen` 制作滚动式 Source Understanding HTML 报告。

当任务满足以下任一条件时，agent 应加载并使用这个 skill：

- 用户明确要求进行“PPT深度研究”
- 用户明确要求基于材料先做 Source Understanding 审阅或直接提到 `ppt-deep-search`

使用这个 skill 时：

- 先读取 `skills/ppt-deep-search/SKILL.md`。向用户确认拟使用的来源，即使来源已由用户给定。确认后按输入类型完成网页抓取或论文解析。
- 来源确认、抓取与解析结果写入本次工作根目录下的 `ppt-deep-search/`。材料就绪后，深搜父级以 `fork_turns: "none"` 启动 Codex 自定义子 Agent `source_understanding_report_writer`。该角色加载 `html-report-gen`，完成报告制作、独立中文文案审校和浏览器实测，将结果回传深搜父级。深搜父级交付同一工作根下 `html-report-gen/` 中的 `index.html`、`AST.md` 和相对路径资源后结束。
- CCN 快报任务使用父级明确分配的独占任务目录作为上述两个相对路径的根，并遵循 `loops/ccn-brief-report/policy.md`。

### `skills/web-article-capture`

- 加载路径：`skills/web-article-capture/SKILL.md`
- skill 名称：`web-article-capture`
- 主要用途：使用 Codex in-app Browser 抽取网页 article/main 正文文本和原始正文图片，生成可供下游 agent 使用的紧凑 source package

当任务满足以下任一条件时，agent 应加载并使用这个 skill：

- 用户要求抓取、抽取、保存或打包网页正文内容
- 用户要求把网页文章、官方页面、博客、公告、文档页或媒体丰富页面整理成下游可引用的 source package
- 用户需要网页原始正文图片、图表、图注或图片与附近文本的对应关系
- 用户明确提到 `web-article-capture`、`validate_capture_package.py`、网页 capture package 或 `source.md`

当任务只是检索网页事实、总结少量网页信息、制作 PPT、解析 PDF、处理 GitHub Issue 或无需浏览器渲染正文和图片资产时，不应加载这个 skill。

使用这个 skill 时：

- 先读取 `skills/web-article-capture/SKILL.md`
- 若任务会产生 source package、图片、review.html、日志或调试产物，必须写入当前工作根目录下的 `web-article-capture/`
- 需要真实网页抓取时，应按 skill 说明优先使用 Codex in-app Browser；被阻断、超时或只能部分抓取时，要在 `source.md` 记录 capture mode、blocked stage 或 fallback source
- 交付前必须运行 `python skills/web-article-capture/scripts/validate_capture_package.py <output-root> --require-images when-referenced`

### `skills/grobid_pdf_skill`

- 加载路径：`skills/grobid_pdf_skill/SKILL.md`
- skill 名称：`grobid-docling-pdf`
- 主要用途：解析论文或技术 PDF，结合 GROBID 的学术文本结构与 Docling 的图表图片导出，生成可供下游 agent 理解和引用的 TEI/XML 包

当任务满足以下任一条件时，agent 应加载并使用这个 skill：

- 用户要求解析、读取、理解、结构化分析论文 PDF 或技术 PDF
- 用户要求从 PDF 中提取标题、摘要、正文、章节、引用、参考文献、图表或表格图片
- 用户希望增强 agent 对 PDF 内容的理解效果，或要求生成供后续任务使用的 XML / TEI 中间表示
- 用户要求把 PDF 中的图、表与正文引用关系整理成可追踪的结构化结果

当任务只是生成 PPT、修改代码、整理普通文档，且不需要重新解析 PDF 内容时，不应加载这个 skill；但基于论文 PDF 生成 PPT 前，可先使用该 skill 生成结构化解析结果，再交给 PPT skill 使用。

使用这个 skill 时：

- 先读取 `skills/grobid_pdf_skill/SKILL.md`
- 若任务会产生中间解析文件、导出图片、XML、校验报告或归档结果，必须写入当前工作根目录下的 `grobid-docling-pdf/`，并保留 Skill 要求的论文级结构
- 运行前应确认 GROBID 服务地址；默认使用 `http://localhost:8070`
- 对 born-digital 论文 PDF 默认不要开启 OCR；仅在扫描版 PDF 场景下按 skill 说明启用 OCR
- 交付结果时应报告最终 XML 路径、图片目录和数量、中间结果归档路径，以及校验状态

### `skills/send-qq-email`

- 加载路径：`skills/send-qq-email/SKILL.md`
- skill 名称：`send-qq-email`
- 主要用途：通过 QQ 邮箱 SMTP 发送或预演 UTF-8 纯文本 / HTML 邮件，并生成 `.eml` 快照和结构化发送结果

当任务满足以下任一条件时，agent 应加载并使用这个 skill：

- 用户要求发送、测试、预览或 dry-run QQ 邮箱邮件
- 用户要求配置、验证或排查 QQ Mail SMTP / 授权码邮件发送能力
- 用户要求生成 `.eml` 邮件快照、发送测试邮件或复用轻量邮件发送脚本
- 用户明确提到 `SMTP_USERNAME`、`SMTP_PASSWORD`、`SMTP_TO`、QQ 邮箱授权码或 `send_qq_email.py`

当任务只是整理普通文档、生成 PPT、解析 PDF、分析架构或修改与邮件发送无关的代码时，不应加载这个 skill。

使用这个 skill 时：

- 先读取 `skills/send-qq-email/SKILL.md`
- 涉及真实发送时，若用户意图或收件人不明确，应先确认；配置检查、预览和验证任务默认使用 `--dry-run`
- 不要打印、记录或提交 SMTP 密码、QQ 邮箱授权码等凭据
- 若任务会产生邮件快照、发送结果或调试日志，必须写入当前工作根目录下的 `send-qq-email/`
