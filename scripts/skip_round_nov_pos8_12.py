#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cron 5 人/轮：2026-11 回填 第 9-13 位（idx 100 -> 13）。
本轮 5 人全部无可入库的 11 月新内容，只记录 skip 并推进游标，不动 batch 源文件。
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIPS = os.path.join(BASE, "data", "backfill_skips.jsonl")
IDX = os.path.join(BASE, "data", ".backfill_idx")

RUN = "2026-12-04T22:00+09:00"
ROWS = [
    {"id": "skip_atwater",
     "reason": "11月无可锚新发言；最近为 Shawn Ryan Show SRS #154，页面标 2026-10-23（out of window）",
     "run": RUN},
    {"id": "larry_dossey",
     "reason": "最相关页面 DoctorSaputo 非局域心智音频页发布日期为 2026-10-30（out of window）；其余为 2024-2026 旧访谈重播",
     "run": RUN},
    {"id": "angela_thompson_smith",
     "reason": "11月无可锚新内容；JSE 专家遥视指南论文 2026-03 发表、NTA 访谈 2026-03-12，均 out of window",
     "run": RUN},
    {"id": "paul_h_smith",
     "reason": "11月页仅 Parapsychological Association 帖，抓取超时无法核实发表日期；其余为 2026-10 Halifax 研讨会与 IRVA 年会",
     "run": RUN},
    {"id": "russell_targ",
     "reason": "本人于 2026-11-16 去世，11 月仅有 That UFO Podcast 2026-11-22 重发 2024-08 旧访谈（内容非 11 月新发言），不冒充新预言入库",
     "run": RUN},
]

with open(SKIPS, "a", encoding="utf-8") as f:
    for r in ROWS:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

with open(IDX, "w", encoding="utf-8") as f:
    f.write("13\n")

print("skips appended:", len(ROWS), "idx -> 13")
