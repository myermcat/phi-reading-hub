"""Move the detail out of a correct option and into its explanation.

exam-prep.md: the option carries the claim and the explanation carries the detail.
A correct option visibly longer than its distractors is a free mark, and a student
learns to count characters inside an hour.
"""
import re, sys, importlib

def sentences(t):
    # split on sentence ends that are not inside a tag
    parts, buf, depth = [], "", 0
    i = 0
    while i < len(t):
        c = t[i]
        if c == "<": depth += 1
        elif c == ">": depth -= 1
        buf += c
        if depth == 0 and c in ".?!" and i + 1 < len(t) and t[i+1] == " ":
            parts.append(buf.strip()); buf = ""
            i += 1
        i += 1
    if buf.strip(): parts.append(buf.strip())
    return parts

def fix(items, limit=1.45):
    out, moved = [], []
    for it in items:
        part, kind, topic, stem, opts, a, hint, src = it
        if kind != "mcq":
            out.append(it); continue
        strip = lambda x: re.sub(r"<[^>]+>", "", x)
        L = [len(strip(t)) for t, _ in opts]
        mw = (sum(L) - L[a-1]) / 3.0
        if L[a-1] <= limit * mw:
            out.append(it); continue
        text, why = opts[a-1]
        ss = sentences(text)
        keep, rest = [], []
        for s in ss:
            if not keep or len(strip(" ".join(keep))) < 34: keep.append(s)
            else: rest.append(s)
        if not rest:
            out.append(it); moved.append((topic, "UNSPLITTABLE")); continue
        new_text = " ".join(keep)
        new_why = " ".join(rest) + " " + why
        opts = list(opts); opts[a-1] = (new_text, new_why)
        out.append((part, kind, topic, stem, tuple(opts), a, hint, src))
        moved.append((topic, strip(new_text)))
    return out, moved

if __name__ == "__main__":
    sys.path.insert(0, ".")
    m = importlib.import_module(sys.argv[1])
    items = getattr(m, "ITEMS", None) or m.EXTRA
    new, moved = fix(items)
    for t, s in moved: print("  ", re.sub(r"<[^>]+>", "", t)[:40], "->", s[:110])
    print(len(moved), "shortened")
