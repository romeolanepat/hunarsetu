"""Abuse / robustness checks against a running server (default http://127.0.0.1:8123).

Start the server first:  PORT=8123 python server.py     then:  python tools/e2e/fuzz_api.py
Checks: Host/Origin guards, path probing, oversized bodies, malformed JSON, forged/tampered tokens, bad photos,
bad locations, join/offers key handling, professionals and needy endpoints.
"""
import base64
import http.client
import json
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8123
PATNA = {"city": "Patna", "city_hi": "पटना", "state": "Bihar", "country": "India", "geo": 1260086, "lat": 25.59, "lon": 85.14}
ME = {"offers": [], "free": ["weekday_eve"], "lang": "en", "loc": PATNA}
bad = []


def req(method, path, body=None, headers=None, raw=None, host=None):
    c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=60)
    h = {"Host": host or "127.0.0.1:%d" % PORT}
    h.update(headers or {})
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    if data is not None:
        h.setdefault("Content-Type", "application/json")
    c.request(method, path, body=data, headers=h)
    r = c.getresponse()
    b = r.read()
    try:
        j = json.loads(b)
    except Exception:
        j = None
    return r.status, j, r.getheader("Content-Security-Policy")


def check(name, got, want):
    ok = got in want if isinstance(want, list) else got == want
    print(("  OK   " if ok else "  FAIL ") + name + " -> " + str(got))
    if not ok:
        bad.append(name)


check("GET /", req("GET", "/")[0], 200)
check("CSP header present", bool(req("GET", "/")[2]), True)
for path in ["/.env", "/server.py", "/test_app.py", "/../server.py", "/%2e%2e/server.py", "/.git/config", "/data/profiles.json",
             "/data/professionals.json", "/api", "/api/analyze", "/api/pros", "/tools/build_cities.py"]:
    check("GET " + path + " is not served", req("GET", path)[0], [404, 405, 501])
check("GET /data/rules.json (allowed)", req("GET", "/data/rules.json")[0], 200)
check("GET /data/cities.json (allowed)", req("GET", "/data/cities.json")[0], 200)
check("wrong Host (DNS rebinding)", req("GET", "/", host="evil.example.com")[0], 403)
check("wrong Origin on POST", req("POST", "/api/repaired", {}, {"Origin": "http://evil.example.com"})[0], 403)
check("bad JSON", req("POST", "/api/analyze", raw=b"{not json")[0], 400)
check("JSON array body", req("POST", "/api/analyze", raw=b"[1,2]")[0], 400)
check("no body", req("POST", "/api/analyze", raw=b"")[0], [400, 413])
check("missing lang", req("POST", "/api/analyze", {"text": "chair broken"})[0], 400)
check("text is a number", req("POST", "/api/analyze", {"text": 5, "lang": "en"})[0], 400)
check("no text and no photo", req("POST", "/api/analyze", {"text": "", "lang": "en"})[0], 400)
check("huge body on /api/match (>16KB)", req("POST", "/api/match", {"x": "a" * 20000})[0], 413)
check("huge body on /api/analyze (>2MB)", req("POST", "/api/analyze", {"text": "a", "lang": "en", "image": {"mime": "image/png", "data": "A" * 2_100_000}})[0], 413)
for name, img in [("bad base64", {"mime": "image/png", "data": "@@@"}), ("wrong magic bytes", {"mime": "image/png", "data": base64.b64encode(b"hello world").decode()}),
                  ("svg mime", {"mime": "image/svg+xml", "data": "aGk="}), ("missing data", {"mime": "image/png"})]:
    check("photo: " + name, req("POST", "/api/analyze", {"text": "chair broken", "lang": "en", "image": img})[0], 400)
check("very long text is cut, not a crash", req("POST", "/api/analyze", {"text": "chair broken " * 400, "lang": "en"})[0], 200)
check("control chars / emoji / RTL text", req("POST", "/api/analyze", {"text": "chair \x00\x07 broken \U0001F600 ‮", "lang": "en"})[0], 200)
check("unknown route", req("POST", "/api/nope", {})[0], 404)
for t in ["my fans are not working", "gas smell from cylinder", "phone battery is swollen", "tubelight not working", "मेरा पंखा घूम नहीं रहा"]:
    s, j, _ = req("POST", "/api/analyze", {"text": t, "lang": "en"})
    check("blocked: " + t, (s, j.get("blocked"), "token" in j), (200, True, False))

