import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_exam2 import build
from bank2_week7 import ITEMS, PARTS
order={p[0]:i for i,p in enumerate(PARTS)}
items=sorted(ITEMS, key=lambda it: order[it[0]])
p,m,s=build(items, PARTS, "exam-2/week-7.html", "PHI2394 Week 7 Practice", "Week 7",
 "PHI 2394 B00 &middot; exam 2 practice &middot; week 7",
 "Week 7: which values belong in science, and who decides",
 "Four chapters of the Routledge Handbook. Multiple choice and short answer, with the source of every question marked.",
 "<b>Two classes this week, Monday 19 October and Wednesday 21 October</b>, the last before reading week. "
 "The reading list gives the four chapters together without saying which class takes which, so the parts below "
 "follow the split the reading guide uses: Du Ch&acirc;telet and Nelson on the Monday, Intemann and Giordano "
 "on the Wednesday.<br>"
 "<b>Her posted notes cover three of the four.</b> Questions marked <i>from the lecture</i> come from the notes "
 "for 19 and 21 October, which run chapter 3, then chapters 20 and 15. Chapter 19 is in no lecture note, so every "
 "Giordano question was written from the chapter itself.",
 "phi2394-e2-w7-v1")
print(m,"multiple choice,",s,"short answer")
