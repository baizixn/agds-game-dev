# Codex 公开版更新指南（Windows）

使用原来的 ZIP 手动安装方式可以继续手动更新。希望自动更新时，可以改用本包的可选启动器。启动器只管理 `agds-preview@agds-bzx-preview`，不在后台驻留，不改游戏工程，也不记录对话。它只在你用它启动 Codex 时检查更新。直接从 Codex 原图标打开不会触发本工具。

## 第一次使用

1. 核对[公开发行页](https://github.com/baizixn/agds-game-dev/releases)的 Codex ZIP 和同版 `SHA256SUMS.txt`，把 ZIP 单独解压到稳定的空目录。保留隐藏文件。阅读[许可](../LICENSE.md)。不要在源码仓、插件缓存或混有私人文件的目录运行安装。
2. 需要 Python 3.11+ 和支持 `codex plugin`、`codex app` 的 Windows Codex CLI，`codex.exe` 应在 PATH 中。用与日常 Codex 相同的 Windows 账号及配置目录。保存工作、结束任务并完全退出 Codex，在独立 PowerShell 窗口操作。不要在安装切换期间另行启动 Codex。
3. **旧用户只需迁移一次**。先用下方两条只读命令核对原安装。已有启动器的用户直接用 `start` 或 `update`。旧手动版用户保留原解压目录以便恢复，确认来源是你自己的官方公开包且安装新版条件已具备，再按[移除说明](../README.md#反馈与移除)移除旧插件和市场注册。遇到自定义来源、配置目录不确定、已停用或仍在工作的会话先停下。新用户跳过移除步骤。

```powershell
codex plugin marketplace list --json
codex plugin list --marketplace agds-bzx-preview --json
```

在新版 ZIP 解压根目录中选择以下一种模式安装一次。不要再执行普通手动安装命令。

| 首次安装命令 | 通过启动器打开时 |
| --- | --- |
| `python -B .\updates\preview.py setup auto` | 自动检查并安装新版 |
| `python -B .\updates\preview.py setup notify` | 只在终端提示，手动执行 update 才安装 |
| `python -B .\updates\preview.py setup locked` | 锁定当前版本，不联网检查或升级 |

## 平时怎么用

把示例路径换成游戏项目的真实根目录。保留首次解压目录，后续一直用其中的启动器。不要从缓存中启动。

```powershell
python -B .\updates\preview.py start "D:\Games\MyProject"
```

可以把这条命令做成桌面快捷方式。在快捷方式的目标栏使用 Python、`preview.py` 和项目的完整路径，各路径用双引号包裹。希望保留终端提示时，请在已有 PowerShell 窗口运行。

`start` 每 24 小时最多自动检查一次。只选官方公开发布的 `0.1.0-preview.N` 系列 Codex 安装包，包括预发布版本。下载请求访问 GitHub，按数值比较版本，忽略草稿、Harness 和缺少相应附件的版本。校验同版 SHA-256、包路径、插件和市场身份后，先分目录存放，再用 Codex CLI 切换并核对已安装文件。网络或下载校验失败时，现有安装仍可核对通过就沿用原版。升级后请新开会话确认可用性，并按需自行审阅钩子。启动器不会替你信任新版代码。

## 控制和恢复

先退出 Codex。以下命令按需单独使用。

| 命令 | 用途 |
| --- | --- |
| `python -B .\updates\preview.py check` | 立即查询，可绕过 24 小时限制，锁定时除外 |
| `python -B .\updates\preview.py update` | 在 auto 或 notify 模式下立即更新 |
| `python -B .\updates\preview.py mode locked` | 暂停检查和安装。恢复时改用 mode auto 或 mode notify |
| `python -B .\updates\preview.py recover` | 续装中断的首次安装，或恢复并锁定切换前的版本 |
| `python -B .\updates\preview.py rollback` | 切回上一次保存的版本并锁定 |

启动器通过 Windows 进程名判断是否有 Codex 在运行，发现匹配或无法确认空闲时停止。这个检查不能锁住其他应用的启动，也不能识别不同名称的第三方宿主。发现插件停用、已安装内容或市场被改动时，先检查现场，不强行覆盖。

管理目录为当前 `CODEX_HOME` 下的 `agds-preview-updates`，默认在用户目录的 `.codex` 下。这里保留模式、检查时间、市场清单和分版本文件。安装验证失败时，工具会在确认空闲、来源和回退版本仍有效后尝试回装并锁定。断电、进程中断或 CLI 无法工作时可能需要人工恢复。

若提示上次操作未完成，请完全退出 Codex 后运行 `python -B .\updates\preview.py recover`。首次安装中断也可以用原模式重试 setup。只有重新核对安装后，启动器才会解除中断状态。

如果恢复失败或要退出此更新方式，先停用启动器并核对上面两条查询结果。仅在确认是自己的公开版来源后，按 README 移除已存在的对应插件和市场注册，再用保留的原始 ZIP 解压目录按手动流程恢复。不要删除整个 Codex 配置目录。管理目录不会自动删除，重做 setup 前先确认它已解除注册，另行备份并移开旧管理目录。
