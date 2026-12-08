#!/usr/bin/env python3
"""Build docs/bible/LOOK/<page>.json: the tap-to-open boxes in the Scripture
text (docs/site/lookups.js).

Six kinds of box:
  p  people      who they are and how they fit the story      lookups_people.py
  l  places      where it is and why it matters                mapgeo_places.py + lookups_places.py
  g  groups      Pharisees, tax collectors, centurions...       lookups_terms.py
  m  measures    money, measures and customs                    lookups_terms.py
  f  feasts      feasts and holy days                           lookups_terms.py
  q  OT quotes   the Old Testament passage a NT verse quotes    lookups_quotes.py

Which person or place a name means is decided per verse from Theographic Bible
Metadata (lookups_theographic.json, see extract_theographic.py): it tags every
verse with the people and places in it, which is how "Mary" in Luke 10 opens
Mary of Bethany. A name is only linked when its spelling is actually found in
one of the English texts baked into the page (BSB, KJV, ASV, NET, WEB) or in a
known ESV spelling, so the ESV loaded later matches the same way.

Groups, measures and feasts are matched by their word forms anywhere in the
chapter. People and places are matched only in the verses that name them.

Output, one file per chapter (only chapters with something to show):
  {"v": {"<verse>": [[kind, id, [forms...]], ...]},     people and places, per verse
   "t": [[kind, id, [forms...], caseSensitive], ...],  groups / measures / feasts, chapter-wide
   "q": {"<verse>": [[page, verse, "Isaiah 7:14", "BSB text"], ...]},
   "e": {"<kind>:<id>": {...entry...}}}

    python3 build_lookups.py --check   # report only
    python3 build_lookups.py           # write
    Old Testament books are included once their bios are written: see OT_READY.
"""
import glob
import html
import json
import os
import re
import sys
from collections import defaultdict

import lookups_links
import lookups_people
import lookups_places
import lookups_quotes
import lookups_terms
import mapgeo_places

ROOT = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(ROOT, "docs")
OUT = os.path.join(DOCS, "bible", "LOOK")

SLUGS = ["genesis", "exodus", "leviticus", "numbers", "deuteronomy", "joshua", "judges", "ruth", "1samuel", "2samuel",
         "1kings", "2kings", "1chronicles", "2chronicles", "ezra", "nehemiah", "esther", "job", "psalms", "proverbs",
         "ecclesiastes", "songofsolomon", "isaiah", "jeremiah", "lamentations", "ezekiel", "daniel", "hosea", "joel",
         "amos", "obadiah", "jonah", "micah", "nahum", "habakkuk", "zephaniah", "haggai", "zechariah", "malachi",
         "matthew", "mark", "luke", "john", "acts", "romans", "1corinthians", "2corinthians", "galatians", "ephesians",
         "philippians", "colossians", "1thessalonians", "2thessalonians", "1timothy", "2timothy", "titus", "philemon",
         "hebrews", "james", "1peter", "2peter", "1john", "2john", "3john", "jude", "revelation"]
NAMES = ["Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Joshua", "Judges", "Ruth", "1 Samuel", "2 Samuel",
         "1 Kings", "2 Kings", "1 Chronicles", "2 Chronicles", "Ezra", "Nehemiah", "Esther", "Job", "Psalms", "Proverbs",
         "Ecclesiastes", "Song of Solomon", "Isaiah", "Jeremiah", "Lamentations", "Ezekiel", "Daniel", "Hosea", "Joel",
         "Amos", "Obadiah", "Jonah", "Micah", "Nahum", "Habakkuk", "Zephaniah", "Haggai", "Zechariah", "Malachi",
         "Matthew", "Mark", "Luke", "John", "Acts", "Romans", "1 Corinthians", "2 Corinthians", "Galatians", "Ephesians",
         "Philippians", "Colossians", "1 Thessalonians", "2 Thessalonians", "1 Timothy", "2 Timothy", "Titus", "Philemon",
         "Hebrews", "James", "1 Peter", "2 Peter", "1 John", "2 John", "3 John", "Jude", "Revelation"]
TRANSLATIONS = ["BSB", "KJV", "ASV", "NET", "WEB"]

