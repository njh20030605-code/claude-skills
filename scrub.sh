#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'PY'
import pathlib,re,sys
bad=re.compile(r'/Users/[^/\s]+/|cli_[a-z0-9]{15,}|feishu\.cn/(?:wiki|docx|sheets|base)/[a-zA-Z0-9]{18,}|(?:ghp_|github_pat_|sk-)[a-zA-Z0-9_-]{25,}|(?<!\d)(?!10000000000000000\d{2}(?!\d))\d{17,20}(?!\d)')
hits=[]
for f in [pathlib.Path('CUSTOMIZE.md'), *pathlib.Path('.').glob('*/*/**/*')]:
    if not f.is_file() or '.git' in f.parts: continue
    if f.name.startswith('.env') or f.suffix in {'.pem','.key'}: hits.append(str(f))
    if f.suffix in {'.md','.py','.js','.csv','.yaml','.json','.txt','.sh',''}:
        for i,line in enumerate(f.read_text(errors='ignore').splitlines(),1):
            if bad.search(line): hits.append(f'{f}:{i}')
if hits: sys.exit('请核查疑似敏感信息或示例值 '+', '.join(hits))
print('扫描通过，仍需人工核对业务细节。')
PY
