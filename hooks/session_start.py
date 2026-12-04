#!/usr/bin/env python3
"""Emit fixed routing guidance only; never inspect a project or persist records."""
import json
import sys

GUIDANCE = """AGDS 通用任务路由提醒（辅助提示，不是权限或强制拦截）：
- 遵守用户当前要求、项目规则与宿主权限；保持一个明确交付目标，小改动走短路径，不额外制造审批或固定角色。
- 创建工作树前，在选定的实际源码路径核对 Git 根、HEAD 或指定起点是否为有效提交，并查看未提交改动。选错仓库或无有效提交时停止重试并解释；不自动初始化、提交、清理缓存或改用共享目录。
- 只有独立分工确有收益、且用户与宿主允许时才并行；明确各自文件和责任，重叠文件保留单一写者。不得强制启用子代理、固定模型或提高推理等级。所需结果齐全后再汇总。
- 紧密相关步骤留在同一任务；独立交付才建议另开任务。交接附目标、权威根、允许与保护路径、当前状态、证据、待办与已有授权，不要求用户重述历史。
- 游戏交付与共享 Studio 改进分开；项目事实留在项目内，共享改进仅吸收去项目化的已验证信号，按已有评审与 Owner 采用规则办理。
已有等价约定时直接复用，不重复加流程。本提醒不读取工程、不记账、不联网、不授予批准，也不保证模型一定遵守。"""

def main():
    try:
        payload = json.load(sys.stdin)
    except (ValueError, UnicodeError):
        print("{}")
        return 0
    if not isinstance(payload, dict) or payload.get("hook_event_name") != "SessionStart":
        print("{}")
        return 0
    # Deliberately ignore cwd, session identity, transcript paths and all other input.
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": GUIDANCE}}, ensure_ascii=True))
    return 0

if __name__ == "__main__":
    sys.exit(main())
