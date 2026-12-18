# TikTok 运营与飞书协作技能

[English](README.en.md) · [业务配置指南](CUSTOMIZE.md) · [更新记录](CHANGELOG.md)

14 项自定义技能，覆盖越南市场直播、广告分析、达人管理和飞书协作。公开版使用示例参数，不含内部付款路径、账户清单或登录凭据。

| 用途 | 技能 |
|---|---|
| 达人名单清洗与筛选 | [`tkshop-daren-cleaning`](data-cleaning/tkshop-daren-cleaning/) |
| 飞书文档、表格与协作权限 | [`feishu`](feishu/feishu/) |
| 飞书消息检索与登录诊断 | [`feishu-cli-first`](feishu/feishu-cli-first/) |
| 直播周报图表 | [`kans-livestream-charts`](kans-analysis/kans-livestream-charts/) |
| 按小时排查高消耗低回报素材 | [`kans-vn-high-cost-low-roi-hourly`](kans-analysis/kans-vn-high-cost-low-roi-hourly/) |
| 越南市场周报复盘 | [`kans-vn-weekly-flow`](kans-analysis/kans-vn-weekly-flow/) |
| 品牌广告与行业基准对比 | [`tiktok-brand-ads-analysis`](kans-analysis/tiktok-brand-ads-analysis/) |
| 直播运营复盘 | [`tiktok-vn-kans-live-ops`](kans-analysis/tiktok-vn-kans-live-ops/) |
| 品牌诊断 | [`ttms-brand-diagnosis`](kans-analysis/ttms-brand-diagnosis/) |
| 越南语直播脚本 | [`vn-kans-script`](live-script/vn-kans-script/) |
| 广告对账、返点与付款审批 | [`ad-recharge-oa`](operations/ad-recharge-oa/) |
| 批量整理 C-ads 报告 | [`kans-ttms-cads-report-batch`](tiktok-automation/kans-ttms-cads-report-batch/) |
| 批量排除达人 | [`tiktok-batch-exclude-creators`](tiktok-automation/tiktok-batch-exclude-creators/) |
| 从素材 ID 反查达人 | [`tiktok-creative-id-to-creator`](tiktok-automation/tiktok-creative-id-to-creator/) |

## 使用

将需要的技能目录复制到 `~/.codex/skills/`，保留脚本和参考资料。重启会话后按名称调用。浏览器任务需要相应平台的登录权限，图表脚本按各目录说明安装依赖。

飞书工作号脚本适用于 macOS。先登录 lark-cli，设置 `LARK_WORK_PROFILE`，再运行 `~/.codex/skills/feishu/scripts/feishu status` 核对身份。涉及付款、权限或广告变更时，操作前确认对象和授权。

维护时运行 `bash sync-from-local.sh` 查看差异。仅自动复制明确允许的通用文件，业务配置需手动脱敏。提交前运行 `bash scrub.sh` 并复核差异。
