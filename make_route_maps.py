#!/usr/bin/env python3
"""Draw the route maps on the Bible-book study pages.

Each map is an inline SVG drawn from the same Natural Earth coastlines that
site/mapgeo.js ships (decoded from its BASE data), with places at real
coordinates and simplified routes. The SVG goes between marker comments
inside the named section, so a second run replaces it rather than adding
another:

    <!-- route-map:pauls-journeys-1 --> ... <!-- /route-map:pauls-journeys-1 -->

Styles are one <style id="route-map-css"> block per page. Colors are map
literals with lighter dark-mode versions, like the Crusades maps.

    python3 make_route_maps.py           # write
    python3 make_route_maps.py --check   # exit 1 if a page would change

Routes are simplified and labeled so. Where the route itself is debated
(the Exodus), the caption says so.
"""
import json
import math
import os
import re
import sys

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
ALPHA = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
IDX = {c: i for i, c in enumerate(ALPHA)}
Q = 500

_js = open(os.path.join(DOCS, "site", "mapgeo.js"), encoding="utf-8").read()
_i = _js.find("var BASE = ")
_j = _js.find("};", _i)
BASE = json.loads(_js[_i + len("var BASE = "):_j + 1])


def decode(st):
    pts, x, y, i, n = [], 0, 0, 0, len(st)
    while i < n:
        for axis in (0, 1):
            v = sh = 0
            while True:
                d = IDX[st[i]]
                i += 1
                v += (d & 31) * (2 ** sh)
                sh += 5
                if d < 32:
                    break
            dv = -(v + 1) / 2 if v % 2 else v / 2
            if axis == 0:
                x += dv
            else:
                y += dv
        pts.append((x / Q, y / Q))
    return pts


def merc(lat):
    return -(math.log(math.tan(math.pi / 4 + lat * math.pi / 360)) * 180 / math.pi)


def simplify(pts, eps):
    if len(pts) < 3:
        return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(dx, dy)
    best, far = 0, 0
    for k in range(1, len(pts) - 1):
        p = pts[k]
        d = (abs(dy * p[0] - dx * p[1] + b[0] * a[1] - b[1] * a[0]) / length) if length > 1e-6 else math.hypot(p[0] - a[0], p[1] - a[1])
        if d > far:
            best, far = k, d
    if far > eps:
        return simplify(pts[:best + 1], eps)[:-1] + simplify(pts[best:], eps)
    return [a, b]


class Frame:
    def __init__(self, lon0, lon1, lat0, lat1, width=420.0):
        self.x0, self.y0 = lon0, merc(lat1)
        self.k = width / (lon1 - lon0)
        self.w = width
        self.h = round((merc(lat0) - merc(lat1)) * self.k)

    def xy(self, lat, lon):
        return ((lon - self.x0) * self.k, (merc(lat) - self.y0) * self.k)

    def coast(self):
        def path(points):
            sp = [((p[0] - self.x0) * self.k, (p[1] - self.y0) * self.k) for p in points]
            xs = [p[0] for p in sp]
            ys = [p[1] for p in sp]
            if max(xs) < -20 or min(xs) > self.w + 20 or max(ys) < -20 or min(ys) > self.h + 20:
                return ""
            if (max(xs) - min(xs)) < 1.2 and (max(ys) - min(ys)) < 1.2:
                return ""
            sp = simplify(sp, 0.35)
            if len(sp) < 3:
                return ""
            return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in sp) + "Z"
        land = "".join(path(decode(t)) for t in BASE["land"])
        lakes = "".join(path(decode(t)) for t in BASE["lakes"])
        return land, lakes


