#!/bin/bash
# 把视频里的两个新灵媒写进【旧】和【新】两个 Notion 库
set -u
export SSL_CERT_FILE=/etc/ssl/cert.pem
cd "$(dirname "$0")/.." || exit 1
IDS="silvia_suryodaya darryl_anka"

echo "=== 1) 新库（本对话专版）==="
python3 scripts/add_person_to_notion.py $IDS

echo "=== 2) 旧库（原 Forecast Checker 名册）==="
cp data/notion_ids.json data/notion_ids.json.bak
python3 - <<'PY'
import json
p = "data/notion_ids.json"
d = json.load(open(p))
d["database_id"] = d["source_db"]
d["parent_page"] = d["source_page"]
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("switched to OLD db:", d["database_id"])
PY
python3 scripts/add_person_to_notion.py $IDS
RC=$?
mv data/notion_ids.json.bak data/notion_ids.json
echo "restored notion_ids.json (new db)"
echo "RC=$RC"