# Old Testament books whose people have been written up (lookups_bios_ot.py), in the order of the
# 2027 chronological plan. Add a book here when its batch of bios is done.
OT_READY = {"genesis", "exodus", "leviticus", "numbers", "deuteronomy", "job",
            "joshua", "judges", "ruth", "1samuel", "2samuel", "1kings", "2kings", "1chronicles", "2chronicles",
            "ezra", "nehemiah", "esther", "psalms", "proverbs", "ecclesiastes", "songofsolomon",
            "isaiah", "jeremiah", "lamentations", "ezekiel", "daniel",
            "hosea", "joel", "amos", "obadiah", "jonah", "micah", "nahum", "habakkuk", "zephaniah", "haggai",
            "zechariah", "malachi"}

# Chapters that are mostly genealogies, censuses or rosters.
LIST_CHAPTERS = ({"genesis5", "genesis10", "genesis11", "genesis36", "genesis46", "exodus6", "numbers1", "numbers2", "numbers3",
                  "numbers7", "numbers13", "numbers26", "numbers33", "numbers34", "matthew1", "luke3"}
                 | {"1chronicles%d" % c for c in list(range(1, 10)) + list(range(11, 13)) + list(range(23, 28))}
                 | {"joshua%d" % c for c in range(12, 22)}
                 | {"ezra2", "ezra8", "ezra10", "nehemiah3", "nehemiah7", "nehemiah10", "nehemiah11", "nehemiah12"})

# Where the dataset leaves someone out but always names them alongside another: add them.
ALSO_TAG = {"shadrach_1398": ["azariah_545"], "meshach_2092": ["azariah_545"]}

TRIBES = {"reuben_2429", "simeon_2741", "levi_1820", "judah_1751", "dan_973", "naphtali_2149", "gad_1262", "asher_337",
          "issachar_645", "zebulun_3002", "benjamin_463", "ephraim_1206", "manasseh_1928", "joseph_1710"}

PHARAOHS = {"pharaoh_2328", "pharaoh_2329", "pharaoh_2330", "pharaoh_2331", "pharaoh_2332"}


def pick_pharaoh(vid, slug):
    """The dataset tags several Pharaohs on the same verses; choose by where the verse is."""
    if slug not in PHARAOHS:
        return slug
    b, c = int(vid[:2]), int(vid[2:5])
    if b == 1:
        return "pharaoh_2328" if c < 37 else "pharaoh_2329"
    if b == 2 and c <= 2:
        return "pharaoh_2330"
    if b in (11, 14) and c <= 11:
        return "pharaoh_2332"     # Solomon's father-in-law (1 Kings 3-11, 2 Chronicles 8)
    if 19 <= b <= 39:
        return None               # poetry and prophets: a Pharaoh in a figure of speech or an unnamed later king
    if b == 44:
        return "pharaoh_2329"     # Acts 7:10-13, Joseph's Pharaoh; 7:21 is the Exodus one, close enough
    return "pharaoh_2331"

# Linked so often a box on every mention would be noise, and a two-line card cannot do them justice.
SKIP_PEOPLE = lookups_people.SKIP
# Spellings never linked to a person because in the NT they nearly always mean the nation or tribe.
NOT_A_PERSON = {"israel_682": {"Israel"}, "judah_1749": set()}