def svg(mid, title, frame, routes, places):
    """routes: [(css class, [(lat, lon), ...])]; places: [(name, lat, lon, side, kind)]"""
    land, lakes = frame.coast()
    out = [f'<svg class="rm-svg" viewBox="0 0 {frame.w:.0f} {frame.h}" role="img" aria-labelledby="{mid}-t">',
           f'<title id="{mid}-t">{title}</title>',
           '<defs>']
    for cls, _ in routes:
        out.append(f'<marker id="{mid}-{cls}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
                   f'orient="auto-start-reverse"><path class="{cls}-head" d="M0,0L10,5L0,10Z"/></marker>')
    out.append('</defs>')
    out.append(f'<rect class="rm-sea" width="{frame.w:.0f}" height="{frame.h}"/>'
               f'<path class="rm-land" d="{land}"/><path class="rm-lake" d="{lakes}"/>')
    for cls, pts in routes:
        d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in (frame.xy(a, b) for a, b in pts))
        out.append(f'<path class="rm-route {cls}" d="{d}" marker-end="url(#{mid}-{cls})"/>')
    for name, lat, lon, side, kind in places:
        x, y = frame.xy(lat, lon)
        if kind == "star":
            out.append(f'<circle class="rm-ring" cx="{x:.1f}" cy="{y:.1f}" r="6.5"/>')
        out.append(f'<circle class="rm-dot" cx="{x:.1f}" cy="{y:.1f}" r="3.4"/>')
        if side in "rl":
            dx, dy, anchor = (7 if side == "r" else -7), 4.2, ("start" if side == "r" else "end")
        else:
            dx, dy, anchor = 0, (-8 if side == "a" else 15), "middle"
        out.append(f'<text class="rm-label" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anchor}">{name}</text>')
    out.append('</svg>')
    return "".join(out)


ROUTE_COLORS = {  # light, dark
    "r1": ("#1f6f8b", "#8fd0e6"),
    "r2": ("#b5541f", "#f0a070"),
    "r3": ("#5a2a82", "#c9a6ec"),
    "r4": ("#2e6a3a", "#9fd6a6"),
}


