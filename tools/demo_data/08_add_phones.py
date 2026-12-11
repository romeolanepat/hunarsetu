"""Give every demo peer and professional a phone number, so the page can show one and a helper can be
told where to send their message.

The numbers are deliberately impossible. Indian mobile numbers begin with 6, 7, 8 or 9; every number
here is +91 00000 xxxxx, which no operator can ever issue, so nothing in this public demo can dial or
message a real person. The page labels them as demo numbers.

Run from the repo root:  python tools/demo_data/08_add_phones.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    n = 0
    for fn, key in (("profiles.json", "profiles"), ("professionals.json", "professionals")):
        path = os.path.join(ROOT, "data", fn)
        d = json.load(open(path, encoding="utf-8"))
        for item in d[key]:
            n += 1
            item["phone"] = "+91 00000 %05d" % n
        json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("%s: %d numbers" % (fn, len(d[key])))
    print("all +91 00000 xxxxx: not a dialable range, so no real person can be reached")


if __name__ == "__main__":
    main()
