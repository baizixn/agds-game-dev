# AGDS · AI 游戏开发协作工具

**面向 Codex 的专业技能与多 Agent 协作流程**

公开预览版 · 0.1.0-preview.10 · bzx

这是在 Codex 中使用的协作工具集。“公开预览版”表示发布阶段，不是产品名称。此前名称为 AGDS Preview；公开仓现为 `baizixn/agds-game-dev`，原 `baizixn/agds-preview` 地址由 GitHub 跳转到新地址。安装标识 `agds-preview@agds-bzx-preview` 和许可范围保持不变，现有条款中的 AGDS Preview 指同一工具集。

本 Codex 公开预览包含 18 个技能。它们覆盖项目初始化、编排、设计、制作、工程、美术、音频、质量验证、项目记忆、独立评审和能力改进。角色说明随包提供，供分配任务时参考。

[报告问题](https://github.com/baizixn/agds-game-dev/issues/new?template=01-problem.yml) · [建议改进或分享使用效果](https://github.com/baizixn/agds-game-dev/issues/new?template=02-suggestion.yml) · [查看已有反馈](https://github.com/baizixn/agds-game-dev/issues?q=is%3Aissue)

使用 Codex 版时，也可以直接说「帮我把刚才的问题整理成给 AGDS 的反馈，先给我看，暂不提交」。草稿默认留在本地。提交到公开仓库后，内容和提交所用的 GitHub 账号都将公开显示。

## 本版更新

- Windows 用户可选[自动更新启动器](updates/README.md)。可以自动更新、只提醒或锁定版本。它在通过启动器打开 Codex 时检查，不会在游戏开发会话里安装更新。
- 当你在任务收尾时指出 AGDS 反复增加工作量，或发现能帮到其他团队的做法，助手可以提议为你整理一份本地草稿。同一件事只问一次，试玩期间不打扰。你可以说「跳过」「只留在项目里」或「本次会话不再提示」。
- 起草前先去掉项目和个人信息。本地脚本会拦截部分明显的路径、邮箱和凭据，仍需你检查项目名称等细节。只想看草稿时无需登录 GitHub。
- 提交前可以核对目标仓库、标题和完整正文。只有在你授权的范围内才会发出。详见[反馈与贡献说明](CONTRIBUTING.md)。

继续提供可选的[会话启动提醒](hooks/README.md)，只返回固定的任务分工与路径核对提示，不采集使用记录。Quest 和 Horizon OS 的 VR、MR 工程仍需单独安装 Meta 插件，详见[接入规则](skills/engineer-game/references/meta-plugin-routing.md)。完整变更见[更新记录](CHANGELOG.md)。

## 下载与安装

既有版本和下载包保留原内容与校验值，包内旧仓库链接仍可通过跳转使用。维护者不要重新创建同名的 `agds-preview` 仓库，否则旧地址的跳转会失效。

Codex 用户在 [0.1.0-preview.10 发行版](https://github.com/baizixn/agds-game-dev/releases/tag/v0.1.0-preview.10) 下载 `AGDS-GameDev-Collaboration-Codex-0.1.0-preview.10.zip`，并用同页 `SHA256SUMS.txt` 核对完整性。

把[最新版 AI 安装提示词](https://raw.githubusercontent.com/baizixn/agds-game-dev/main/INSTALL-WITH-AI.txt)的全文复制给有本机终端权限的 AI。它会从官方发行页查找带完整附件的最新 Codex 预览版，默认手动安装一次。想用启动器时，在提示词前加一句「我选择自动更新」「我选择仅提醒」或「我选择锁定版本」。分享时请使用这个链接，旧版本标签下的提示词会保留当时的安装说明。

DeepSeek Harness 本轮未更新，继续使用 [Preview.4 的 Harness 包](https://github.com/baizixn/agds-game-dev/releases/tag/v0.1.0-preview.4)（`0.1.0-preview.4-dsh.1`）；源码和专用安装说明见 [Harness 分支](https://github.com/baizixn/agds-game-dev/tree/codex/deepseek-harness)。不要将 Codex 安装命令用于 Harness。提交反馈或改动见[贡献说明](CONTRIBUTING.md)。

### 选择安装方式

手动安装和启动器安装只选一种。使用启动器前，请先阅读[首次安装与旧版迁移](updates/README.md)。如果 AI 正在 Codex 内协助你，涉及退出 Codex 的步骤需在保存工作并完全退出后，从独立 PowerShell 窗口完成。

### Codex 手动安装

请先阅读[公开试用条款](LICENSE.md)，再按下面步骤安装。请准备 Windows PowerShell、已登录且支持 `codex plugin` 的 Codex CLI，以及 Python 3.11 或更新版本。解压时保留隐藏目录。请从本目录安装，并在新会话里使用插件。

在含有本 README、`.codex-plugin` 和 `skills` 的目录打开 PowerShell：

```powershell
codex --version
python --version
codex plugin marketplace add . --json
codex plugin add agds-preview@agds-bzx-preview --json
codex plugin list --marketplace agds-bzx-preview --json
```

列表中应出现 `agds-preview`，版本为 `0.1.0-preview.10`，安装和启用状态均为真。如果之前装过旧版，请先按下文移除旧插件和旧来源，再从新版目录重新安装。若版本仍不一致，请把 Codex 版本和实际显示的插件版本发给 bzx。

## 钩子审阅与启用

本包提供一个 `SessionStart` 钩子。安装插件不等于钩子已经获准执行。先查看 [钩子说明](hooks/README.md)，然后在 Codex 桌面 Settings > Hooks / Review hooks，或 CLI 的 `/hooks` 中审阅 `agds-preview@agds-bzx-preview` 来源并决定是否信任。定义或脚本更新后可能需要重新审阅。AI 不得修改信任哈希或绕过审阅。若已有等价全局提醒，可以在 Hooks 界面禁用本插件的重复项，不删除个人配置。

请新开会话检查钩子状态/错误；AI 复述了规则不等于执行证据。使用统计及其启动记账钩子本版仍不提供。

## 第一次试用 · 首岛渔具棚预制体

打开 [原创首岛示例](examples/FishingShelter/README.md)。先在 Unity 对起始场景运行检查，再把场景、检查结果和交付要求交给 AGDS。练习和自动验收只覆盖三个棚位。码头、沙岸、步道和植被是两版共用的布景。只需 Unity 就能完成入门检查；修改棚子的 Blender 源资产时再打开 Blender。

## 反馈与移除

反馈前可查看[反馈与贡献说明](CONTRIBUTING.md)。如需移除 Codex 预览版，请先保存工作、退出 Codex，确认待移除的是自己的公开版插件及市场，再从独立 PowerShell 窗口运行以下命令。

```powershell
codex plugin remove agds-preview@agds-bzx-preview
codex plugin marketplace remove agds-bzx-preview
```

预期使用范围见 [公开试用条款](LICENSE.md)。