def css():
    light = "".join(f".{c}{{stroke:{l}}}.{c}-head{{fill:{l}}}.rm-key i.rm-key-{c}{{border-top-color:{l}}}" for c, (l, _) in ROUTE_COLORS.items())
    dark = "".join(f".{c}{{stroke:{d}}}.{c}-head{{fill:{d}}}.rm-key i.rm-key-{c}{{border-top-color:{d}}}" for c, (_, d) in ROUTE_COLORS.items())
    dark += ".rm-sea{fill:#1c2a33}.rm-land{fill:#2e2720;stroke:#4b4136}.rm-lake{fill:#1c2a33}.rm-dot{fill:#e6dccf;stroke:#16120e}.rm-ring{stroke:#e6dccf}.rm-label{stroke:#16120e}"

    def scope(pre):
        return "".join(pre + sel.strip() + "{" + body + "}" for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", dark))
    return ('<style id="route-map-css">\n'
            '        .rm-map { margin: 6px 0 18px; }\n'
            '        .rm-svg { display: block; width: 100%; height: auto; border: 1px solid var(--border-light); border-radius: var(--radius-md); }\n'
            '        .rm-sea { fill: #dce6ec; } .rm-land { fill: #f4eee3; stroke: #c9bca6; stroke-width: 0.6; } .rm-lake { fill: #c7dbe5; }\n'
            '        .rm-route { fill: none; stroke-width: 2; stroke-dasharray: 5 3; stroke-linejoin: round; }\n'
            '        .rm-dot { fill: #3d332b; stroke: #ffffff; stroke-width: 1.1; } .rm-ring { fill: none; stroke: #3d332b; stroke-width: 1.4; }\n'
            "        .rm-label { font-family: 'Inter', -apple-system, sans-serif; font-size: 11.5px; font-weight: 600; fill: var(--ink-deep); paint-order: stroke; stroke: #ffffff; stroke-width: 3px; stroke-linejoin: round; }\n"
            '        .rm-map figcaption { font-size: 0.8rem; color: var(--text-faint); margin-top: 8px; display: flex; flex-wrap: wrap; gap: 6px 16px; }\n'
            '        .rm-key { display: inline-flex; align-items: center; gap: 6px; } .rm-key i { width: 22px; border-top: 2px dashed; display: inline-block; }\n'
            f'        {light}\n'
            f'        @media (prefers-color-scheme: dark) {{ {scope(":root:not([data-theme=" + chr(34) + "light" + chr(34) + "]) ")} }}\n'
            f'        {scope(":root[data-theme=" + chr(34) + "dark" + chr(34) + "] ")}\n'
            '    </style>')


def figure(mid, title, frame, routes, places, keys, note):
    body = svg(mid, title, frame, [(c, p) for c, p, _ in routes], places)
    legend = " ".join(f'<span class="rm-key"><i class="rm-key-{c}"></i>{label}</span>' for c, _, label in routes)
    extra = "".join(f'<span class="rm-key">{k}</span>' for k in keys)
    return (f'<!-- route-map:{mid} -->\n            <figure class="rm-map">\n                {body}\n'
            f'                <figcaption>{legend}{extra}<span>{note}</span></figcaption>\n'
            f'            </figure>\n            <!-- /route-map:{mid} -->')


# ---------------------------------------------------------------- places
P = {
    "antioch": (36.202, 36.161), "seleucia": (36.12, 35.93), "salamis": (35.18, 33.90), "paphos": (34.76, 32.41),
    "perga": (36.96, 30.85), "attalia": (36.89, 30.70), "pisidian-antioch": (38.31, 31.19), "iconium": (37.87, 32.48),
    "lystra": (37.58, 32.45), "derbe": (37.35, 33.36), "tarsus": (36.92, 34.89), "troas": (39.75, 26.16),
    "samothrace": (40.47, 25.53), "neapolis": (40.94, 24.41), "philippi": (41.01, 24.29), "amphipolis": (40.82, 23.85),
    "thessalonica": (40.64, 22.94), "berea": (40.52, 22.20), "athens": (37.98, 23.73), "corinth": (37.91, 22.88),
    "ephesus": (37.94, 27.34), "caesarea": (32.50, 34.89), "jerusalem": (31.768, 35.214), "assos": (39.49, 26.34),
    "mitylene": (39.11, 26.55), "miletus": (37.53, 27.28), "cos": (36.89, 27.29), "rhodes": (36.43, 28.22),
    "patara": (36.26, 29.31), "tyre": (33.27, 35.20), "ptolemais": (32.93, 35.08), "sidon": (33.56, 35.37),
    "myra": (36.26, 29.99), "cnidus": (36.69, 27.37), "fair-havens": (34.93, 24.80), "malta": (35.95, 14.40),
    "syracuse": (37.07, 15.29), "rhegium": (38.11, 15.65), "puteoli": (40.82, 14.12), "rome": (41.89, 12.49),
    "ur": (30.96, 46.10), "haran": (36.86, 39.03), "shechem": (32.21, 35.28), "bethel": (31.93, 35.22),
    "hebron": (31.53, 35.10), "beersheba": (31.25, 34.79), "memphis": (29.85, 31.25), "peniel": (32.19, 35.58),
    "dothan": (32.43, 35.22), "goshen": (30.80, 31.80), "rameses": (30.80, 31.83), "succoth": (30.55, 32.10),
    "sinai": (28.54, 33.97), "kadesh": (30.69, 34.49), "ezion-geber": (29.55, 34.95), "nebo": (31.77, 35.73),
    "jericho": (31.87, 35.44), "babylon": (32.54, 44.42), "susa": (32.19, 48.26), "nineveh": (36.36, 43.15),
    "damascus": (33.51, 36.29), "hamath": (35.13, 36.75), "carchemish": (36.83, 38.02), "riblah": (34.45, 36.55),
    "patmos": (37.31, 26.55), "smyrna": (38.42, 27.14), "pergamum": (39.13, 27.18), "thyatira": (38.92, 27.84),
    "sardis": (38.49, 28.04), "philadelphia": (38.35, 28.52), "laodicea": (37.84, 29.11),
}


def pts(*names):
    return [P[n] if isinstance(n, str) else n for n in names]


MAPS = [
    ("the-book-of-acts", "first-journey", "pauls-journeys-1",
     "Map of Paul's first and second missionary journeys: from Antioch through Cyprus and southern Asia Minor, then through Asia Minor to Philippi, Thessalonica, Athens and Corinth",
     Frame(19.0, 38.8, 30.8, 42.3),
     [("r1", pts("antioch", "seleucia", "salamis", "paphos", "perga", "pisidian-antioch", "iconium", "lystra", "derbe",
                 "lystra", "iconium", "pisidian-antioch", "perga", "attalia", "antioch"), "First journey (Acts 13–14)"),
      ("r2", pts("antioch", "tarsus", "derbe", "lystra", "iconium", "pisidian-antioch", (39.6, 29.5), "troas", "samothrace",
                 "neapolis", "philippi", "amphipolis", "thessalonica", "berea", "athens", "corinth", (37.6, 25.5), "ephesus",
                 (35.6, 28.5), (33.6, 33.0), "caesarea", "jerusalem"), "Second journey (Acts 15:36–18:22)")],
     [("Antioch", *P["antioch"], "a", "star"), ("Paphos", *P["paphos"], "b", "dot"), ("Pisidian Antioch", *P["pisidian-antioch"], "a", "dot"),
      ("Lystra", *P["lystra"], "b", "dot"), ("Tarsus", *P["tarsus"], "a", "dot"), ("Troas", *P["troas"], "l", "dot"),
      ("Philippi", *P["philippi"], "a", "dot"), ("Thessalonica", *P["thessalonica"], "b", "dot"), ("Athens", *P["athens"], "l", "dot"),
      ("Corinth", *P["corinth"], "b", "dot"), ("Ephesus", *P["ephesus"], "r", "dot"), ("Jerusalem", *P["jerusalem"], "l", "star")],
     [], "Coastlines: Natural Earth. Routes are simplified."),
    ("the-book-of-acts", "third-journey", "pauls-journeys-2",
     "Map of Paul's third missionary journey, centered on Ephesus, and his voyage to Rome by way of Crete and the shipwreck on Malta",
     Frame(11.0, 37.5, 31.0, 42.5),
     [("r3", pts("antioch", "tarsus", "derbe", "pisidian-antioch", "ephesus", "troas", "philippi", "thessalonica", "corinth",
                 "philippi", "troas", "assos", "mitylene", "miletus", "cos", "rhodes", "patara", (34.2, 32.0), "tyre",
                 "ptolemais", "caesarea", "jerusalem"), "Third journey (Acts 18:23–21:17)"),
      ("r4", pts("caesarea", "sidon", (34.9, 34.6), (36.0, 31.5), "myra", "cnidus", (35.4, 26.4), "fair-havens", (35.2, 20.0),
                 "malta", "syracuse", "rhegium", "puteoli", "rome"), "Voyage to Rome (Acts 27–28)")],
     [("Antioch", *P["antioch"], "l", "dot"), ("Ephesus", *P["ephesus"], "r", "star"), ("Corinth", *P["corinth"], "b", "dot"),
      ("Philippi", *P["philippi"], "a", "dot"), ("Miletus", *P["miletus"], "b", "dot"), ("Caesarea", *P["caesarea"], "l", "dot"),
      ("Jerusalem", *P["jerusalem"], "l", "dot"), ("Fair Havens, Crete", *P["fair-havens"], "b", "dot"),
      ("Malta", *P["malta"], "b", "dot"), ("Rome", *P["rome"], "r", "star")],
     [], "Coastlines: Natural Earth. Routes are simplified."),
    ("the-patriarchs", "call-of-abram", "abrahams-journey",
     "Map of Abraham's journey from Ur along the Euphrates to Haran, down to Shechem, Bethel and Hebron, and to Egypt and back",
     Frame(29.0, 48.0, 28.6, 38.3),
     [("r1", pts("ur", (32.5, 44.4), (34.55, 40.89), "haran", (36.2, 37.16), "damascus", "shechem", "bethel", "hebron",
                 "beersheba", (31.0, 32.6), "memphis"), "Abraham: Ur → Haran → Canaan → Egypt (Gen 11–12)"),
      ("r2", pts("beersheba", "bethel", (33.4, 36.2), (36.2, 37.16), "haran", (34.0, 37.0), "peniel", "shechem", "bethel",
                 "hebron"), "Jacob: to Haran and home (Gen 28–35)")],
     [("Ur", *P["ur"], "l", "star"), ("Haran", *P["haran"], "a", "dot"), ("Damascus", *P["damascus"], "r", "dot"),
      ("Shechem", *P["shechem"], "l", "dot"), ("Hebron", *P["hebron"], "l", "dot"), ("Egypt (Memphis)", *P["memphis"], "b", "dot"),
      ("Babylon", *P["babylon"], "a", "dot")],
     [], "Coastlines: Natural Earth. Routes follow the Fertile Crescent and are simplified."),
    ("exodus-and-wilderness", "red-sea", "exodus-route",
     "Map of one traditional route of the Exodus: from Rameses in Egypt across the sea, south to Mount Sinai, north to Kadesh, around Edom to Mount Nebo",
     Frame(30.6, 37.0, 27.6, 32.6),
     [("r2", pts("rameses", "succoth", (29.97, 32.55), (29.6, 32.75), (29.2, 33.1), (28.75, 33.5), "sinai", (29.6, 34.3), "kadesh",
                 "ezion-geber", (30.3, 35.75), (31.2, 35.85), "nebo"), "One traditional route (Exodus 12–Numbers 33)")],
     [("Rameses", *P["rameses"], "l", "dot"), ("Mount Sinai (traditional)", *P["sinai"], "b", "star"),
      ("Kadesh Barnea", *P["kadesh"], "l", "dot"), ("Ezion-geber", *P["ezion-geber"], "r", "dot"),
      ("Mount Nebo", *P["nebo"], "r", "dot"), ("Jericho", *P["jericho"], "a", "dot")],
     [], "The crossing point and Sinai's location are debated; some place Sinai in Arabia. Coastlines: Natural Earth."),
    ("return-from-exile", "overview", "exile-and-return",
     "Map of the road between Jerusalem and Babylon along the Fertile Crescent, taken into exile in 586 BC and home again from 538 BC, with Nineveh and Susa",
     Frame(32.0, 50.0, 29.5, 38.5),
     [("r3", pts("jerusalem", "damascus", "riblah", "hamath", (36.2, 37.16), "carchemish", (34.55, 40.89), (33.4, 43.0),
                 "babylon"), "Into exile, 605–586 BC"),
      ("r4", pts("babylon", (33.6, 42.6), (34.75, 40.6), (36.0, 38.4), (35.6, 36.9), (34.3, 36.7), (33.3, 36.1), "jerusalem"),
       "The return, from 538 BC (Ezra 1–2)")],
     [("Jerusalem", *P["jerusalem"], "b", "star"), ("Damascus", *P["damascus"], "l", "dot"), ("Riblah", *P["riblah"], "l", "dot"),
      ("Carchemish", *P["carchemish"], "a", "dot"), ("Babylon", *P["babylon"], "b", "star"), ("Nineveh", *P["nineveh"], "a", "dot"),
      ("Susa", *P["susa"], "l", "dot")],
     [], "Travelers followed the rivers north around the desert. Routes are simplified. Coastlines: Natural Earth."),
    ("the-book-of-revelation", "seven-churches", "seven-churches-map",
     "Map of the island of Patmos and the seven churches of Revelation 2–3 in western Asia Minor, in the order of the letters",
     Frame(25.6, 30.0, 36.9, 39.7),
     [("r1", pts("patmos", "ephesus", "smyrna", "pergamum", "thyatira", "sardis", "philadelphia", "laodicea"),
       "The letters' order, a natural circuit for a messenger")],
     [("Patmos", *P["patmos"], "b", "star"), ("Ephesus", *P["ephesus"], "b", "dot"), ("Smyrna", *P["smyrna"], "l", "dot"),
      ("Pergamum", *P["pergamum"], "a", "dot"), ("Thyatira", *P["thyatira"], "r", "dot"), ("Sardis", *P["sardis"], "r", "dot"),
      ("Philadelphia", *P["philadelphia"], "r", "dot"), ("Laodicea", *P["laodicea"], "b", "dot")],
     [], "Coastlines: Natural Earth."),
]


def apply(page_text, section, mid, html):
    marker = re.compile(r"<!-- route-map:" + re.escape(mid) + r" -->.*?<!-- /route-map:" + re.escape(mid) + r" -->", re.S)
    if marker.search(page_text):
        return marker.sub(lambda m: html, page_text)
    m = re.search(r'<div class="section-block"[^>]*id="' + re.escape(section) + r'"[^>]*>.*?</h2>', page_text, re.S)
    if not m:
        raise SystemExit(f"section {section} not found")
    # after the first paragraph that follows the heading
    p = page_text.find("</p>", m.end())
    at = p + 4 if p != -1 else m.end()
    return page_text[:at] + "\n            " + html + page_text[at:]


def main():
    check = "--check" in sys.argv
    pages = {}
    for page, section, mid, title, frame, routes, places, keys, note in MAPS:
        path = os.path.join(DOCS, page + ".html")
        text = pages.get(page) or open(path, encoding="utf-8").read()
        text = apply(text, section, mid, figure(mid, title, frame, routes, places, keys, note))
        pages[page] = text
    changed = 0
    for page, text in pages.items():
        style = css()
        text = re.sub(r'<style id="route-map-css">.*?</style>', lambda m: style, text, flags=re.S) if 'id="route-map-css"' in text \
            else text.replace("</head>", "    " + style + "\n</head>", 1)
        path = os.path.join(DOCS, page + ".html")
        if open(path, encoding="utf-8").read() != text:
            changed += 1
            if not check:
                open(path, "w", encoding="utf-8").write(text)
    print(f"{len(MAPS)} maps on {len(pages)} pages, {'would change' if check else 'changed'} {changed}")
    sys.exit(1 if check and changed else 0)


if __name__ == "__main__":
    main()
