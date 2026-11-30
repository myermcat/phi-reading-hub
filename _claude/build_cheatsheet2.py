"""Assemble the exam 2 cheat sheet: the exam 1 shell, a generated nav, the map, the glossary.

The glossary comes from glossary2.py, which the printed version reads as well.
"""
import os, re, sys
HERE=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(HERE)
sys.path.insert(0,HERE)
from glossary2 import GROUPS

PEOPLE=[("p-merton","Stratification"),("p-construction","Social construction"),
        ("p-six","The six questions"),("p-hrdy","The coy female"),
        ("p-haraway","Haraway and situated knowledge"),("p-phases","The nine phases"),
        ("p-longino","Longino"),("p-harding","Harding and Wylie"),("p-agnotology","Agnotology"),
        ("p-duchatelet","Du Ch&acirc;telet"),("p-biology","Darwin and sexual selection"),
        ("p-intemann","Intemann")]

def nav():
    out=['  <nav class="rail" aria-label="On this page">','    <div class="k">On this page</div>',
         '    <a href="#map">The map</a>']
    for i,(pid,name) in enumerate(PEOPLE,1):
        out.append('    <a class="sub" href="#%s"><i>%d</i>%s</a>'%(pid,i,name))
    out.append('    <a href="#twice">Who turns up twice</a>')
    out.append('    <a href="#index">Every term, A to Z</a>')
    out.append('    <a href="#glossary">Glossary</a>')
    for gid,title,_ in GROUPS:
        out.append('    <a class="sub" href="#%s"><i></i>%s</a>'%(gid,title))
    out.append('  </nav>')
    return "\n".join(out)+"\n"

def sortkey(term):
    s = re.sub(r"<[^>]+>", "", term).lower()
    s = re.sub(r"&[a-z]+;", "", s)
    for lead in ("the ", "a ", "an ", "her "):
        if s.startswith(lead): s = s[len(lead):]
    return s

def slug(term):
    s = re.sub(r"<[^>]+>", "", term).lower()
    s = re.sub(r"&[a-z]+;", "", s)
    return "t-" + re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def index(all_rows):
    """Every term in one alphabetical run, so a term is found without knowing its week."""
    items = sorted(all_rows, key=lambda r: sortkey(r[0]))
    out = ['    <section>', '      <h2 id="index">Every term, A to Z</h2>',
           '      <p>The glossary below is grouped by week. This is the same %d terms in one '
           'alphabetical run, for finding one in the room.</p>' % len(items),
           '      <p class="az">']
    out.append("        " + " &middot;\n        ".join(
        '<a href="#%s">%s</a>' % (slug(term), re.sub(r"<[^>]+>", "", term)) for term, _, _, _ in items))
    out += ['      </p>', '    </section>', '']
    return "\n".join(out)

def glossary():
    n=sum(len(g[2]) for g in GROUPS)
    out=['    <section>','      <h2 id="glossary">Glossary</h2>',
         '      <p>%d terms, grouped by the week they come from and alphabetical inside each week. '
         'Each one is written to make sense read on its own.</p>'%n,'    </section>','']
    for gid,title,rows in GROUPS:
        out.append('    <section class="gl">')
        out.append('      <h3 id="%s">%s</h3>'%(gid,title))
        out.append('      <dl>')
        for term,who,short,extra in sorted(rows, key=lambda r: sortkey(r[0])):
            w='<span class="who">%s</span>'%who if who else ''
            body=short[0].upper()+short[1:]+'.'
            if extra: body+=' '+extra
            out.append('        <div><dt id="%s">%s%s</dt><dd>%s</dd></div>'%(slug(term),term,w,body))
        out.append('      </dl>'); out.append('    </section>'); out.append('')
    return "\n".join(out)

def read(n): return open(os.path.join(HERE,n),encoding='utf-8').read()

if __name__=="__main__":
    head=read('_cheat_head.html').replace('</style>',
      '  .az{font-size:14.5px;line-height:2.05;color:var(--muted)}\n'
      '  .az a{color:var(--ink-soft);text-decoration:none;border-bottom:1px solid var(--rule)}\n'
      '  .az a:hover{color:var(--accent);border-color:var(--accent)}\n'
      '  dl dt[id]{scroll-margin-top:96px}\n</style>', 1).replace('PHI2394 Exam 1 Cheat Sheet','PHI2394 Exam 2 Cheat Sheet')\
                                 .replace('<a href="./">Exam 1 practice</a>','<a href="./">Exam 2 practice</a>')
    mid=read('_cheat_mid.html').replace('  </nav>','',1)
    mid=re.sub(r'<div class="eyebrow">.*?</div>',
               '<div class="eyebrow">PHI 2394 B00 &middot; exam 2 &middot; weeks 4 to 7</div>',mid,flags=re.S)
    mid=re.sub(r'<p class="standfirst">Two things only.*?</p>',
               '<p class="standfirst">Two things only, as asked: who argued what and in what order, '
               'then every term the four weeks use with a plain definition.</p>',mid,flags=re.S)
    mid=re.sub(r'<p class="standfirst" style="margin-top:9px.*?</p>',
               '<p class="standfirst" style="margin-top:9px;font-size:16px">Weeks 4 to 7: credit and '
               'construction, who knows, how we know and what we do not, and which values belong in '
               'science. The twelve cards run in the order the argument is built, and the week is '
               'marked on each one. <a href="PHI2394%20exam%202%20cheat%20sheet.pdf">The two-page PDF</a> '
               'is laid out for one double-sided A4, with the map on one side and the glossary on the '
               'other, and <a href="PHI2394%20exam%202%20cheat%20sheet.docx">the Word version</a> is '
               'beside it. Thirty-two glossary entries keep their example on the printed sheet and the '
               'rest are cut to the definition, which is what two sides hold.</p>',mid,flags=re.S)
    allrows=[r for _,_,rows in GROUPS for r in rows]
    page=head+nav()+mid+read('_map2_section.html')+index(allrows)+glossary()+read('_cheat_tail.html')
    p=os.path.join(REPO,'exam-2','cheat-sheet.html')
    open(p,'w',encoding='utf-8').write(page)
    print('built exam-2/cheat-sheet.html,',sum(len(g[2]) for g in GROUPS),'terms,',len(page),'bytes')
