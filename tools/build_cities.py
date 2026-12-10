#!/usr/bin/env python3
"""Build data/cities.json from GeoNames (https://www.geonames.org, CC BY 4.0).

Download these three files from https://download.geonames.org/export/dump/ into one folder:
    cities1000.zip (unzip it), admin1CodesASCII.txt, countryInfo.txt
Then:  python tools/build_cities.py <folder>

Every city and town of 1,000+ people (and seats of administrative divisions) is kept. Localities, sections of a city, historical and
abandoned places are dropped, so the list is "city, state, country" and never a neighbourhood.
Output rows: [geonameid, name, ascii (or ""), hindi names "a|b" (or ""), state index, country index, lat, lon, population, other spellings "a|b" (100k+ cities only, else "")]
"""
import json
import re
import sys
from pathlib import Path

CITY_CODES = {"PPL", "PPLA", "PPLA2", "PPLA3", "PPLA4", "PPLA5", "PPLC", "PPLG"}  # not PPLX (section), PPLL (locality), PPLH/PPLW/PPLQ ...
DEVA = re.compile(r"^[ऀ-ॿ ]+$")
LATIN = re.compile(r"^[^\W\d_][\w .'-]*$")  # letters (accents allowed), no digits


def fold(x):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", x) if not unicodedata.combining(c)).lower()


def main(folder):
    src = Path(folder)
    countries, cidx = [], {}
    for line in (src / "countryInfo.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        f = line.split("\t")
        cidx[f[0]] = len(countries)
        countries.append([f[0], f[4]])
    admin_names = {}
    for line in (src / "admin1CodesASCII.txt").read_text(encoding="utf-8").splitlines():
        f = line.split("\t")
        admin_names[f[0]] = f[2] or f[1]
    states, sidx = [], {}
    rows = []
    for line in (src / "cities1000.txt").read_text(encoding="utf-8").splitlines():
        f = line.split("\t")
        if f[6] != "P" or f[7] not in CITY_CODES or f[8] not in cidx:
            continue
        pop = int(f[14] or 0)
        st = admin_names.get("%s.%s" % (f[8], f[10]), "")
        if st:
            if st not in sidx:
                sidx[st] = len(states)
                states.append(st)
        hi = []
        for alt in f[3].split(","):
            alt = alt.strip()
            if 2 <= len(alt) <= 40 and DEVA.match(alt) and alt not in hi:
                hi.append(alt)
        ascii_name = f[2] if f[2] != f[1] else ""
        alts = []  # other well-known Latin spellings of bigger cities (Bombay, Muenchen, ...), so searching them works
        if pop >= 100000:
            known = {fold(f[1]), fold(f[2])}
            for alt in f[3].split(","):
                alt = alt.strip()
                if 3 <= len(alt) <= 30 and len(alt.split()) <= 2 and LATIN.match(alt) and not DEVA.match(alt) and fold(alt) not in known:
                    known.add(fold(alt))
                    alts.append(alt)
                if len(alts) >= 60:
                    break
        rows.append([int(f[0]), f[1], ascii_name, "|".join(hi[:3]), sidx.get(st, -1), cidx[f[8]],
                     round(float(f[4]), 2), round(float(f[5]), 2), pop, "|".join(alts)])
    rows.sort(key=lambda r: -r[8])  # most populous first = most likely first in search results
    out = {"source": "GeoNames (https://www.geonames.org), CC BY 4.0", "c": countries, "a": states, "r": rows}
    dest = Path(__file__).resolve().parent.parent / "data" / "cities.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("wrote %s: %d cities, %d states, %d countries, %.1f MB" % (dest, len(rows), len(states), len(countries), dest.stat().st_size / 1e6))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