# signed analysis: forged / tampered
s, j, _ = req("POST", "/api/analyze", {"text": "my chair leg is loose", "lang": "en"})
a, tok = j["analysis"], j["token"]
good = {"analysis": a, "token": tok, "text": "my chair leg is loose", "lang": "en", "me": ME}
check("match with a valid token", req("POST", "/api/match", good)[0], 200)
check("match: forged token", req("POST", "/api/match", dict(good, token="0" * 64))[0], 400)
check("match: tampered analysis", req("POST", "/api/match", dict(good, analysis=dict(a, skill_needed="plumbing")))[0], 400)
check("match: tampered text", req("POST", "/api/match", dict(good, text="something else"))[0], 400)
check("match: invalid me", req("POST", "/api/match", dict(good, me={"offers": [], "free": []}))[0], 400)
check("match: invalid city (geo 0 without custom)", req("POST", "/api/match", dict(good, me=dict(ME, loc=dict(PATNA, geo=0))))[0], 400)
check("match: typed-in place accepted", req("POST", "/api/match", dict(good, me=dict(ME, loc={"city": "Chhoti Gaon", "country": "India", "state": "Bihar", "geo": 0, "custom": True})))[0], 200)
check("plan: unknown helper", req("POST", "/api/plan", dict(good, helper_id="zzz"))[0], 400)
s, j, _ = req("POST", "/api/plan", dict(good, helper_id="d41", answer="gas cylinder next to it"))
check("plan: unsafe follow-up answer is blocked", (s, j.get("blocked")), (200, True))

# professionals and people-who-need-help
s, j, _ = req("POST", "/api/pros", {"categories": ["electric"], "me": ME})
check("pros: 3 electricians", (s, len(j["pros"]), {m["profile"]["trade"] for m in j["pros"]}), (200, 3, {"electrician"}))
check("pros: unknown category", req("POST", "/api/pros", {"categories": ["nope"], "me": ME})[0], 400)
check("pros: empty categories", req("POST", "/api/pros", {"categories": [], "me": ME})[0], 400)
check("needy without offers", req("POST", "/api/needy", {"offers": [], "free": ["weekday_eve"], "lang": "en", "loc": PATNA})[0], 200)
check("needy with bad skill", req("POST", "/api/needy", {"offers": ["magic"], "free": ["weekday_eve"], "lang": "en", "loc": PATNA})[0], 400)

# joining and the edit key
joinbody = {"name": "Fuzz Tester", "offers": [], "free": ["weekend_eve"], "lang": "en", "loc": PATNA}
s, j, _ = req("POST", "/api/join", joinbody)
check("join without offers", s, 200)
pid, key = j["profile"]["id"], j["key"]
check("edit key is not in the public profile list", "_key" in json.dumps(j["profiles"]), False)
check("offers: right key", req("POST", "/api/offers", {"id": pid, "key": key, "offers": ["tailoring"]})[0], 200)
check("offers: wrong key", req("POST", "/api/offers", {"id": pid, "key": "x" * 16, "offers": ["tailoring"]})[0], 400)
check("offers: someone else's profile (demo id)", req("POST", "/api/offers", {"id": "d01", "key": key, "offers": ["tailoring"]})[0], 400)
check("offers: electrical not allowed", req("POST", "/api/offers", {"id": pid, "key": key, "offers": ["electrical"]})[0], 400)
for name, body in [("phone number as name", dict(joinbody, name="call 9876543210")), ("email as name", dict(joinbody, name="z@x.com")),
                   ("no free time", dict(joinbody, free=[])), ("bad language", dict(joinbody, lang="fr")), ("no location", dict(joinbody, loc=None)),
                   ("latitude out of range", dict(joinbody, loc=dict(PATNA, lat=999))), ("electrical offered", dict(joinbody, offers=["electrical"]))]:
    check("join rejected: " + name, req("POST", "/api/join", body)[0], 400)
check("join: html in name is stored as plain text", req("POST", "/api/join", dict(joinbody, name="<img src=x onerror=alert(1)>"))[0], 200)
# the outreach message a volunteer sends to someone who asked for help
ob = {"lang": "en", "person_id": "d01", "name": "Fuzz Tester", "offers": ["gardening"]}
s_, o, _ = req("POST", "/api/outreach", ob)
check("outreach: ok", s_, 200)
check("outreach: returns a number to send it to", o["person"]["phone"].startswith("+91 00000 "), True)
check("outreach: the number cannot be a real mobile", o["person"]["phone"].replace(" ", "")[3] in "6789", False)
for name, body in [("bad language", dict(ob, lang="fr")), ("unknown person", dict(ob, person_id="zzz")),
                   ("path in the id", dict(ob, person_id="../../server.py")), ("electrical offered", dict(ob, offers=["electrical"])),
                   ("offers not a list", dict(ob, offers="gardening"))]:
    check("outreach rejected: " + name, req("POST", "/api/outreach", body)[0], 400)
check("outreach: html in the name stays plain text", "<script>" in req("POST", "/api/outreach", dict(ob, name="<script>alert(1)</script>"))[1]["message"], True)

print("\nFAILED: %s" % bad if bad else "\nALL OK")
sys.exit(1 if bad else 0)
