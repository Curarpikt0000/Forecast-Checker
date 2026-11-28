#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""输出 <人数> <预言条数>，供 cron 第 5 步断言。公网仓库从未跟踪此文件，此处自建。"""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
d = json.load(open(os.path.join(ROOT, "data", "backfill_full.json")))
ppl = d["people"] if isinstance(d, dict) and "people" in d else d
print(len(ppl), sum(len(p.get("predictions", [])) for p in ppl))
