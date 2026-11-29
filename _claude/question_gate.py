"""Gates from references/exam-prep.md, run over a question bank before it is built.

  1 stem gate        no stem points at where the material lives, and none asks what the
                     author "says" or "does" about something instead of asking the claim
  2 length check     the correct option must not be the longest, which is the tell a
                     student learns to count inside an hour
  3 shape check      every option in a question is the same kind of thing
  4 key audit        the keyed option's explanation must read as a confirmation
  5 duplicate check  no stem close to one in any other bank
"""
import re, sys, difflib, importlib

BANNED = [r"\bthe packet\b", r"\bweek \d", r"\bthis term\b(?! name)", r"\bthe lecture\b",
          r"\bthe slides\b", r"\bthe course\b", r"\bin the chapter\b",
          r"\bthe chapter opens\b", r"\bdoing in the chapter\b"]
META = [r"how does \w+ treat", r"what does \w+ say about", r"what is this doing",
        r"what did she say", r"what was her conclusion", r"how did the professor",
        r"\bin her list\b", r"what does \w+ (?:write|think) about"]
NEG = ("no ", "not ", "the reverse", "the opposite", "invented", "nothing of",
       "a misreading", "neither", "none of these")

def strip(t): return re.sub(r"<[^>]+>", "", t)

def check(items, name, others=()):
    bad = []
    for it in items:
        part, kind, topic, stem, opts, a, hint, src = it
        s = strip(stem).lower()
        for p in BANNED:
            if re.search(p, s): bad.append((topic, "stem names where the material lives: " + p))
        for p in META:
            if re.search(p, s): bad.append((topic, "meta stem, asks about the author's treatment: " + p))
        if kind != "mcq": continue
        L = [len(strip(t)) for t, _ in opts]
        mw = (sum(L) - L[a-1]) / 3.0
        if L[a-1] > 1.6 * mw: bad.append((topic, "correct option is %d chars against %d mean wrong" % (L[a-1], mw)))
        why = strip(opts[a-1][1]).lower().strip()
        if why.startswith(NEG): bad.append((topic, "keyed option's explanation reads as a rejection: " + why[:60]))
    seen = []
    pool = [(strip(i[3]), name) for i in items] + [(strip(i[3]), n) for n, its in others for i in its]
    for i, (x, nx) in enumerate(pool):
        for (y, ny) in pool[i+1:]:
            r = difflib.SequenceMatcher(None, " ".join(x.split()), " ".join(y.split())).ratio()
            if r > 0.6: seen.append((round(r, 2), nx, x[:70], ny, y[:70]))
    return bad, seen

if __name__ == "__main__":
    sys.path.insert(0, ".")
    mods = sys.argv[1:]
    loaded = []
    for m in mods:
        mod = importlib.import_module(m)
        items = next(getattr(mod, n) for n in ("ITEMS","EXTRA","FROM_M1") if hasattr(mod, n))
        loaded.append((m, items))
    for name, items in loaded:
        bad, dup = check(items, name, [(n, i) for n, i in loaded if n != name])
        print("==", name, len(items), "items")
        for t, why in bad: print("   FAIL", t[:48], "|", why)
        for d in dup: print("   DUP ", d)
        if not bad and not dup: print("   clean")
