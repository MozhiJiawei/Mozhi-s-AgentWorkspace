# 一句话生成一页可编辑 PPT

用一句话指定汇报重点，已有的 HTML 报告提供正文、图表与出处。选图、配色、审校和验收遵循[单页技术洞察汇报的当前规范](/skills/create-single-page-tech-report/usage)。

```text
请用 $create-single-page-tech-report 根据这份 HTML 报告制作一页可编辑的中文技术洞察 PPT。

汇报重点  {{ONE_SENTENCE_BRIEF}}
来源报告  {{SOURCE_HTML_PATH}}
输出目录  {{OUTPUT_DIR}}

围绕这句话讲清听众面临的问题、方案如何工作，以及现有证据能支持什么结论。
按技能流程完成审校，交付 editable.pptx、从成品导出的整页预览和校验摘要。
```
