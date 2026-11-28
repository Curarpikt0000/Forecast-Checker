#!/bin/bash
# 幂等补灌：把 SSOT 102 人写进本对话专属 Notion DB（已存在的人自动跳过）
export SSL_CERT_FILE=/etc/ssl/cert.pem
cd "$(dirname "$0")/.." || exit 1
IDS=$(python3 -c "import json;d=json.load(open('data/backfill_full.json'));print(' '.join(p['id'] for p in d['people']))")
python3 scripts/add_person_to_notion.py $IDS
echo "RC=$?"
