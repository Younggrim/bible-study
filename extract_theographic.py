#!/usr/bin/env python3
"""Make lookups_theographic.json, the compact extract build_lookups.py reads.

Source: Theographic Bible Metadata by Robert Rouse (theographic.com,
github.com/robertrouse/theographic-bible-metadata), CC BY-SA 4.0. It tags every
verse with the people and places in it, so a name can be told apart by verse:
"Mary" in Luke 10:39 is Mary of Bethany, in Luke 1:27 Jesus' mother.

Only what the pop-ups need is kept: per verse, the people and place keys; per
person, name, title, family links and verse list; per place, names and
coordinates. The extract is checked in so the site builds without the source.

    python3 extract_theographic.py /path/to/theographic-bible-metadata
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "lookups_theographic.json")


def load(src, name):
    with open(os.path.join(src, "json", name), encoding="utf-8") as f:
        return {r["id"]: r["fields"] for r in json.load(f)}


def main(src):
    people = load(src, "people.json")
    places = load(src, "places.json")
    verses = load(src, "verses.json")
    vkey = {rid: f["verseID"] for rid, f in verses.items()}       # BBCCCVVV

    out_people, out_places, out_verses = {}, {}, {}
    for rid, f in people.items():
        def keys(field):
            return [people[x]["slug"] for x in f.get(field, []) if x in people]
        out_people[f["slug"]] = {
            "name": f.get("name", ""),
            "title": f.get("displayTitle", f.get("name", "")),
            "gender": f.get("gender", ""),
            "father": keys("father"), "mother": keys("mother"),
            "siblings": keys("siblings"), "children": keys("children"),
            "partners": keys("partners"),
            "verses": sorted(vkey[x] for x in f.get("verses", []) if x in vkey),
        }
    for rid, f in places.items():
        out_places[f["slug"]] = {
            "name": f.get("displayTitle", ""),
            "esv": f.get("esvName", ""), "kjv": f.get("kjvName", ""),
            "kind": f.get("featureType", ""),
            "lat": f.get("openBibleLat") or f.get("latitude"),
            "lon": f.get("openBibleLong") or f.get("longitude"),
            "comment": f.get("comment", ""),
        }
    for rid, f in verses.items():
        pp = [people[x]["slug"] for x in f.get("people", []) if x in people]
        pl = [places[x]["slug"] for x in f.get("places", []) if x in places]
        if pp or pl:
            out_verses[f["verseID"]] = [pp, pl]

    data = {
        "credit": "Theographic Bible Metadata, Robert Rouse, CC BY-SA 4.0",
        "people": out_people, "places": out_places, "verses": out_verses,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    print("wrote", OUT, len(out_people), "people", len(out_places), "places", len(out_verses), "verses")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../ext/theographic-bible-metadata")
