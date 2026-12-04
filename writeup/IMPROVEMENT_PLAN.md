# PLE 前十目标：公开信息核对与改进顺序

核对日期：2026-12-03。仅做调研和本地草稿修正；未提交比赛，未调用付费模型，未操作浏览器界面。

## 目前有没有可比较的参赛分数？

通过 Kaggle CLI 查询本比赛的传统 competition leaderboard，结果为 `No results found`。本赛是 Writeup 赛：Stage 1 在 2027-01-05 23:59 UTC 截止后评选前 100，Stage 2 才在 56 道隐藏题上运行并公布各系统分数、成本。因此目前没有可信的“参赛者第十名分数线”。Kaggle 页面显示的 submission 计数不能当作已评分排名。

[PLE 基准排行榜](https://ple-bench.com/leaderboard)则是主办方对固定模型和 harness 的三次运行均值，不是这次 Kaggle 参赛作品的排名。它可以作为技术目标和成本参考：

| 官方固定组合，56 道隐藏题 | 平均分 | 参考成本／题 |
| --- | ---: | ---: |
| Pi + Claude Opus 5.5（当前模板的模型与 harness） | 0.472 | $13.35 |
| Pi + Gemini 4 Neon | 0.484 | 约 $8.78 |
| Claude Code + Gemini 4 Neon | 0.519 | $10.71 |
| Hermes + Gemini 4 Neon | 0.525 | $18.13 |

这些数值不是我们的成绩，不能用来推断前十门槛。Pi + Neon 在这组官方基准里比 Pi + Opus 分数略高、成本低约三分之一，是值得验证的模型候选；换模型前须核实 Pi 的 Gemini 路由、工具调用和产物复现。

## 可参考的公开作品

- [PE-VeriFlow](https://github.com/RobinaMirbahar/ple-veriflow-harness)：在 Pi 模板上加文件快照、交付物格式检查和一次修复。其 README 明确说明 `artifacts/` 仍是原模板的 0.491242，未重跑完整 dev 集。因此不能把其代码改进当作已证实提分。
- [AEGIS](https://github.com/1zuki/AEGIS)：加入证据优先提示、物理计算检查、冷读复核。README 明确说明尚无 `artifacts/`，完整 PLE 评测未运行；只有合成任务测试。
- [另一份 Gemini harness](https://github.com/DigiDon96AK/An-Autonomous-Agent-Harness-for-Physical-Engineering-s-Last-Exam)：采用规划、执行、验证三阶段和预算分配；公开仓库没有 `artifacts/`，也没有可核验的 PLE 分数。

共同启发是检查交付物和约束，但公开仓库尚未给出“改进前后同一任务集”的可靠对照。我们应验证自己的小改动，而非复制未经验证的大框架。

## 当前基线的真实失败类型

当前仓库是主办方原样模板。`artifacts/manifest.json` 的 29 个历史奖励均值为 0.491242；此数来自旧版 dev 集产物，不是我们重跑的成绩。25 题非零、4 题零分。

| 任务 | 从轨迹和当前 dev_set.yaml 能确定的事实 | 优先方向 |
| --- | --- | --- |
| `foundation-strategy` | 任务明确要求 `output/submission.zip`；73 步结束时没有导出文件，末次回复仍是工具调用。 | 尽早生成可评分的完整初稿，并为收尾留时间。 |
| `solar-witness-test-package` | 22 步结束时没有要求的 Word 文件；最后尝试访问案例系统 API 得到未认证错误。 | 遇到外部系统阻塞时保留可交付的文件和明确状态；先核实工具/权限路由。 |
| 两道 `data-hall-mep-routing` | 当前 `dev_set.yaml` 指定的交付物就是 `solution.py`，模板确实导出了它；轨迹还显示脚本在任务容器内生成了 IFC。两题仍是零分。 | 不能归因为“没有导出 IFC”；需独立验证脚本与实际评分条件，定位技术错误。 |

此前 Writeup 草稿把两道布线题的零分归因于未导出的 IFC，是误判；已在 `WRITEUP_DRAFT.md` 与失败图中纠正。

## 改进顺序

1. **先保住交付。** 在 Pi 主循环里早早建立完整初稿，记录要求的文件名和路径；临近截止时检查文件存在、非空且格式可打开。只有检查失败时启动一次有上限的修复。此项针对两个真正缺文件的样本；不能声称已提高分数。
2. **分离“存在”和“正确”。** 对脚本交付物执行无副作用的语法、运行和输出检查；对 ZIP、DOCX、XLSX、IFC 做轻量格式检查。布线两题需要更深入的工程约束验证。避免把通用格式检查误当作物理正确性证明。
3. **比较 Pi 的 Opus 与 Neon。** 先做协议和模型路由 smoke test，再在同一小组代表题上对照成功率、成本、时间、工具错误。若 Neon 兼容且稳定，再考虑将其设为 Stage 2 模型。不能仅改 `submission.yaml` 后就声称有新成绩。
4. **补 Stage 1 证据。** 官方 100 分 Rubric 要求真实失败分析、受控消融、工程师工作流比较、至少两模型比较和分数随计算预算变化。现有 817 词草稿的后两项没有自己的实验数据，是明显短板；仅引用主办方排行榜不能替代实验。
5. **控制成本。** 不要默认加多个 LLM 审查回合。先用确定性检查找错误，只对明确失败的样本请求模型修复，并测量增益与新增调用成本。最终排名还考虑分数与平均成本的 Pareto 前沿。

## 在仅用 Kaggle 免费额度时的现实边界

CLI 查询到 Model Proxy 剩余 $10／日、$100／月，可用模型列表包含 Gemini 4 Neon、Hydrogen、Argon 和 Claude Opus 5.5。普通 Kaggle CPU Notebook 实测有约 4 CPU、32 GB 内存，但没有 Docker 命令或 daemon；目前只能跑官方 `validate` 和 `artifacts`，不能直接跑完整 `kit check` 或 `eval/run.py`。

按官方 Pi 基准每题成本粗估，29 题 Neon 一遍约 $255、Opus 一遍约 $387，都超过每月 $100 AI 推理额度；这不是实际账单，也未验证 PLE kit 能否直接接入 Kaggle Benchmarks Model Proxy。免费额度足够支持小样本协议和模型对照，尚不足以保证完整 dev 集重跑。没有完整运行与 `kit check`，任何新 harness 都只能算实验版本，不能宣称具备正式提交的可复现性。

**建议下一个开发切片：**在实验副本中实现“早期初稿＋末尾文件检查＋有上限修复”，用合成任务证明协议和文件检查正确；同时保留原样模板作为可回退基线。随后优先解决 Kaggle 环境里执行官方 dev 任务的路径，再花模型额度做小样本对照。所有修改都须在正式提交前由新 `eval/run.py` 导出匹配的 `artifacts/`。

## 一手依据

- [Kaggle Evaluation](https://www.kaggle.com/competitions/physical-engineerings-last-exam/overview/evaluation)：两阶段规则、Writeup 评分、模型与提交要求。
- [Kaggle Timeline](https://www.kaggle.com/competitions/physical-engineerings-last-exam/overview/timeline)：截止与评审日期。
- [PLE 基准排行榜](https://ple-bench.com/leaderboard)：固定模型／harness 的公开与隐藏集均值、成本。
- [PLE artifacts 说明](https://github.com/google-research/ple/blob/main/docs/artifacts.md)：导出范围与评分方式。
- [主办方模板](https://github.com/physical-engineerings-last-exam/submission-template)：当前基线来源。
- [模型切换的主办方回复](https://www.kaggle.com/competitions/physical-engineerings-last-exam/discussion/761330)：可用较便宜模型生成 dev 产物并在提交前切换，但需在 Writeup 披露并验证兼容。
