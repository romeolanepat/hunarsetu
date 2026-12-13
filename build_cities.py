#!/usr/bin/env python3
"""Build data/cities.json from GeoNames dump files (cities1000.txt, admin1CodesASCII.txt, countryInfo.txt).

Download free CC BY 4.0 files from https://download.geonames.org/export/dump/
Usage: python tools/build_cities.py <folder_with_geonames_files>
"""
import json
import sys
from pathlib import Path


def build(src_dir, out_path):
    src = Path(src_dir)
    countries = {}
    for line in (src / "countryInfo.txt").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if len(cols) > 4:
            countries[cols[0]] = cols[4]
    c_list = sorted(countries.items())
    c_idx = {cc: i for i, (cc, _) in enumerate(c_list)}

    admins = {}
    for line in (src / "admin1CodesASCII.txt").read_text(encoding="utf-8").splitlines():
        cols = line.split("\t")
        if len(cols) >= 2:
            admins[cols[0]] = cols[1]
    a_list = sorted(set(admins.values()))
    a_idx = {name: i for i, name in enumerate(a_list)}

    rows = []
    for line in (src / "cities1000.txt").read_text(encoding="utf-8").splitlines():
        cols = line.split("\t")
        if len(cols) < 15:
            continue
        fcode = cols[7]
        if fcode in ("PPLX", "PPLH", "PPLQ", "PPLW"):
            continue  # skip localities, sections, historical places
        cc = cols[8]
        if cc not in c_idx:
            continue
        gid = int(cols[0])
        name, asc, alts = cols[1], cols[2], cols[3]
        lat, lon = round(float(cols[4]), 2), round(float(cols[5]), 2)
        pop = int(cols[14] or 0)
        st_name = admins.get(f"{cc}.{cols[10]}", "")
        si = a_idx[st_name] if st_name in a_idx else -1
        hi_names = "|".join(a for a in alts.split(",") if any("\u0900" <= ch <= "\u097f" for ch in a))
        other_alts = "|".join(a for a in alts.split(",") if a and a != name and a != asc and a.isascii()) if pop >= 100000 else ""
        rows.append([gid, name, asc if asc != name else "", hi_names, si, c_idx[cc], lat, lon, pop, other_alts])

    rows.sort(key=lambda r: -r[8])
    Path(out_path).write_text(
        json.dumps({"source": "GeoNames (CC BY 4.0)", "c": c_list, "a": a_list, "r": rows},
                   ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print(f"Wrote {len(rows)} cities to {out_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python tools/build_cities.py <geonames_folder>")
        sys.exit(1)
    build(sys.argv[1], Path(__file__).resolve().parent.parent / "data" / "cities.json")