# KJV / older spellings in the dataset, and the modern spellings the ESV and BSB use.
SPELLINGS = {
    "Timotheus": ["Timothy"], "Elias": ["Elijah"], "Esaias": ["Isaiah"], "Jonas": ["Jonah"], "Noe": ["Noah"],
    "Osee": ["Hosea"], "Jeremy": ["Jeremiah"], "Marcus": ["Mark"], "Lucas": ["Luke"], "Phebe": ["Phoebe"],
    "Zacharias": ["Zechariah"], "Elisabeth": ["Elizabeth"], "Melchisedec": ["Melchizedek"],
    "Cleophas": ["Clopas", "Cleopas"], "Sara": ["Sarah"], "Agar": ["Hagar"], "Rachab": ["Rahab"],
    "Eliseus": ["Elisha"], "Core": ["Korah"], "Balac": ["Balak"], "Booz": ["Boaz"], "Naasson": ["Nahshon"],
    "Aminadab": ["Amminadab"], "Esrom": ["Hezron"], "Phares": ["Perez"], "Pharez": ["Perez", "Phares"],
    "Zara": ["Zerah"], "Zerah": ["Zara"], "Thamar": ["Tamar"], "Tamar": ["Thamar"],
    "Roboam": ["Rehoboam"], "Abia": ["Abijah"], "Josaphat": ["Jehoshaphat"], "Joram": ["Jehoram"],
    "Ozias": ["Uzziah"], "Uzziah": ["Ozias"], "Joatham": ["Jotham"], "Achaz": ["Ahaz"], "Ezekias": ["Hezekiah"],
    "Manasses": ["Manasseh"], "Josias": ["Josiah"], "Jechonias": ["Jeconiah", "Jechoniah"],
    "Jehoiachin": ["Jechonias", "Jeconiah", "Jechoniah"], "Salathiel": ["Shealtiel"], "Shealtiel": ["Salathiel"],
    "Zorobabel": ["Zerubbabel"], "Zerubbabel": ["Zorobabel"], "Cyrenius": ["Quirinius"], "Diana": ["Artemis"],
    "Lebbaeus Thaddaeus": ["Thaddaeus", "Lebbaeus", "Judas"], "Simon Zelotes": ["Simon"], "Urbane": ["Urbanus"],
    "Amplias": ["Ampliatus"], "Euodias": ["Euodia"], "Phygellus": ["Phygelus"], "Barsabas": ["Barsabbas"],
    "Sadoc": ["Zadok"], "Thara": ["Terah"], "Terah": ["Thara"], "Serug": ["Saruch"], "Reu": ["Ragau"],
    "Peleg": ["Phalec"], "Salah": ["Sala", "Shelah"], "Shem": ["Sem"], "Methuselah": ["Mathusala"],
    "Mahalaleel": ["Maleleel", "Mahalalel"], "Enos": ["Enosh"], "Jonan": ["Jonam"], "Jose": ["Joshua"],
    "Elmodam": ["Elmadam"], "Nagge": ["Naggai"], "Semei": ["Semein"], "Janna": ["Jannai"], "Heber": ["Eber"],
    "Eber": ["Heber"], "Nahor": ["Nachor"], "Juda": ["Judah", "Joda"], "Abiud": [], "Hezron": ["Esrom"],
    "Nahshon": ["Naasson"], "Amminadab": ["Aminadab"], "Boaz": ["Booz"], "Rehoboam": ["Roboam"],
    "Abijah": ["Abia"], "Jehoshaphat": ["Josaphat"], "Jehoram": ["Joram"], "Jotham": ["Joatham"], "Ahaz": ["Achaz"],
    "Hezekiah": ["Ezekias"], "Manasseh": ["Manasses"], "Josiah": ["Josias"], "Isaiah": ["Esaias"],
    "Elijah": ["Elias"], "Jonah": ["Jonas"], "Noah": ["Noe"], "Hosea": ["Osee"], "Jeremiah": ["Jeremias", "Jeremy"],
    "Elisha": ["Eliseus"], "Korah": ["Core"], "Balak": ["Balac"], "Rahab": ["Rachab"], "Hagar": ["Agar"],
    "Sarah": ["Sara"], "Gideon": ["Gedeon"], "Barak": ["Barak"], "Samson": ["Sampson"], "Jephthah": ["Jephthae"],
    "Cainan": ["Kenan"], "Matthat": [], "Rhesa": [], "Mattatha": [], "Melea": [], "Menan": ["Menna"],
    "Naum": ["Nahum"], "Esli": [], "Maath": ["Maath"], "Addi": [], "Cosam": [], "Er": [], "Eliezer": [],
    "Jorim": [], "Levi": [], "Joseph": ["Josech"], "Joanna": ["Joanan"], "Neri": [], "Melchi": [],
    "Simeon": ["Simon"], "Judas": ["Jude", "Judah"], "Jude": ["Judas"], "Silas": ["Silvanus"],
    "Apollyon": ["Abaddon"], "Sergius Paulus": ["Sergius Paulus", "Paulus"], "Dorcas": ["Tabitha"],
    "Messias": ["Messiah"], "Sopater": ["Sosipater"], "Priscilla": ["Prisca", "Priscila"], "Jesse": [], "Phanuel": [], "Lysanias": [], "Tiberius": [], "Mnason": [],
}
# Extra names a person goes by, keyed by Theographic slug.
OTHER_NAMES = {
    "peter_2745": ["Peter", "Simon", "Cephas"], "paul_2479": ["Paul", "Saul"], "thomas_2851": ["Thomas", "Didymus"],
    "mark_1679": ["Mark", "John", "Marcus"], "matthew_1971": ["Matthew", "Levi"], "pilate_2365": ["Pilate", "Pontius"],
    "herod_1505": ["Herod", "Antipas"], "herod_1506": ["Herod", "Agrippa"], "agrippa_111": ["Agrippa", "Herod"],
    "portius_2367": ["Festus", "Porcius"], "claudius_948": ["Lysias", "Claudius"], "simon_2746": ["Simon", "Zealot", "Zelotes"],
    "lebbaeus_1815": ["Thaddaeus", "Lebbaeus", "Judas"], "israel_682": ["Jacob", "Israel"], "esau_1216": ["Esau", "Edom"],
    "dorcas_2810": ["Dorcas", "Tabitha"], "barsabas_1720": ["Joseph", "Barsabbas", "Barsabas", "Justus"],
    "judas_1759": ["Judas", "Barsabbas", "Barsabas"], "silas_2740": ["Silas", "Silvanus"],
    "sergius_2502": ["Sergius", "Paulus"], "elymas_403": ["Elymas", "Bar-Jesus", "Barjesus"],
    "john_1676": ["John"], "john_1677": ["John"], "mary_1943": ["Mary", "Magdalene"], "caiaphas_532": ["Caiaphas"],
    "zacharias_2971": ["Zechariah", "Zacharias"], "zacharias_3011": ["Zechariah", "Zacharias"],
    "cleophas_950": ["Clopas", "Cleopas", "Cleophas"], "mary_1940": ["Mary"], "eber_1030": ["Eber", "Heber"],
    "jesus_904": ["Jesus", "Justus"], "nathanael_2158": ["Nathanael"], "bartholomew_405": ["Bartholomew"],
    "barnabas_1722": ["Barnabas", "Joseph"], "augustus_366": ["Augustus"], "tiberius_2852": ["Tiberius"],
    "claudius_947": ["Claudius"], "michael_2068": ["Michael"], "satan_2476": ["Satan", "Devil", "Beelzebul", "Beelzebub"],
    "pharaoh_2331": ["Pharaoh"], "pharaoh_2329": ["Pharaoh"], "diana_1008": ["Artemis", "Diana"],
    "baal_573": ["Baal"], "candace_916": ["Candace"], "junia_1764": ["Junia", "Junias"],
    "jethro_2431": ["Jethro", "Reuel", "Raguel"], "moab_2103": ["Moab", "Moabites", "Moabite"],
    "midian_2075": ["Midian", "Midianites", "Midianite"], "amalek_197": ["Amalek", "Amalekites", "Amalekite"],
    "bezaleel_490": ["Bezalel", "Bezaleel"], "aholiab_170": ["Oholiab", "Aholiab"], "hoglah_1548": ["Hoglah"],
    "eliphaz_1145": ["Eliphaz"], "potiphar_2368": ["Potiphar"],
    "ornan_289": ["Araunah", "Ornan"], "ish-bosheth_622": ["Ish-bosheth", "Ishbosheth", "Ish-Bosheth"],
    "hadarezer_1340": ["Hadadezer", "Hadarezer"], "the_giant_in_gath_2848": ["giants", "giant", "Rapha"],
    "cushi_964": ["Cushite", "Cushi"], "anak_252": ["Anak", "Anakim", "Anakites"],
    "uzziah_375": ["Uzziah", "Azariah", "Ozias"], "jehoiachin_791": ["Jehoiachin", "Jeconiah", "Coniah", "Jechonias"],
    "joash_1632": ["Joash", "Jehoash"], "joash_1633": ["Joash", "Jehoash"], "joram_804": ["Joram", "Jehoram"],
    "jehoram_803": ["Jehoram", "Joram"], "abijah_38": ["Abijah", "Abijam", "Abia"],
    "tilgath-pilneser_2376": ["Tiglath-pileser", "Tilgath-pilneser", "Tiglath-pilneser", "Tiglath-Pileser", "Pul"],
    "pharaoh-nechoh_2337": ["Neco", "Necho", "Nechoh", "Pharaoh Neco", "Pharaoh Necho", "Pharaoh-nechoh"],
    "queen_of_sheba_2379": ["queen of Sheba", "Queen of Sheba"], "ben-hadad_452": ["Ben-hadad", "Ben-Hadad", "Benhadad"],
    "rabshakeh_2384": ["Rabshakeh", "Rab-shakeh", "field commander"], "ornan_289": ["Araunah", "Ornan"],
    "baal-zebub_579": ["Baal-zebub", "Baalzebub", "Baal-Zebub"], "merodach-baladan_483": ["Merodach-baladan", "Berodach-baladan", "Merodach-Baladan"],
    "evil-merodach_1233": ["Evil-merodach", "Evil-Merodach"], "maachah_1841": ["Maacah", "Maachah"], "huldah_1567": ["Huldah"],
    "joshua_893": ["Jeshua", "Joshua"], "ahasuerus_117": ["Ahasuerus", "Xerxes"], "tatnai_2831": ["Tattenai", "Tatnai"],
    "shethar-boznai_2674": ["Shethar-bozenai", "Shethar-boznai"], "hatach_1452": ["Hathach", "Hatach"],
    "bigthana_495": ["Bigthan", "Bigthana", "Bigthanа"], "esther_1343": ["Esther", "Hadassah"],
    "shadrach_1398": ["Shadrach", "Hananiah"], "meshach_2092": ["Meshach", "Mishael"], "azariah_545": ["Abednego", "Azariah", "Abed-nego"],
    "nebuzar-adan_2169": ["Nebuzaradan", "Nebuzar-adan", "Nebuzar-Adan"], "pashur_2285": ["Pashhur", "Pashur"],
    "hanameel_1369": ["Hanamel", "Hanameel"], "aholah_169": ["Oholah", "Aholah"], "aholibah_171": ["Oholibah", "Aholibah"],
    "pharaoh_2336": ["Pharaoh Hophra", "Hophra", "Pharaoh"], "pharaoh_2333": ["Pharaoh"], "melzar_1994": ["steward", "Melzar"],
    "jeremiah_853": ["Jeremiah", "Jeremias"],
    "josedech_815": ["Jehozadak", "Josedech", "Jozadak"], "hizkiah_1535": ["Hezekiah", "Hizkiah"], "ebed-melech_1029": ["Ebed-melech", "Ebedmelech", "Ebed-Melech"],
}


