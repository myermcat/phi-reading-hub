import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_exam2 import build
from bank2_week6 import ITEMS as W6, PARTS as W6P
from bank2_week6_extra import EXTRA
order={p[0]:i for i,p in enumerate(W6P)}
items=sorted(W6+EXTRA, key=lambda it: order[it[0]])

# Cut to thirty, 30 November. The drops are the repeats, the bookkeeping, and the items that
# hang on a name her notes never say. The rod and frame had two questions where one carries the
# apparatus; inductive risk had four places; Longino's housework case is the Brines question in
# other words; standpoint had seven items across Harding, Wylie and the short answers; and the
# two questions about how the chapter handles itself test the chapter rather than the argument.
DROP = {
 'The rod and frame test &middot; what you actually have to do',
 'The nine phases &middot; the two warnings',
 'The nine phases &middot; which ones this chapter is about',
 'Inductive risk &middot; both directions',
 'Inductive risk, in her words',
 'Longino &middot; the housework case',
 'Longino &middot; what diversity is for',
 'Wylie &middot; where standpoint gets in',
 'Wylie &middot; a purpose specific epistemic stance',
 'What standpoint theory does to objectivity',
 'How values get into research',
 'Ignorance &middot; the thing most people get wrong',
 'The two quotations put side by side',
 'The fifth kind &middot; loving ignorance',
 'The difficulty the chapter raises against itself',
 'Chapter 5 &middot; why not knowing needs explaining',
}
items=[it for it in items if it[2] not in DROP]
# three items were swapped for new ones at the same positions, so an answer stored
# against one of them belongs to a question that no longer exists and is dropped
WAS={'The social value management ideal': 'Methodological and agent objectivity',
     'Wylie &middot; a purpose specific epistemic stance': 'What the Brines example is for',
     'What standpoint theory does to objectivity': 'Harding and Wylie &middot; whether the advantage is automatic'}
OLD=[WAS.get(it[2], it[2]) for it in items]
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
 "phi2394-e2-w6-v1", old_topics=OLD)
print(m,"multiple choice,",s,"short answer")
