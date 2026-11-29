# -*- coding: utf-8 -*-
"""Rebalance a generated bank in memory and rewrite it with pprint."""
import sys, io, re, pprint, importlib
sys.path.insert(0, ".")
from rebalance import split_once, strip

m = importlib.import_module("bank2_week4_m1")
items = list(m.FROM_M1)
out, moved = [], 0
for it in items:
    part, kind, topic, stem, opts, a, hint, src = it
    L = [len(strip(t)) for t, _ in opts]
    mw = (sum(L) - L[a-1]) / 3.0
    if L[a-1] <= 1.45 * mw:
        out.append(it); continue
    text, why = opts[a-1]
    sp = split_once(text)
    if not sp:
        out.append(it); print("  NO SPLIT", strip(topic)[:44], "|", strip(text)[:70]); continue
    _, c, head, tail = sp
    if c != ". ":
        w = c.strip(", ;")
        tail = (w[0].upper() + w[1:] + " " if w else "") + tail
    tail = tail[0].upper() + tail[1:] if tail else tail
    new_text = head if head.endswith((".", "?", "!")) else head + "."
    opts = list(opts); opts[a-1] = (new_text, tail.rstrip() + " " + why)
    out.append((part, kind, topic, stem, tuple(opts), a, hint, src)); moved += 1
hdr = io.open("bank2_week4_m1.py", encoding="utf8").read().split("FROM_M1 = ")[0]
io.open("bank2_week4_m1.py", "w", encoding="utf8").write(hdr + "FROM_M1 = " + pprint.pformat(out, width=108, sort_dicts=False) + "\n")
print(moved, "shortened")
