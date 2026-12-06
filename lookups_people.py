"""People entries for the pop-ups (build_lookups.py). Bios live in lookups_bios_nt.py."""
from lookups_bios_nt import BIOS

GENEALOGY_LINE = "Named in {who} genealogy of Jesus ({ref}). Nothing else is recorded about {pron}."
FAMILY = [("father", ("Father", "Father")), ("mother", ("Mother", "Mother")), ("partners", ("Husband", "Wife")),
          ("siblings", ("Brother", "Sister")), ("children", ("Son", "Daughter"))]
SKIP = {"god_1324", "jesus_905", "holy_spirit_7400", "wife_of_simon_2943", "mother_of_the_wife_of_simon_2111",
        "daughter_of_herodias_983", "mother_of_zebedees_children_2112", "daughter_of_pharaoh_988"}


def _in_genealogy(vid):
    b, c, v = int(vid[:2]), int(vid[2:5]), int(vid[5:])
    return (b == 40 and c == 1 and v <= 17) or (b == 42 and c == 3 and v >= 23)


def title_of(slug, people):
    if slug in BIOS:
        return BIOS[slug][0]
    p = people[slug]
    return p["title"] or p["name"]


def bio_of(slug, people, ref_label):
    if slug in SKIP:
        return None
    if slug in BIOS:
        return BIOS[slug]
    p = people[slug]
    vs = p["verses"]
    if vs and all(_in_genealogy(v) for v in vs):
        who = "Matthew's" if vs[0].startswith("40") else "Luke's"
        pron = "her" if p.get("gender") == "Female" else "him"
        return (p["name"], GENEALOGY_LINE.format(who=who, ref=ref_label(vs[0]), pron=pron))
    return None


def key_passages(vs, ref_label, limit=6):
    """Where to read about them: the first verse of each chapter they appear in,
    spread across books first, so Paul gets Acts and his letters, not six chapters of Acts."""
    firsts, seen = [], set()
    for v in vs:
        ch = v[:5]
        if ch not in seen:
            seen.add(ch); firsts.append(v)
    picked, books = [], set()
    for v in firsts:
        if v[:2] not in books:
            books.add(v[:2]); picked.append(v)
    for v in firsts:
        if len(picked) >= limit:
            break
        if v not in picked:
            picked.append(v)
    picked = sorted(picked[:limit])
    return picked


def entry(slug, people, ref_label, page_of):
    b = bio_of(slug, people, ref_label)
    if b is None:
        return None
    title, bio = b
    p = people[slug]
    fam = []
    # Family only where the bio is written by hand: the dataset's links for genealogy-only names
    # lean on guesses (Abiud as a son of Zerubbabel from 1 Chronicles 3), and a long sibling list is noise.
    for field, label in (FAMILY if slug in BIOS else []):
        for other in p.get(field, [])[:4]:
            if other in SKIP or other not in people:
                continue
            lab = label[1] if people[other].get("gender") == "Female" else label[0]
            fam.append([lab, title_of(other, people), other if bio_of(other, people, ref_label) else ""])
    refs = []
    for v in key_passages(p["verses"], ref_label):
        refs.append([ref_label(v), page_of(v), int(v[5:])])
    return {"n": title, "b": bio, "f": fam, "r": refs, "c": len(p["verses"])}
