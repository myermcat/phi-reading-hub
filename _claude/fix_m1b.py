# -*- coding: utf-8 -*-
"""A question that asks for two things needs an answer that gives two things.

Rebalancing the option lengths cut the second half off several correct options,
which left the keyed answer answering only part of its own stem.
"""
import sys, io, pprint, importlib
sys.path.insert(0, ".")
m = importlib.import_module("bank2_week4_m1")
EDIT = {
"He expected it to level the differences amongst intellectual abilities.":
 ("He expected it to level them, and the citation distributions show it did not.",
  "Roughly 10 per cent of authors produce half the papers and 20 per cent of papers take 80 per cent of citations."),
"In their mid-forties, after which it decreases.":
 ("In the mid-forties, and nobody knows what causes the fall.",
  "Sismondo says the reason productivity decreases with age is unclear."),
"Success breeds success, so a small early advantage compounds.":
 ("Success breeds success, which makes a meritocracy hard to tell from an old boys' network.",
  "A small early advantage compounds through mentor, school, department and visibility."),
"Smaller labs and worse starting conditions, negotiated one at a time.":
 ("Smaller labs and worse starting conditions, each one small enough to shrug off.",
  "Lower start-up grants, lower salary, and more teaching in place of research, negotiated one at a time. They matter because advantage compounds."),
"Scientific knowledge and social arrangements make each other.":
 ("Scientific knowledge and social arrangements shape each other, as with climate science and policy.",
  "The criteria for good climate science are shaped by policy concerns while the criteria for good policy are shaped by climate science."),
"The nominalist says kinds are human impositions, even where we share classifications easily.":
 ("The nominalist says kinds are ours; the realist says some of them are the world's.",
  "Nominalists hold that only individual objects are real, even where classifying is easy and everyone agrees. Realists hold that kinds are real features of the world, even where their edges are fuzzy."),
}
out, n = [], 0
for part, kind, topic, stem, opts, a, hint, src in m.FROM_M1:
    o = list(opts)
    for i, (t, w) in enumerate(o):
        if t in EDIT:
            nt, push = EDIT[t]
            o[i] = (nt, push + " " + w); n += 1
    out.append((part, kind, topic, stem, tuple(o), a, hint, src))
hdr = io.open("bank2_week4_m1.py", encoding="utf8").read().split("FROM_M1 = ")[0]
io.open("bank2_week4_m1.py", "w", encoding="utf8").write(hdr + "FROM_M1 = " + pprint.pformat(out, width=108, sort_dicts=False) + "\n")
print(n, "answers restored")
