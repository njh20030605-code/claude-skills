---
name: feishu-cli-first
description: 优先使用 lark-cli 读取飞书聊天记录、读取或编辑飞书云文档及电子表格。出现 macOS 钥匙串访问或飞书凭据错误时用于定位实际问题。
---

# 飞书 CLI 优先

按用户偏好，飞书聊天记录与文档读写优先使用 `lark-cli`。根据任务配合现有的 lark-im、lark-doc 或 lark-sheets 技能，读取用户可访问资源时显式使用 `--as user`。已知群聊用 `im +chat-messages-list`，跨群关键词搜索用 `im +messages-search`。Wiki 链接先解析节点类型，电子表格按目标工作表和范围操作。写入前核对目标，写入后回读。

macOS 沙箱内遇到 `keychain Get failed: keychain not initialized` 时，先区分进程访问凭据失败与飞书服务端拒绝授权。若环境支持且获准，在沙箱外用同一条只读 CLI 命令验证现有工作号凭据。验证成功后继续用 CLI，按需为后续调用获得执行批准。只有实际确认凭据或权限缺失时，才发起相应的授权流程。若 CLI 确实受阻，再使用其他已授权的 Feishu 连接方式。
