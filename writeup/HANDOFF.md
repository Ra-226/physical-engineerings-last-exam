# PLE 参赛作品与 Kaggle Writeup 提交

## 正式提交材料

- 评测仓库 `main`：https://github.com/Ra-226/physical-engineerings-last-exam
- 提交 commit：`871497417f7d0e53ab57b29590de58c9557f7024`
- Writeup 与图表：https://github.com/Ra-226/physical-engineerings-last-exam/tree/codex/writeup-assets/writeup
- Kaggle 正式入口：https://www.kaggle.com/competitions/physical-engineerings-last-exam/writeups

这是我们的参赛作品。我们独立完成了产物审计、四个零分案例的分类、工程案例分析、图表和 Writeup。`main` 的可执行 harness 与 `artifacts/` 来自主办方公开模板，未改动；模板 `manifest.json` 的 0.491242 是旧 dev 集产物的历史均值，不是本队得分。独立分支存放我们的 Writeup 和四张 PNG 图片；评测仍引用 `main` 的 commit。

## Kaggle 页面填写

1. 在比赛的 **Writeups** 页面选 **New Writeup**，选择页面要求的 Track。
2. 标题建议：**Artifact audit of a Pi engineering agent: delivery versus correctness**。
3. 副标题建议：**An independent failure analysis across 29 public PLE tasks**。
4. 把 `cover.png` 上传到 **Media Gallery**，设为封面。
5. 将 `PASTE_READY.md` 的正文粘贴进 Writeup。文中三个中文插图占位分别对应 `failure-breakdown.png`、`architecture.png`、`score-vs-cost.png`；通过页面插图功能上传对应图片并替换占位。不要把本地相对路径图片链接直接粘贴到 Kaggle。
6. 在 **Project Links** 单独添加 `https://github.com/Ra-226/physical-engineerings-last-exam`。正文开头已写 40 位 commit SHA；两者都要保留。
7. 检查三张正文图、封面、表格和链接的预览，再点 **Submit**；确认页面显示已提交状态并保存 Writeup 地址。

Kaggle 官方规定每队只有一份 Writeup，可以在 2027-01-05 23:59 UTC 截止前撤回、编辑并重新提交。赛中没有按日刷新提交次数或即时成绩。Stage 1 结果计划于 2027-01-19 公布。

## 尚未完成的验证

对先前 commit `a3cdad0` 的[私人 Kaggle CPU Notebook 校验](https://www.kaggle.com/code/zhanglei226/ple-environment-probe)已完成：官方 `kit validate` 和 `kit artifacts` 均返回退出码 0。检查显示 28/29 个任务文件夹可用、1 个为空，并提示模板产物来自旧版 dev 集。当前提交 commit `8714974` 只改了 README，未改变被校验的可执行 harness 或产物。普通 Kaggle Notebook 没有 Docker，因此尚未完成官方要求的完整 `kit check`，也未重新运行 29 题。这个缺口可能影响 Stage 1 资格，应在最终截止前解决。任何未来的 harness 代码改动都必须重新生成与代码匹配的 `artifacts/`，不能沿用这次模板产物声称得到新分数。
