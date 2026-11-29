import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_exam2 import build
from bank2_week6 import ITEMS as W6, PARTS as W6P
from bank2_week6_extra import EXTRA
order={p[0]:i for i,p in enumerate(W6P)}
items=sorted(W6+EXTRA, key=lambda it: order[it[0]])
p,m,s=build(items, W6P, "exam-2/week-6.html", "PHI2394 Week 6 Practice", "Week 6",
 "PHI 2394 B00 &middot; exam 2 practice &middot; week 6",
 "Week 6: how do we know, and what don't we know",
 "Crasnow and Intemann chapters 4 and 5. Multiple choice and short answer, with the source of every question marked.",
 "<b>One class this week, Wednesday 14 October</b>, because Monday was Thanksgiving. "
 "Both chapters are for that one class, so there is no stopping point in the middle: "
 "the two parts below are the two chapters.<br>"
 "<b>Her posted notes for 14 October are now in here too.</b> Questions marked "
 "<i>from the lecture</i> come from that document, which is all chapter 4 and stops at Wylie. "
 "Everything marked <i>from the reading</i> was written from the chapters.",
 "phi2394-e2-w6-v1")
print(m,"multiple choice,",s,"short answer")
