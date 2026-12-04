# AGDS · AI 游戏开发协作工具

**面向 Codex 的专业技能与多 Agent 协作流程**

公开预览版 · 0.1.0-preview.8 · bzx

这是在 Codex 中使用的协作工具集。“公开预览版”表示发布阶段，不是产品名称。此前名称为 AGDS Preview；公开仓现为 `baizixn/agds-game-dev`，原 `baizixn/agds-preview` 地址由 GitHub 跳转到新地址。安装标识 `agds-preview@agds-bzx-preview` 和许可范围保持不变，现有条款中的 AGDS Preview 指同一工具集。

本 Codex 公开预览包含 18 个技能。它们覆盖项目初始化、编排、设计、制作、工程、美术、音频、质量验证、项目记忆、独立评审和能力改进。角色说明随包提供，供分配任务时参考。

## 本版更新

- 对外展示名统一为“AGDS · AI 游戏开发协作工具”，用途说明为“面向 Codex 的专业技能与多 Agent 协作流程”。本次仅调整展示与发布说明，既有功能保持不变。
- Quest / Horizon OS VR、MR 工程任务必须使用当前安装的 Meta 插件验证入口和相关技能；缺少插件会明确提示，普通 Unity 或其他平台任务不受影响。Meta 插件独立安装和升级，本包不捆绑它。详见[接入规则](skills/engineer-game/references/meta-plugin-routing.md)。
- 新增可审阅启用的通用任务路由提醒：工作树路径核对、适量分工、单写与交接边界。只注入简短上下文，不实际检查仓库或阻止工具；不默认提供使用统计。
- Preview.5 的代码审计、集成测试支持继续保留。

- 既有代码只读审计：沿真实入口、配置与失败传播检查问题，并说明证据边界。
- 正常入口编辑器集成测试：工程与 QA 共用输入到达、产品行为和清理结果的判定约定，附可选 Unity 测试运行器和任务模板。
- 技能仍为 18 个；许可、角色说明和首岛示例不变。详见 [更新记录](CHANGELOG.md)。安装插件不代表已完成游戏运行或设备验证。

## 下载与安装

既有版本和下载包保留原内容与校验值，包内旧仓库链接仍可通过跳转使用。维护者不要重新创建同名的 `agds-preview` 仓库，否则旧地址的跳转会失效。

Codex 用户在 [0.1.0-preview.8 发行版](https://github.com/baizixn/agds-game-dev/releases/tag/v0.1.0-preview.8) 下载 `AGDS-GameDev-Collaboration-Codex-0.1.0-preview.8.zip`，并用同页 `SHA256SUMS.txt` 核对完整性。也可把[AI 安装提示词](INSTALL-WITH-AI.txt)交给有本机终端权限的 AI。

DeepSeek Harness 本轮未更新，继续使用 [Preview.4 的 Harness 包](https://github.com/baizixn/agds-game-dev/releases/tag/v0.1.0-preview.4)（`0.1.0-preview.4-dsh.1`）；源码和专用安装说明见 [Harness 分支](https://github.com/baizixn/agds-game-dev/tree/codex/deepseek-harness)。不要将 Codex 安装命令用于 Harness。提交反馈或改动见[贡献说明](CONTRIBUTING.md)。

### Codex

请先阅读[公开试用条款](LICENSE.md)，再按下面步骤安装。请准备 Windows PowerShell、已登录且支持 `codex plugin` 的 Codex CLI，以及 Python 3.11 或更新版本。解压时保留隐藏目录。请从本目录安装，并在新会话里使用插件。

在含有本 README、`.codex-plugin` 和 `skills` 的目录打开 PowerShell：

```powershell
codex --version
python --version
codex plugin marketplace add . --json
codex plugin add agds-preview@agds-bzx-preview --json
codex plugin list --marketplace agds-bzx-preview --json
```

列表中应出现 `agds-preview`，版本为 `0.1.0-preview.8`，安装和启用状态均为真。如果之前装过旧版，请先按下文移除旧插件和旧来源，再从新版目录重新安装。若版本仍不一致，请把 Codex 版本和实际显示的插件版本发给 bzx。

## 钩子审阅与启用

本包提供一个 `SessionStart` 钩子。安装插件不等于钩子已经获准执行。先查看 [钩子说明](hooks/README.md)，然后在 Codex 桌面 Settings > Hooks / Review hooks，或 CLI 的 `/hooks` 中审阅 `agds-preview@agds-bzx-preview` 来源并决定是否信任。定义或脚本更新后可能需要重新审阅。AI 不得修改信任哈希或绕过审阅。若已有等价全局提醒，可以在 Hooks 界面禁用本插件的重复项，不删除个人配置。

请新开会话检查钩子状态/错误；AI 复述了规则不等于执行证据。使用统计及其启动记账钩子本版仍不提供。

## 第一次试用 · 首岛渔具棚预制体

打开 [原创首岛示例](examples/FishingShelter/README.md)。先在 Unity 对起始场景运行检查，再把场景、检查结果和交付要求交给 AGDS。练习和自动验收只覆盖三个棚位。码头、沙岸、步道和植被是两版共用的布景。只需 Unity 就能完成入门检查；修改棚子的 Blender 源资产时再打开 Blender。

## 反馈与移除

请在 [Issues](https://github.com/baizixn/agds-game-dev/issues) 反馈，并附 Preview 版本、Codex CLI 版本、复现步骤和实际结果。只提供与问题有关且可分享的日志。

```powershell
codex plugin remove agds-preview@agds-bzx-preview
codex plugin marketplace remove agds-bzx-preview
```

预期使用范围见 [公开试用条款](LICENSE.md)。
