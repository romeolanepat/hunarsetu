"""Give every demo peer and professional a contact address, so the page can show one and offer a
"Reach out" button.

The addresses are on the reserved domain demo.invalid. RFC 2606 keeps .invalid permanently
unresolvable, so nothing here can ever reach a real inbox even if someone copies it out. There are
deliberately no phone numbers: any plausible Indian mobile number is somebody's real number.

Run from the repo root:  python tools/demo_data/06_add_contacts.py
"""
import json, os, re, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOMAIN = "demo.invalid"


def slug(name):
    base = name.replace("(demo)", "").strip()
    base = unicodedata.normalize("NFKD", base).encode("ascii", "ignore").decode("ascii")
    base = re.sub(r"[^a-zA-Z]+", ".", base).strip(".").lower()
    return base or "helper"


def main():
    seen = {}
    for fn, key in (("profiles.json", "profiles"), ("professionals.json", "professionals")):
        path = os.path.join(ROOT, "data", fn)
        d = json.load(open(path, encoding="utf-8"))
        for item in d[key]:
            s = slug(item["name"])
            n = seen.get(s, 0) + 1
            seen[s] = n
            item["contact"] = "%s@%s" % (s if n == 1 else "%s.%d" % (s, n), DOMAIN)
        json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("%s: %d contacts" % (fn, len(d[key])))
    print("all on @%s, which cannot receive mail" % DOMAIN)


if __name__ == "__main__":
    main()
