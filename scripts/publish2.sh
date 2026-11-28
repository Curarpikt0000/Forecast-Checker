#!/bin/bash
# publish2.sh — 本对话专版的发布一条龙
# 上游 publish.sh 因含内网标识未进公网仓库，本脚本是重建版：
#   merge → 判定 → 真日 → 星级 → build → cp → 红线扫描 → git commit/push
set -u
export SSL_CERT_FILE=/etc/ssl/cert.pem
cd "$(dirname "$0")/.." || exit 1

step() { echo "── $1"; }

step "1/7 merge_backfill"
python3 scripts/merge_backfill.py 2>/tmp/fc2_merge.err || { echo "MERGE_FAILED rc=$?" >&2; tail -20 /tmp/fc2_merge.err >&2; exit 2; }

step "2/7 应验判定"
python3 scripts/apply_p4_verdicts.py >/dev/null || { echo "P4_FAILED" >&2; exit 3; }

step "3/7 回填发表日"
python3 scripts/apply_p5_realdates.py >/dev/null || { echo "P5_FAILED" >&2; exit 3; }

step "4/7 重算星级"
python3 scripts/compute_ratings.py >/dev/null || { echo "RATINGS_FAILED" >&2; exit 3; }

step "5/7 build dashboard"
python3 scripts/build_dashboard.py || { echo "BUILD_FAILED" >&2; exit 4; }
cp dashboard/index.html index.html

step "6/7 红线扫描"
if grep -qE "monorepo|[.].corp[/]|intranet[.:]" index.html; then
  echo "REDLINE_HIT: 命中内网标识词，已中止发布" >&2; exit 5
fi

step "7/7 git commit + push"
git add -A data/ index.html dashboard/index.html scripts/ docs/ 2>/dev/null
if git diff --cached --quiet; then
  echo "nothing to commit"
else
  git -c user.name="Chao Jin" -c user.email="hunterhunter00@gmail.com" \
      commit -q -m "chore: daily forecast update $(TZ=Asia/Tokyo date +%F)"
fi
git push origin main >/dev/null 2>&1 || { echo "PUSH_FAILED" >&2; exit 6; }
echo "remote: $(git ls-remote origin main | cut -f1)"
echo "OK $(TZ=Asia/Tokyo date '+%F %H:%M') 人 $(python3 scripts/check_totals.py)"
