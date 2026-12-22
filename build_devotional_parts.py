#!/usr/bin/env python3
"""Write the home page's small devotional files from devotionals.json.

The home page shows one devotional's verse and reflection, but it used to
fetch the whole of devotionals.json (about 360 KB) to get them. This writes
docs/devotionals/preview-<n>.json, each holding the verse and reflection for
PART days (preview-0 is days 0-29, preview-1 is days 30-59, ...), so the home
page fetches about 10 KB. devotional.html still reads the full file, since it
shows the prayer and application and steps between days.

    python3 build_devotional_parts.py           # write
    python3 build_devotional_parts.py --check   # exit 1 if a part is stale

Run it after any change to docs/devotionals.json. check_site.py fails while
the parts are out of date. New River gets the folder through the usual sync.
"""
import json
import os
import sys

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
OUT = os.path.join(DOCS, "devotionals")
PART = 30


def parts(docs=DOCS):
    data = json.load(open(os.path.join(docs, "devotionals.json"), encoding="utf-8"))
    out = {}
    for n in range(0, len(data), PART):
        items = [{"verse": d["verse"], "reflection": d["reflection"]} for d in data[n:n + PART]]
        body = {"total": len(data), "start": n, "items": items}
        out[f"preview-{n // PART}.json"] = json.dumps(body, ensure_ascii=False, separators=(",", ":")) + "\n"
    return out


def stale(docs=DOCS):
    """Names of parts that are missing or differ from devotionals.json."""
    out_dir = os.path.join(docs, "devotionals")
    bad = []
    for name, text in parts(docs).items():
        path = os.path.join(out_dir, name)
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
            bad.append(name)
    return bad


def main():
    if "--check" in sys.argv:
        bad = stale()
        print(f"{len(bad)} stale part(s)" + (": " + ", ".join(bad) if bad else ""))
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    written = 0
    for name, text in parts().items():
        path = os.path.join(OUT, name)
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
            open(path, "w", encoding="utf-8").write(text)
            written += 1
    print(f"{len(parts())} parts, {written} written")


if __name__ == "__main__":
    main()
