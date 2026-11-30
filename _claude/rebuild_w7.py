import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_exam2 import build
from bank2_week7 import ITEMS, PARTS
order={p[0]:i for i,p in enumerate(PARTS)}
items=sorted(ITEMS, key=lambda it: order[it[0]])
p,m,s=build(items, PARTS, "exam-2/week-7.html", "PHI2394 Week 7 Practice", "Week 7",
 "PHI 2394 B00 &middot; exam 2 practice &middot; week 7",
 "Week 7: which values belong in science, and who decides",
 "Three chapters of the Routledge Handbook, the three her posted notes cover. Multiple choice and short answer, with the source of every question marked.",
 "<b>Two classes this week, Monday 19 October and Wednesday 21 October</b>, the last before reading week. "
 "Du Ch&acirc;telet is the Monday, and Nelson on biology runs across both. Intemann is the Wednesday.<br>"
 "<b>Chapter 19, Giordano on science for the people, is not in here.</b> Her posted notes for 19 and 21 October "
 "cover the other three chapters and say nothing about that one, so the questions follow the notes. "
 "Questions marked <i>from the lecture</i> are the places where the notes chose the emphasis or the wording.",
 "phi2394-e2-w7-v1")
print(m,"multiple choice,",s,"short answer")
