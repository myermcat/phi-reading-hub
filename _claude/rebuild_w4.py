import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_exam2 import build
from bank2_week4 import ITEMS as NEW, PARTS as W4P
from bank2_week4_m1 import FROM_M1
order={p[0]:i for i,p in enumerate(W4P)}
items=sorted(list(FROM_M1)+list(NEW), key=lambda it: order[it[0]])
p,m,s=build(items, W4P, "exam-2/week-4.html", "PHI2394 Week 4 Practice", "Week 4",
 "PHI 2394 B00 &middot; exam 2 practice &middot; week 4",
 "Week 4: who gets rewarded, and what constructed means",
 "Sismondo chapters 4 and 6. Multiple choice and short answer, with the source of every question marked.",
 "<b>Two classes, one chapter each.</b> Monday 28 September was chapter 4 on stratification, "
 "Wednesday 30 September was chapter 6 on social construction, and the two parts below follow that split.<br>"
 "<b>Everything for this week is on this page.</b> The twenty-five questions written for midterm 1, "
 "when it was unclear whether week 4 was in scope, are here too. Exam 2 covers weeks 4 to 7, "
 "which settles it.",
 "phi2394-e2-w4-v1")
print(m,"multiple choice,",s,"short answer")
