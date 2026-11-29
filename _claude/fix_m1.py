# -*- coding: utf-8 -*-
import sys, io, pprint, importlib
sys.path.insert(0, ".")
m = importlib.import_module("bank2_week4_m1")
# (option text now -> (new option text, text pushed to the front of its explanation or None))
EDIT = {
"34 of the 55, and those who had worked with a laureate before doing their own important research won at an average age of 44, against 53 for the others.":
 ("34 of the 55, and they won their own prizes about nine years earlier.",
  "Those who had worked with a laureate before doing their own important research won at an average age of 44, against 53 for the others."),
"It is often placed in the hands of the most influential, or of institutions with a history of success and public trust built largely by having been around a long time.":
 ("It is often placed in the hands of the most influential people and institutions.",
  "Those institutions have a history of success and public trust built largely by having been around a long time."),
"Success breeds success, which makes scientific success look elitist and idiosyncratic where it had looked merit based.":
 ("Success breeds success, so a small early advantage compounds.",
  "Which makes scientific success look elitist and idiosyncratic where it had looked merit based."),
"It was a dark age for women, because more men were hired into the institutions where women had been working during the war.":
 ("It was a dark age for women, because the expansion hired men.",
  "More men were hired into the institutions where women had been working during the war."),
"Roughly three extra papers in Nature or Science, or about 20 extra papers in an excellent specialist journal.":
 ("Roughly three extra papers in Nature or Science.",
  "Or about 20 extra papers in an excellent specialist journal, to be scored as competent as a male colleague."),
"Smaller labs, worse startup conditions such as lower grants or salary and more teaching in place of research.":
 ("Smaller labs and worse starting conditions, negotiated one at a time.",
  "Lower start-up grants, lower salary, and more teaching in place of research."),
"The intuition that truths depend mostly on the natural world and only slightly on the people who articulate them: there is a way the world is.":
 ("The intuition that there is a way the world is, and that it can be discovered.",
  "Truths depend mostly on the natural world and only slightly on the people who articulate them."),
"That to an outside observer the laboratory is a site of action from which nature is as much as possible excluded.":
 ("That a laboratory is a place from which nature has been excluded as far as possible.", None),
"A theory is built on real observations, and the observations alone do not determine which theory you should build.":
 ("The observations alone never determine which theory you should build.",
  "A theory is built on real observations, and they underdetermine it."),
"Building the artifact and building the environment in which it can function at the same time, by enrolling raw materials, skills, knowledge, capital and people who may not be immediately compatible.":
 ("Building the artifact and the environment it needs at the same time.",
  "It means enrolling raw materials, skills, knowledge, capital and people who may not be immediately compatible."),
# thin distractors, brought up so the right answer stops being the long one
"Nothing. The study found scores were equal.": ("Nothing at all, since the study found the scores were equal.", None),
"A recommendation from a senior male colleague.": ("A recommendation from a senior male colleague in the same field.", None),
"A doctorate from a more prestigious institution.": ("A doctorate from a more prestigious institution than his.", None),
"Through explicitly hostile supervisors.": ("Through supervisors who are explicitly hostile to women in the field.", None),
"That laboratory results are fabricated.": ("That laboratory results are fabricated by the people who report them.", None),
"Scientists who publish early are penalised later.": ("Scientists who publish early in a career are penalised for it later.", None),
"It ended women's exclusion from laboratory science.": ("It brought women's exclusion from laboratory science to an end.", None),
"The view that only what can be measured is real.": ("The view that only the things which can be measured are real.", None),
"That laboratories are too small to contain natural phenomena.": ("That laboratories are too small to contain real natural phenomena.", None),
"The view that scientific theories are useful fictions.": ("The view that scientific theories are no more than useful fictions.", None),
"It is allocated by lottery among qualified applicants.": ("It is allocated by lottery among all the qualified applicants.", None),
"Combining several incompatible technologies into one product.": ("Combining several incompatible technologies into a single product.", None),
"The data are usually wrong, so theories go beyond them.": ("The data are usually wrong, so a theory has to go beyond them.", None),
"Theories come first and data are gathered to support them.": ("Theories come first, and the data are gathered afterwards to support them.", None),
}
out, n = [], 0
for part, kind, topic, stem, opts, a, hint, src in m.FROM_M1:
    o = list(opts)
    for i, (t, w) in enumerate(o):
        if t in EDIT:
            nt, push = EDIT[t]
            o[i] = (nt, (push + " " + w) if push else w); n += 1
    out.append((part, kind, topic, stem, tuple(o), a, hint, src))
hdr = io.open("bank2_week4_m1.py", encoding="utf8").read().split("FROM_M1 = ")[0]
io.open("bank2_week4_m1.py", "w", encoding="utf8").write(hdr + "FROM_M1 = " + pprint.pformat(out, width=108, sort_dicts=False) + "\n")
print(n, "options edited")
