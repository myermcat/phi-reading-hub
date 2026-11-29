# -*- coding: utf-8 -*-
"""Move the detail out of an over-long correct option and into its explanation.

exam-prep.md: the option carries the claim and the explanation carries the detail.
Splits at the first sentence end, semicolon, or subordinating comma, keeping at
least 40 characters so the claim still stands on its own.
"""
import re, sys, importlib, io

CUTS = [". ", "; ", ", because ", ", since ", ", so ", ", which ", ", and ", ", where "]
strip = lambda x: re.sub(r"<[^>]+>", "", x)

def split_once(t):
    best = None
    for c in CUTS:
        i = t.find(c)
        while i != -1:
            head = t[:i + (1 if c == ". " else 0)].strip()
            if len(strip(head)) >= 40:
                if best is None or i < best[0]: best = (i, c, head, t[i+len(c):].strip())
                break
            i = t.find(c, i + 1)
    return best

def rebalance(modname, limit=1.6, target=1.35):
    sys.path.insert(0, ".")
    m = importlib.import_module(modname)
    items = next(getattr(m, n) for n in ("ITEMS","EXTRA","FROM_M1") if hasattr(m, n))
    path = modname + ".py"
    src = io.open(path, encoding="utf8").read()
    done = []
    for it in items:
        part, kind, topic, stem, opts, a, hint, src_tag = it
        if kind != "mcq": continue
        L = [len(strip(t)) for t, _ in opts]
        mw = (sum(L) - L[a-1]) / 3.0
        if L[a-1] <= limit * mw: continue
        text, why = opts[a-1]
        sp = split_once(text)
        if not sp:
            done.append((strip(topic), "NO SPLIT", strip(text))); continue
        _, c, head, tail = sp
        if c not in (". ",):
            word = c.strip(", ;")
            tail = ((word[0].upper() + word[1:] + " ") if word else "") + tail
        tail = tail[0].upper() + tail[1:] if tail else tail
        new_text = head if head.endswith(('.', '?', '!')) else head + "."
        new_why = tail.rstrip() + " " + why
        if text not in src or why not in src:
            done.append((strip(topic), "NOT FOUND IN SOURCE", new_text)); continue
        # keep the file parseable: a literal may be single-quoted, so no straight
        # apostrophes may be introduced into text that did not already carry one
        q_text = src[src.index(text)-1]
        q_why = src[src.index(why)-1]
        if q_text == "'" and "'" in new_text and "'" not in text:
            done.append((strip(topic), "QUOTE CLASH", new_text)); continue
        if q_why == "'" and "'" in new_why and "'" not in why:
            new_why = new_why.replace("'", "\u2019")
        src = src.replace(text, new_text, 1).replace(why, new_why, 1)
        done.append((strip(topic), "ok", strip(new_text)))
    io.open(path, "w", encoding="utf8").write(src)
    return done

if __name__ == "__main__":
    for mod in sys.argv[1:]:
        for t, s, x in rebalance(mod):
            print("  %-44s %-9s %s" % (t[:44], s, x[:90]))