def ref_label(vid):
    b, c, v = int(vid[:2]), int(vid[2:5]), int(vid[5:])
    return "%s %d:%d" % (NAMES[b - 1], c, v)


def page_of(vid):
    return "%s%d" % (SLUGS[int(vid[:2]) - 1], int(vid[2:5]))


VERSE_RE = re.compile(r'<p class="verse"[^>]*><span class="verse-num">(\d+)</span>(.*?)</p>', re.S)


def read_texts(page):
    """{verse: "BSB text || KJV text || ..."} from the translations baked into a chapter page."""
    path = os.path.join(DOCS, page + ".html")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        h = f.read()
    out = defaultdict(list)
    for t in TRANSLATIONS:
        i = h.find('data-translation="%s"' % t)
        if i < 0:
            continue
        j = h.find('<div class="translation-block"', i + 10)
        chunk = h[i:j if j > 0 else len(h)]
        for m in VERSE_RE.finditer(chunk):
            text = html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))
            out[int(m.group(1))].append(text)
    return {v: " || ".join(ts) for v, ts in out.items()}


def found(form, text, case=True):
    flags = 0 if case else re.I
    return re.search(r"(?<![\w’'-])" + re.escape(form) + r"(?![\w-])", text, flags) is not None


def person_forms(slug, p):
    forms = []
    for f in OTHER_NAMES.get(slug, []):
        forms.append(f)
    base = [p["name"]]
    t = re.sub(r"\s*\(.*\)", "", p["title"]).strip()
    base.append(t)
    for f in base:
        if not f:
            continue
        forms.append(f)
        forms += SPELLINGS.get(f, [])
        words = f.split()
        # "Simon Peter" splits into both names; "Simon the Pharisee" does not ("Pharisee" is no name).
        if len(words) > 1 and all(w[:1].isupper() for w in words):
            for w in words:
                if len(w) > 1 and w not in ("I", "II", "III"):
                    forms.append(w)
                    forms += SPELLINGS.get(w, [])
    seen, out = set(), []
    for f in forms:
        if f and f not in seen and f not in NOT_A_PERSON.get(slug, ()):
            seen.add(f); out.append(f)
    return out


