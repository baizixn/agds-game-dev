# 通用任务路由提醒

此钩子只在 SessionStart 事件注入固定提醒，覆盖新会话及宿主发出的恢复、清空、压缩、派生等 SessionStart 来源。没有 SubagentStart 或使用记账钩子。

提醒涉及工作树前检查、合适的任务边界、允许时的适量并行、单写与交接，以及游戏事实和Studio改进的分离。不固定模型，不强制子代理，不代替AGENTS或用户指令，不创建新的审批权限。

程序只解析标准输入中的事件类型，忽略cwd、session_id和transcript_path；不读取项目、不写数据、不联网、不执行Git、不拦截工具。不存在自动安全检查或保证遵守的承诺。需要可用的Python（Windows为python，其他平台为python3）。本版主要验证Windows，其他平台不宣称实测。

## 审阅与诊断

在桌面Settings > Hooks或Review hooks，或CLI `/hooks` 中检查本插件来源，查看定义和脚本，再由使用者决定信任/禁用。安装成功、已信任、实际执行成功是三个独立状态。不要编辑可信哈希，不使用绕过信任选项。若已存在等价全局提醒，可仅禁用插件重复项。

未出现：核对安装版本0.1.0-preview.10、插件启用、`hooks/hooks.json`和`hooks/session_start.py`是否存在，再看宿主Hooks列表。需要审阅：由使用者操作。执行错误：检查该来源的错误、Python可用性和新会话；不通过删除用户配置解决。

验证边界：脚本输入输出测试证明固定提示生成，隔离安装证明包交付；只有宿主执行记录才能证明真实SessionStart触发。没有该记录时写“触发未验证”，不能用模型回答替代。钩子不在支持范围或不被信任时技能仍可使用。

官方说明：https://learn.chatgpt.com/docs/hooks#plugin-bundled-hooks
