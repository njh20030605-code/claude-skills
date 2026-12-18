---
name: feishu
description: 在本机工作号创建、读取、排版、修改或追加飞书文档，返回飞书链接。也用于飞书知识库、电子表格、多维表格、云盘协作权限及应用和用户身份检查。聊天记录沿用 feishu-cli-first。
---

# 飞书工作号

安装 lark-cli 并登录，设置环境变量 `LARK_WORK_PROFILE` 为工作号配置名。用 `~/.codex/skills/feishu/scripts/feishu` 调用 lark-cli。下文 F 代表这个绝对路径，实际调用时展开。参数按本机子命令 --help 和对应 lark-* 技能。工作号从 macOS 登录钥匙串的 Codex.Feishu.WorkProfile 选择，应用密钥由 lark-cli 的 keychain 存储管理。默认 user，显式 --as bot 时由 CLI 按需获取、复用和更新 tenant_access_token。不要自动切换身份、导出令牌、降级钥匙串或在项目保存凭证。

- 身份诊断用 `F status`，看 identities.user 的 verified、userName、openId、scope 和 refreshExpiresAt 及 identities.bot.verified。沙箱无法访问钥匙串时先获准在沙箱外运行同一只读检查。用户授权过期按 lark-shared 处理。应用权限、用户授权和目标文件访问权分别核查。写请求结果不明先回读，避免重建。
- “帮我写一个飞书文档”时，按上下文和 lark-doc 创建实际文档。没有指定位置时以工作号创建，不自动分享。按 lark-doc/references/lark-doc-xml.md 编写原生 XML，以 title 开始，按需用 h1、b、span text-color、blockquote、table、callout、grid。可控字体用苹方。正文走标准输入 `F docs +create --doc-format xml --content -`。读取返回的真实 URL，用 `F docs +fetch --doc URL --detail full` 回读核对，向用户返回可点击链接。
- 编辑前用 +fetch --detail with-ids 核对目标。局部修改用 `F docs +update --doc URL --command str_replace --pattern 原文 --content -` 或 block_replace，追加用 --command append。按需指定 --revision-id。避免整篇覆盖。
- 知识库按 lark-wiki 先 `F wiki spaces get_node --token 节点令牌`，根据 obj_type 分流。docx 可直接用 wiki URL 读写。建子文档用 docs +create --parent-token，管理节点用 wiki +node-create 或 +move。
- 电子表格按 lark-sheets 使用 sheets +cells-get 和 +cells-set，先确认工作表及范围。多维表格按 lark-base 用 base +record-list 和 +record-upsert，先确认表、字段及记录 ID。写后回读。
- 协作按 lark-drive 先 `F drive +member-list --token URL` 和 +permission-get-setting。添加编辑者用 +member-add --perm edit，移除用 +member-remove。核对对象、成员、权限与继承范围，先 --dry-run，敏感变更须明确确认，遵循 lark-shared 高风险规则，完成后回查。
