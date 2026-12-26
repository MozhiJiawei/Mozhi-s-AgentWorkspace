# CCN 快报 Loop 角色策略

本文件定义每项任务的分工和交付约定。批次编排和归档规则见 [LOOP.md](LOOP.md)。

子 Agent 的启动和工作目录遵循根 [AGENTS.md](../../AGENTS.md)。

## 主 Agent

- 按固定模板委派每项任务，保管归档所需的任务编号、热点编号和周期。
- 确认每项任务拟采用的一手来源，即使 API 已给出来源。在任务目录记录批准或退回的理由。
- 验收 HTML 是否回答任务问题、结论是否有来源支撑、入口和资源是否可用，并核对实测结果。把具体问题退回原报告子 Agent。验收通过后，将报告和证据交给同一子 Agent 制作一页 PPTX，并指定该任务独占的 PPTX 输出目录。
- 验收 PPTX，按 [LOOP.md](LOOP.md) 完成命名、分类修订、归档和交付。批次 [HTML 审阅](references/review-html.md) 由人类批准后才进入提交和 PR 流程。

## 报告子 Agent

- 提交拟使用的来源供主 Agent 确认。获批后完成 PPT 深度研究，交付仅依据获批来源的单主题 HTML 报告和分类依据。
- 收到主 Agent 验收通过的报告和证据后，按 [一页技术汇报 Skill](../../skills/create-single-page-tech-report/SKILL.md) 交付一页可编辑 PPTX。根据验收反馈修订交付件。

## 交付约定

| 交付 | 报告子 Agent 回传内容 |
| --- | --- |
| HTML | 通知「HTML 报告交付就绪」，提供任务目录 `html-report-gen/` 下的 `index.html`、`AST.md` 和相对路径资源，以及实际使用的来源、本地材料路径、实测结果和已知限制。 |
| PPTX | 提供同一任务目录下 `create-single-page-tech-report/` 中的一页可编辑 PPTX、从最终 PPTX 导出的整页 PNG 放映预览和校验结果。主 agent 验收后将 PNG 与 PPTX 同名归档。 |

## 委派模板

主 Agent 逐字使用模板，只替换占位符。

```text
请先读取 <absolute-workspace-root>/AGENTS.md，再根据 <content> + <source> 做一次PPT深度研究。当前工作根目录：<absolute-work-root>，你独占的输出目录：<absolute-task-workspace>。任务指定分类（JSON 值）：<category-json>。先读取 <absolute-workspace-root>/ccn-report/classification/README.md 及候选板块细则，并遵循 <absolute-workspace-root>/loops/ccn-brief-report/LOOP.md 的“可选分类约束”：null 时自动判断；指定一级时在该一级内判断；指定二级时严格遵循。记录分类依据和判断差异。
```

- `<content>` 和 `<source>` 分别填写任务 API 的主题与要点、来源 URL。
- `<category-json>` 填写任务 API 的 `category` 原值并序列化为 JSON，未指定时填 `null`。
- `<absolute-workspace-root>` 填写主工作区根目录的绝对路径。
- `<absolute-work-root>` 填写本次工作根目录的绝对路径，与 CLI 的 `--work-root` 一致。
- `<absolute-task-workspace>` 填写 `<absolute-work-root>/loop-ccn-brief-report/<task-id>/` 的绝对路径。
