#!/usr/bin/env python3
"""Load the study scripts on the pages that use them, right after the
site/script.js tag:

    chapter pages, index.html   account.js, study.js (highlights, bookmarks,
                                "pick up where you left off"), progress.js
                                (chapters studied, streaks), plans-data.js and
                                plans.js (reading plans), translations.js
                                (other-language Bibles), i18n.js (labels);
                                chapter pages also get audio.js (Listen) and
                                lookups.js (tap a name, place or term)
    plans.html                  account.js, progress.js, plans-data.js,
                                plans.js, i18n.js (the app's Plans tab)
    notes.html                  account.js, i18n.js
    every other page with       i18n.js, so the app's bottom bar follows the
    site/script.js              reader's language everywhere
    every page above            search.js last (site search: the search button
                                or box, and search.html itself)

Files that change are stamped with ?v=<hash of that file> so a new version is
fetched fresh, the way add_mapgeo_maps.py stamps mapgeo.js. Idempotent: a
second run changes 0 files.

    python3 add_study_scripts.py           # write
    python3 add_study_scripts.py --check   # report only

Run in bible-study, then sync New River as usual. These files are mirrored
by the sync like any other new file under docs/site/.
"""
import hashlib
import os
import re
import sys

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
CHAPTER = re.compile(r"^(\d?[a-z]+?)(\d+)\.html$")
SCRIPT_JS = re.compile(r'(<script src="site/script\.js(?:\?v=[^"]*)?"></script>)')
OURS = re.compile(r'\n?[ \t]*<script src="site/(?:account|study|progress|plans-data|plans|translations|original|friends-strip|chapter-notes|i18n|audio|lookups|search)\.js(?:\?v=[^"]*)?"></script>')
FULL = ["account", "study", "progress", "plans-data", "plans", "translations", "original", "friends-strip", "chapter-notes", "i18n"]
STAMPED = {"account", "study", "progress", "plans-data", "plans", "translations", "original", "friends-strip", "chapter-notes", "i18n", "audio", "lookups", "search"}


def main():
    check = "--check" in sys.argv
    stamp = {n: hashlib.sha256(open(os.path.join(DOCS, "site", n + ".js"), "rb").read()).hexdigest()[:8] for n in STAMPED}
    changed = problems = pages = 0
    for name in sorted(os.listdir(DOCS)):
        if not name.endswith(".html"):
            continue
        path = os.path.join(DOCS, name)
        text = open(path, encoding="utf-8").read()
        stripped = OURS.sub("", text)
        m = SCRIPT_JS.search(stripped)
        if not m:
            continue
        if CHAPTER.match(name) and 'class="scripture-container"' in text:
            want = FULL + ["audio", "lookups"]   # audio after translations.js, whose switchTranslation() it wraps; lookups: tap-to-open names (build_lookups.py)
        elif name == "index.html":
            want = FULL
        elif name == "plans.html":
            want = ["account", "progress", "plans-data", "plans", "i18n"]
        elif 'src="site/account.js' in text:
            want = ["account", "i18n"]          # notes.html, memory.html: pages with their own sign-in
        else:
            want = ["i18n"]
        want = want + ["search"]                # site search: the way in on every page, and search.html itself
        pages += 1
        indent = re.search(r"([ \t]*)$", stripped[: m.start()]).group(1)
        tags = "".join(f'\n{indent}<script src="site/{n}.js' + (f'?v={stamp[n]}' if n in stamp else "") + '"></script>' for n in want)
        new = stripped[: m.end()] + tags + stripped[m.end():]
        if new != text:
            changed += 1
            if not check:
                open(path, "w", encoding="utf-8").write(new)
    print(f"pages {pages}, {'would change' if check else 'changed'} {changed}, problems {problems}, "
          + ", ".join(f"{n}.js v={v}" for n, v in sorted(stamp.items())))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