def place_forms(key, p, gaz):
    forms = [p["name"], p["esv"], p["kjv"]]
    if gaz:
        forms += [gaz["name"]] + gaz.get("aka", [])
    forms += lookups_places.EXTRA_FORMS.get(key, [])
    seen, out = set(), []
    for f in forms:
        f = (f or "").strip()
        if f and f not in seen:
            seen.add(f); out.append(f)
    return out


def gazetteer_index():
    idx = {}
    for key, g in mapgeo_places.PLACES.items():
        for n in [g["name"]] + g.get("aka", []):
            idx.setdefault(n.lower(), key)
    return idx


STOP = set("the and of to a in that for is he his was with you your i it not be will they them their my me as on by but have from all who this so are shall had him were what said we our an at or no one has do its into when then let there which up out if may".split())


def overlap(ot, nt):
    """Share of the OT passage's words that also turn up in the NT verse and the three after it."""
    w = lambda t: {x for x in re.findall(r"[a-z]+", t.lower()) if x not in STOP and len(x) > 2}
    a, b = w(ot), w(nt)
    return len(a & b) / max(1, len(a))


def check_links():
    """Every study-page link must point at a section that exists."""
    bad = []
    for table in (lookups_links.PEOPLE, lookups_links.TERMS, lookups_links.PLACES, lookups_links.QUOTES):
        for hrefs in table.values():
            for h in hrefs:
                page, _, anchor = h.partition("#")
                path = os.path.join(DOCS, page + ".html")
                if not os.path.exists(path) or (anchor and 'id="%s"' % anchor not in open(path, encoding="utf-8").read()):
                    bad.append(h)
    if bad:
        sys.exit("broken study-page links: %s" % sorted(set(bad)))


