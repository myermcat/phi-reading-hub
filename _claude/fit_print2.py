"""Find the smallest cut that puts the printed sheet on two sides.

Trims the longest glossary entries first, since the map already carries their cases, and
reports what it took. The result is written back into print_data2.py as TRIM.
"""
import io,re,sys,subprocess,importlib
sys.path.insert(0,'.')
from glossary2 import GROUPS
rows=[(t,len((s or '')+(e or ''))) for _,_,rs in GROUPS for t,w,s,e in rs]
rows.sort(key=lambda r:-r[1])

def write_trim(n):
    t=io.open('print_data2.py',encoding='utf-8').read()
    t=re.sub(r"TRIM = .*", "TRIM = %r" % (set(x[0] for x in rows[:n]) or set(),), t, flags=re.S)
    io.open('print_data2.py','w',encoding='utf-8').write(t)

def pages():
    for m in list(sys.modules):
        if m.startswith(('print_data2','build_docx2','glossary2')): del sys.modules[m]
    b=importlib.import_module('build_docx2')
    p=b.build()
    out=subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",
                        p.rsplit('/',1)[0],p],capture_output=True)
    pdf=p[:-5]+".pdf"
    return len(re.findall(rb"/Type\s*/Page[^s]",open(pdf,"rb").read())),p,pdf

for n in (0,20,40,60,80,102):
    write_trim(n)
    k,_,_=pages()
    print("trim",n,"->",k,"pages")
    if k<=2:
        print("fits at trim",n); break
