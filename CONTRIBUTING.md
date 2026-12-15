# 反馈与贡献

## 提意见

[报告问题](https://github.com/baizixn/agds-game-dev/issues/new?template=01-problem.yml) · [建议改进或分享使用效果](https://github.com/baizixn/agds-game-dev/issues/new?template=02-suggestion.yml) · [查看已有反馈](https://github.com/baizixn/agds-game-dev/issues?q=is%3Aissue)

使用 Codex 版时，也可以直接说「帮我把刚才的问题整理成给 AGDS 的反馈，先给我看，暂不提交」。草稿默认留在本地。提交到公开仓库后，内容和提交所用的 GitHub 账号都将公开显示。

写一句「当时想做什么，结果怎样」就能开始。版本、复现步骤和改进办法都可以留空。能力缺失、规则带来的额外工作、节省返工的做法都值得记录。已有相同问题时，可以在原讨论下补充不同的条件或结果。

收到起草邀请时，可以跳过、只在项目中保留，或说「本次会话不再提示」。同意起草只会生成草稿。提交前请核对目标仓库、标题和正文，确认希望公开哪些内容。不要上传完整对话、日志、项目代码、未公开素材、个人路径或凭据。AI 整理的草稿仍需本人检查。没有 GitHub 提交权限时，可以保留本地草稿，之后自行转交。详见 [Codex 辅助反馈说明](skills/evolve-studio-capabilities/references/assisted-feedback.md)。

维护者会先合并重复反馈，区分具体游戏的问题和可复用的改进。对影响开发流程的建议，会对照原做法检查结果质量、返工和时间成本。确认纳入或需要补充信息时，在原讨论中说明。

## 贡献修改

有修改时，在 GitHub 上 fork 后把改动推到你的副本，再向本仓库提交 PR。Codex 改动以 `main` 为目标，Harness 适配改动以 `codex/deepseek-harness` 为目标。说明改动原因、影响范围和实际运行的检查。只提交你有权按仓库条款提供的内容。

维护者会先看改动，再决定是否运行外部 PR 的自动化或在隔离环境测试。合并及发布由维护者完成。试用授权见 [LICENSE.md](LICENSE.md)。