def main():
    check = "--check" in sys.argv
    with open(os.path.join(ROOT, "lookups_theographic.json"), encoding="utf-8") as f:
        TG = json.load(f)
    people, places, verses = TG["people"], TG["places"], TG["verses"]
    gaz = gazetteer_index()

    by_page = defaultdict(dict)
    for vid, (pp, pl) in verses.items():
        if int(vid[:2]) < 40 and SLUGS[int(vid[:2]) - 1] not in OT_READY:
            continue
        pp = [pick_pharaoh(vid, s) for s in pp]
        pp = pp + [x for s in pp for x in ALSO_TAG.get(s, [])]
        pp = [s for i, s in enumerate(pp) if s and s not in pp[:i]]
        by_page[page_of(vid)][int(vid[5:])] = (pp, pl)

    os.makedirs(OUT, exist_ok=True)
    stats = defaultdict(int)
    missing_bio, unmatched, weak = set(), [], []
    pages = [s + str(c) for s in SLUGS if s in OT_READY or SLUGS.index(s) >= 39
             for c in range(1, 200) if os.path.exists(os.path.join(DOCS, "%s%d.html" % (s, c)))]
    for page in pages:
        texts = read_texts(page)
        if texts is None:
            continue
        vmap, entries = {}, {}
        for v, (pp, pl) in sorted(by_page.get(page, {}).items()):
            text = texts.get(v, "")
            row = []
            for slug in pp:
                if slug in SKIP_PEOPLE:
                    continue
                forms = [f for f in person_forms(slug, people[slug]) if found(f, text)]
                if not forms:
                    unmatched.append((page, v, slug)); continue
                entry = lookups_people.entry(slug, people, ref_label, page_of)
                if entry is None:
                    missing_bio.add(slug); continue
                # Keep the modern spellings too, so the ESV (loaded later) matches.
                extra = [s for f in forms for s in SPELLINGS.get(f, []) if s not in forms]
                row.append(["p", slug, forms + extra])
                entries["p:" + slug] = entry
                stats["p"] += 1
            for key in pl:
                p = places.get(key)
                if not p:
                    continue
                g = None
                if key in lookups_places.GAZ_KEY:
                    g = mapgeo_places.PLACES.get(lookups_places.GAZ_KEY[key])
                elif key not in lookups_places.NOT_GAZ:
                    for n in (p["esv"], p["name"], p["kjv"]):
                        if n and n.lower() in gaz:
                            g = mapgeo_places.PLACES[gaz[n.lower()]]; break
                forms = [f for f in place_forms(key, p, g) if found(f, text)]
                if not forms:
                    continue
                entry = lookups_places.entry(key, p, g)
                if entry is None:
                    continue
                row.append(["l", key, forms])
                entries["l:" + key] = entry
                stats["l"] += 1
            if row:
                vmap[str(v)] = row

        # Genealogy and roster chapters: each person and place underlined once in the chapter.
        if page in LIST_CHAPTERS:
            seen_any = set()
            for v in sorted(vmap, key=int):
                keep = [r for r in vmap[v] if r[1] not in seen_any]
                seen_any.update(r[1] for r in keep)
                if keep:
                    vmap[v] = keep
                else:
                    del vmap[v]

        # Outside Genesis the twelve tribes are named in long lists (Numbers 1, 2, 7, 26; Revelation 7):
        # underline each tribe's father only the first time in the chapter.
        if not page.startswith("genesis"):
            seen_tribe = set()
            for v in sorted(vmap, key=int):
                keep = []
                for r in vmap[v]:
                    if r[1] in TRIBES:
                        if r[1] in seen_tribe:
                            continue
                        seen_tribe.add(r[1])
                    keep.append(r)
                if keep:
                    vmap[v] = keep
                else:
                    del vmap[v]

        # Family members get an entry too, so their chip on a card opens them.
        for key in [k for k in entries if k.startswith("p:")]:
            for f in entries[key]["f"]:
                if f[2] and "p:" + f[2] not in entries:
                    fe = lookups_people.entry(f[2], people, ref_label, page_of)
                    if fe:
                        entries["p:" + f[2]] = fe

        alltext = " || ".join(texts.values())
        terms = []
        is_ot = SLUGS.index(re.match(r"(\d?[a-z]+?)\d+$", page).group(1)) < 39
        for kind, tid, t in lookups_terms.all_terms():
            if is_ot and t.get("nt"):
                continue
            if any(found(f, alltext, t.get("case", False)) for f in t["forms"]):
                terms.append([kind, tid, t["forms"], bool(t.get("case", False))])
                entries[kind + ":" + tid] = lookups_terms.entry(kind, tid, t)
                stats[kind] += 1

        # Verse-level coin overrides: listed ahead of the chapter-wide terms, so they win the match.
        for v, rows in lookups_terms.VERSE_TERMS.get(page, {}).items():
            for kind, tid, forms in rows:
                t = lookups_terms.MEASURES[tid]
                vmap.setdefault(str(v), []).insert(0, [kind, tid, list(forms)])
                entries[kind + ":" + tid] = lookups_terms.entry(kind, tid, t)

        quotes = {}
        for v, olist in lookups_quotes.QUOTES.get(page, {}).items():
            out = []
            for oref in olist:
                q = lookups_quotes.resolve(oref, read_texts)
                if q and oref in lookups_links.QUOTES:
                    q.append(lookups_links.resolve(lookups_links.QUOTES[oref]))
                if q:
                    nt = " ".join(texts.get(x, "").split(" || ")[0] for x in range(v, v + 4))
                    score = overlap(q[3], nt)
                    if score < 0.25:
                        weak.append((page, v, oref, round(score, 2)))
                    out.append(q); stats["q"] += 1
                else:
                    weak.append((page, v, oref, "not found"))
            if out:
                quotes[str(v)] = out

        if not (vmap or terms or quotes):
            continue
        for key, e in entries.items():
            kind, _, ident = key.partition(":")
            table = {"p": lookups_links.PEOPLE, "l": lookups_links.PLACES}.get(kind, lookups_links.TERMS)
            if ident in table:
                e["s"] = lookups_links.resolve(table[ident])
        data = {"v": vmap, "t": terms, "q": quotes, "e": entries}
        if not check:
            with open(os.path.join(OUT, page + ".json"), "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        stats["pages"] += 1

    print(dict(stats))
    check_links()
    if missing_bio:
        print("names left plain (no story, or no bio yet):", len(missing_bio))
    print("people tagged but no spelling found in the verse:", len(unmatched))
    print("OT quotes to check (few shared words):", len(weak))
    for w_ in weak:
        print("  ", *w_)
    if "-v" in sys.argv:
        for u in unmatched:
            print("  ", *u)


if __name__ == "__main__":
    main()
