# PR 前 HTML 人工审阅

每批交付校验和归档门禁通过后，依据工作队列生成离线审阅页。左侧大纲按当前归档的一级、二级分类组织任务，当前任务在大纲中高亮。右侧在同页切换完整 HTML 正文和 PPT 放映预览。PPT 默认同时适应可用宽度与高度，保持比例显示整页，也可切换实际大小。HTML 和 PPT 均可全屏查看，全屏时只显示当前预览和退出按钮。可编辑 PPTX 提供下载。分类建议和任务批注在预览下方填写。大纲继续展示当前归档路径，待分类修订实际归档后，新审阅版本会展示修订后的路径。

```powershell
python -B loops/ccn-brief-report/scripts/review_html.py build `
  --work-root "$workRoot" --tasks "$loopRoot/pending.json" --ccn-root ccn-report `
  --review-dir "$loopRoot/review-01"
```

交付 `review.html` 的本地链接。分类留空时保留现有分类。修改时先选一级再选二级，API 指定范围仍有效。仅一级表示申请按综述直归，主 agent 须按分类总则核实。各任务可单独填写批注，批次也可填写总体批注。

审核人填写姓名、日期，选择「通过」或「修改后再审」并导出决定 JSON，再将文件交回当前会话。页面可在浏览器允许时保存本机草稿，导出的 JSON 记录正式决定。若人类在聊天中明确批准当前版本，主 agent 可保存原话、时间和已批准的审阅快照 SHA-256，并据实记录决定。最近一次查看的交付件、任务、分类和清单必须与该快照一致。HTML 迁移时仅当新旧 manifest 字节一致，才可沿用对同一交付快照的明确批准。

```powershell
python -B loops/ccn-brief-report/scripts/review_html.py read `
  --work-root "$workRoot" --review-dir "$loopRoot/review-01" `
  --decision-file "<审核人交回的 JSON>"
```

读取器核对任务队列、分类注册表和交付件哈希、目录内容、决定的任务覆盖与 API 分类约束，并保留批注。选择「通过」且分类保持时输出 `approved`。分类修改输出 `classification_changes_requested`。选择「修改后再审」且分类未改时输出 `changes_requested`。批注本身可随批准保存，需要返工时应选择「修改后再审」。任何需要修订的决定均由主 agent 处理后生成下一审阅版本，重新获得人工批准。

文件变化或读取失败时，重新审阅后才能交付。提交前对当前版本再次执行读取。审阅页、导出 JSON、manifest 和批注均留在当前工作根目录内。
