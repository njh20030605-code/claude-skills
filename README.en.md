# TikTok operations and Feishu skills

[中文](README.md) · [Configuration guide in Chinese](CUSTOMIZE.md) · [Changes](CHANGELOG.md)

14 custom skills for livestreams, ads, creator operations and Feishu. Public examples omit private account lists, payment routes and credentials.

| Task | Skill |
|---|---|
| Clean creator lists | [`tkshop-daren-cleaning`](data-cleaning/tkshop-daren-cleaning/) |
| Manage Feishu documents, sheets and permissions | [`feishu`](feishu/feishu/) |
| Search Feishu messages and diagnose sign-in issues | [`feishu-cli-first`](feishu/feishu-cli-first/) |
| Chart live performance | [`kans-livestream-charts`](kans-analysis/kans-livestream-charts/) |
| Flag high-cost, low-return creatives | [`kans-vn-high-cost-low-roi-hourly`](kans-analysis/kans-vn-high-cost-low-roi-hourly/) |
| Prepare weekly Vietnam reviews | [`kans-vn-weekly-flow`](kans-analysis/kans-vn-weekly-flow/) |
| Benchmark brand ads | [`tiktok-brand-ads-analysis`](kans-analysis/tiktok-brand-ads-analysis/) |
| Review livestream operations | [`tiktok-vn-kans-live-ops`](kans-analysis/tiktok-vn-kans-live-ops/) |
| Diagnose brand performance | [`ttms-brand-diagnosis`](kans-analysis/ttms-brand-diagnosis/) |
| Write Vietnamese live scripts | [`vn-kans-script`](live-script/vn-kans-script/) |
| Reconcile ad payments and rebates | [`ad-recharge-oa`](operations/ad-recharge-oa/) |
| Prepare C-ads reports in batches | [`kans-ttms-cads-report-batch`](tiktok-automation/kans-ttms-cads-report-batch/) |
| Exclude creators in batches | [`tiktok-batch-exclude-creators`](tiktok-automation/tiktok-batch-exclude-creators/) |
| Match creative IDs to creators | [`tiktok-creative-id-to-creator`](tiktok-automation/tiktok-creative-id-to-creator/) |

## Usage

Copy the chosen skill folder with its scripts and references into `~/.codex/skills/` and start a new session. Browser tasks require platform access. Check individual folders for dependencies.

For the macOS Feishu wrapper, sign in with lark-cli, set `LARK_WORK_PROFILE` and run `~/.codex/skills/feishu/scripts/feishu status`. Check authorization before changing payments, permissions or ads.

Run `bash sync-from-local.sh` to copy allowlisted files and list differences. Sanitize business-specific changes manually. Run `bash scrub.sh` and review the diff before committing.
