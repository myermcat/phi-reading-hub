"""Coverage gate: every proper name in a stem or a correct option must be on the cheat sheet."""
import re,sys,importlib
sys.path.insert(0,'.')
from glossary2 import GROUPS
page=open('_map2_section.html',encoding='utf-8').read()
hay=page+" "+" ".join(t+" "+w+" "+s+" "+e for _,_,rows in GROUPS for t,w,s,e in rows)
hay=re.sub(r'<[^>]+>',' ',hay)
STOP={"The","What","Which","Why","How","Her","His","Their","Week","One","Two","Three","Four","Five",
      "Six","Seven","Eight","Nine","Ten","Both","That","This","When","Where","Who","Before","After",
      "In","On","At","And","But","So","If","It","She","He","They","A","An","Ask","Find","Give","Set",
      "Produce","Explain","State","Somebody","Imagine","Start","Count","Every","Nobody","Put","Say",
      "Name","Make","Keep","Read","Look","Think","From","For","By","To","Of","With","Against","Call"}
bad=set()
for m in ("bank2_week4","bank2_week4_m1","bank2_week5","bank2_week6","bank2_week6_extra","bank2_week7"):
    mod=importlib.import_module(m)
    items=next(getattr(mod,n) for n in ("ITEMS","EXTRA","FROM_M1") if hasattr(mod,n))
    for it in items:
        txt=re.sub(r'<[^>]+>','',it[3])
        if it[1]=='mcq': txt+=" "+re.sub(r'<[^>]+>','',it[4][it[5]-1][0])
        for n in re.findall(r"\b([A-Z][a-z]{3,})\b",txt):
            if n in STOP: continue
            if n not in hay: bad.add((m,n))
for m,n in sorted(bad): print("MISSING",n,"|",m)
print("clean" if not bad else "%d missing"%len(bad))
