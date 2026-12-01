#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dump existing predictions for the picked batch, for de-dup reference."""
import json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ids = json.load(open(os.path.join(ROOT, "data", ".nov_round2_picked.json")))
ids = [p["id"] for p in ids]

d = json.load(open(os.path.join(ROOT, "data", "backfill_full.json")))
ppl = d["people"] if isinstance(d, dict) else d
by = {p["id"]: p for p in ppl}

nb = json.load(open(os.path.join(ROOT, "data", "batch_nov_backfill.json")))
nbby = {p["id"]: p for p in nb}

for pid in ids:
    p = by.get(pid, {})
    print("=" * 70)
    print(f"### {pid} | {p.get('display_name')} | {p.get('person_type')} | {p.get('official_url')}")
    preds = p.get("predictions", [])
    print(f"-- SSOT predictions: {len(preds)}")
    for pr in preds[-12:]:
        print(f"   [{pr.get('date','?')}|{pr.get('date_status','')}] {pr.get('summary','')[:110]}")
    nbp = nbby.get(pid, {}).get("predictions", [])
    print(f"-- batch_nov_backfill predictions: {len(nbp)}")
    for pr in nbp:
        print(f"   [{pr.get('date','?')}] {pr.get('summary','')[:110]}")
