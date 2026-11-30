import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_exam2 import build
from bank2_week5 import ITEMS, PARTS
order={p[0]:i for i,p in enumerate(PARTS)}
items=sorted(ITEMS, key=lambda it: order[it[0]])
# the previous build had no "what was underneath the reason"; everything after it
# had shifted by one in the old positional store
OLD=[it[2] for it in items if 'what was underneath the reason' not in it[2]]
p,m,s=build(items, PARTS, "exam-2/week-5.html", "PHI2394 Week 5 Practice", "Week 5",
 "PHI 2394 B00 &middot; exam 2 practice &middot; week 5",
 "Week 5: what feminism has to do with knowing anything",
 "Crasnow and Intemann chapter 1. Multiple choice and short answer, with the source of every question marked.",
 "<b>Two classes this week, Monday 5 October and Wednesday 7 October</b>, and the Wednesday was exam 1. "
 "So the whole week is the Monday, and the one chapter belongs to it. The three parts below are the "
 "chapter's own three movements: the monkeys, the two words in the title, and the six questions.<br>"
 "<b>Her posted notes for 5 October run the whole chapter.</b> Questions marked <i>from the lecture</i> "
 "are the places where she chose the emphasis or the wording. Everything marked <i>from the reading</i> "
 "was written from the chapter itself.",
 "phi2394-e2-w5-v1", old_topics=OLD,
 clear_topics=['Why they call the definition minimalist',
               'Who was allowed to count as a knower',
               'Heart disease &middot; the reason given at the time'])
print(m,"multiple choice,",s,"short answer")
