# -*- coding: utf-8 -*-
"""The final cheat sheet web page, from the same glossary3.py the printed one reads."""
import os, re, sys
HERE=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(HERE)
sys.path.insert(0,HERE)
from glossary3 import GROUPS

def read(n): return open(os.path.join(HERE,n),encoding='utf-8').read()

def slug(t):
    s=re.sub(r"<[^>]+>","",t).lower(); s=re.sub(r"&[a-z]+;","",s)
    return "t-"+re.sub(r"[^a-z0-9]+","-",s).strip("-")

def nav():
    out=['  <nav class="rail" aria-label="On this page">','    <div class="k">On this page</div>']
    for gid,title,_ in GROUPS:
        out.append('    <a href="#%s">%s</a>'%(gid,title))
    out.append('  </nav>')
    return "\n".join(out)+"\n"

def body():
    out=[]
    for gid,title,rows in GROUPS:
        out.append('    <section class="gl">')
        out.append('      <h3 id="%s">%s</h3>'%(gid,title))
        open_dl=False
        for term,who,txt in rows:
            if isinstance(txt,list):
                if open_dl: out.append('      </dl>'); open_dl=False
                out.append('      <p class="tcap"><b>%s</b>%s</p>'%(term,(' '+who) if who else ''))
                out.append('      <dl class="mini">')
                for key,val in txt:
                    v=val[0].upper()+val[1:] if val[:1].isalpha() else val
                    out.append('        <div><dt id="%s">%s</dt><dd>%s</dd></div>'%(slug(key),key,v))
                out.append('      </dl>')
                continue
            if not term:
                if open_dl: out.append('      </dl>'); open_dl=False
                out.append('      <p class="prose">%s</p>'%txt)
                continue
            if not open_dl: out.append('      <dl>'); open_dl=True
            w='<span class="who">%s</span>'%who if who else ''
            t=txt[0].upper()+txt[1:] if txt[0].isalpha() else txt
            out.append('        <div><dt id="%s">%s%s</dt><dd>%s</dd></div>'%(slug(term),term,w,t))
        if open_dl: out.append('      </dl>')
        out.append('    </section>'); out.append('')
    return "\n".join(out)

if __name__=="__main__":
    head=read('_cheat_head.html')
    head=head.replace('PHI2394 Exam 1 Cheat Sheet','PHI2394 Final Cheat Sheet')
    head=head.replace('<a href="./">Exam 1 practice</a>','<a href="./">Final practice</a>')
    head=head.replace('</style>','''  .prose{font-family:var(--display);font-size:15.5px;line-height:1.55;max-width:68ch;margin:0 0 9px}
  dl dt[id]{scroll-margin-top:96px}
  .tcap{font-family:var(--mono);font-size:11px;letter-spacing:.07em;text-transform:uppercase;
        color:var(--muted);margin:4px 0 -6px}
  .tcap b{color:var(--accent);font-weight:500}
  dl.mini{border-color:var(--accent-wash)}
  dl.mini>div{background:var(--sunk)}
  dl.mini dt{color:var(--accent)}
</style>''',1)
    mid=read('_cheat_mid.html').replace('  </nav>','',1)
    mid=re.sub(r'<div class="eyebrow">.*?</div>',
       '<div class="eyebrow">PHI 2394 B00 &middot; final &middot; 12 December</div>',mid,flags=re.S)
    mid=re.sub(r'<h1>.*?</h1>','<h1>What to carry into the final</h1>',mid,flags=re.S)
    mid=re.sub(r'<p class="standfirst">.*?</p>',
       '<p class="standfirst">The names, the years, who said what, and the chains, which are the '
       'things that cannot be worked out in the room. Reasoning that can be done on the spot is left off, '
       'because the sheet is one side.</p>',mid,flags=re.S,count=1)
    mid=re.sub(r'<p class="standfirst" style="margin-top:9px.*?</p>',
       '<p class="standfirst" style="margin-top:9px;font-size:16px">Weeks 8, 10, 11 and 12 carry most '
       'of it, since the forty-five questions are mostly on those, and the exam 1 and exam 2 sheets go '
       'in alongside this one with the older terms on them. The last block is the critical response '
       'written out at 600 words. <a href="PHI2394%20final%20cheat%20sheet.pdf">The one-page PDF</a> is the thing to '
       'print, and <a href="PHI2394%20final%20cheat%20sheet.docx">the Word version</a> is beside it '
       'for editing.</p>',mid,flags=re.S)
    mid=re.sub(r'<section>\s*<h2 id="map">.*?</section>','',mid,flags=re.S)
    page=head+nav()+mid+body()+read('_cheat_tail.html')
    p=os.path.join(REPO,'final','cheat-sheet.html')
    open(p,'w',encoding='utf-8').write(page)
    print('built final/cheat-sheet.html,',sum(len(g[2]) for g in GROUPS),'terms,',len(page),'bytes')
