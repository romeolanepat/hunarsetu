"""Add demo peers and professionals so every listed Indian city has a helper for each skill
and a professional for each trade the safety rules can block. Deterministic: same output every run.

Run from the repo root:  python tools/demo_data/05_more_cities_and_pros.py
It rewrites data/profiles.json and data/professionals.json, keeping every existing entry as it is.
"""
import json, random, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Read the skill list from rules.json so adding a skill there is enough; electrical is never offered.
_RULES = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                     "data", "rules.json"), encoding="utf-8"))
SKILLS = [s for s in _RULES["skill_name"] if s != "electrical"]
PER_HELPER = 3   # skills each generated helper offers, so 32 skills per city need 11 people, not 32
TRADES = ["electrician", "gas_technician", "electronics_repair", "appliance_repair", "fire_safety", "handyman"]
SLOTS = ["weekday_eve", "weekend_morn", "weekend_eve"]
LEVELS = ["beginner", "intermediate", "expert"]

# Cities to guarantee coverage in. Every name is checked against data/cities.json below.
CITIES = [
    ("Patna", "IN"), ("Delhi", "IN"), ("Mumbai", "IN"), ("Kolkata", "IN"), ("Bengaluru", "IN"), ("Chennai", "IN"),
    ("Hyderabad", "IN"), ("Pune", "IN"), ("Ahmedabad", "IN"), ("Lucknow", "IN"), ("Jaipur", "IN"), ("Surat", "IN"),
    ("Kanpur", "IN"), ("Nagpur", "IN"), ("Indore", "IN"), ("Bhopal", "IN"), ("Chandigarh", "IN"), ("Ranchi", "IN"),
    ("Varanasi", "IN"), ("Gaya", "IN"), ("Muzaffarpur", "IN"), ("Bhagalpur", "IN"), ("Darbhanga", "IN"),
    ("Guwahati", "IN"), ("Bhubaneswar", "IN"), ("Cuttack", "IN"), ("Rourkela", "IN"), ("Jamshedpur", "IN"),
    ("Dhanbad", "IN"), ("Siliguri", "IN"), ("Durgapur", "IN"), ("Asansol", "IN"), ("Howrah", "IN"),
    ("Agra", "IN"), ("Meerut", "IN"), ("Prayagraj", "IN"), ("Gorakhpur", "IN"), ("Bareilly", "IN"), ("Aligarh", "IN"),
    ("Dehradun", "IN"), ("Shimla", "IN"), ("Jammu", "IN"), ("Srinagar", "IN"), ("Ludhiana", "IN"), ("Amritsar", "IN"),
    ("Jalandhar", "IN"), ("Jodhpur", "IN"), ("Udaipur", "IN"), ("Kota", "IN"), ("Ajmer", "IN"), ("Bikaner", "IN"),
    ("Gwalior", "IN"), ("Jabalpur", "IN"), ("Raipur", "IN"), ("Nashik", "IN"), ("Aurangabad", "IN"),
    ("Vadodara", "IN"), ("Rajkot", "IN"), ("Kolhapur", "IN"), ("Coimbatore", "IN"), ("Madurai", "IN"),
    ("Tiruchirappalli", "IN"), ("Salem", "IN"), ("Visakhapatnam", "IN"), ("Vijayawada", "IN"), ("Guntur", "IN"),
    ("Tirupati", "IN"), ("Nellore", "IN"), ("Warangal", "IN"), ("Nizamabad", "IN"), ("Mysuru", "IN"),
    ("Mangaluru", "IN"), ("Belagavi", "IN"), ("Hubballi", "IN"), ("Kochi", "IN"), ("Thiruvananthapuram", "IN"),
    ("Kozhikode", "IN"), ("Thrissur", "IN"), ("Kollam", "IN"), ("Puducherry", "IN"), ("Noida", "IN"),
    ("Gurugram", "IN"), ("Imphal", "IN"), ("Aizawl", "IN"), ("Shillong", "IN"), ("Silchar", "IN"),
    ("Dibrugarh", "IN"), ("Gangtok", "IN"), ("Kohima", "IN"), ("Itanagar", "IN"), ("Port Blair", "IN"),
    # The handful of cities abroad the demo already had. Without these a blocked item in London would
    # list an electrician in Patna. Names stay in the same Indian-diaspora style the demo started with.
    ("Dhaka", "BD"), ("Kathmandu", "NP"), ("Colombo", "LK"),
    ("London", "GB"), ("New York City", "US"), ("Dubai", "AE"),
]
# States where Hindi is an everyday language: helpers there list Hindi as well as English.
HINDI_STATES = {"Bihar", "Uttar Pradesh", "Madhya Pradesh", "Rajasthan", "Haryana", "Delhi", "Uttarakhand",
                "Himachal Pradesh", "Jharkhand", "Chhattisgarh", "Chandigarh", "Jammu and Kashmir", "Punjab"}

FIRST = """Aarti|आरती;Abhishek|अभिषेक;Aditi|अदिति;Ajay|अजय;Alok|आलोक;Ananya|अनन्या;Anjali|अंजलि;Ankit|अंकित;
Anuradha|अनुराधा;Arjun|अर्जुन;Aruna|अरुणा;Ashwin|अश्विन;Avinash|अविनाश;Bhavesh|भावेश;Chetan|चेतन;Darshan|दर्शन;
Devika|देविका;Dhruv|ध्रुव;Divya|दिव्या;Farhan|फरहान;Gayatri|गायत्री;Harsh|हर्ष;Heena|हीना;Imran|इमरान;Indira|इंदिरा;
Ishaan|ईशान;Jaya|जया;Kabir|कबीर;Kavita|कविता;Kiran|किरण;Kunal|कुणाल;Lata|लता;Mahesh|महेश;Manish|मनीष;Meera|मीरा;
Mohan|मोहन;Mukesh|मुकेश;Nalini|नलिनी;Nikhil|निखिल;Nisha|निशा;Nitin|नितिन;Pooja|पूजा;Prakash|प्रकाश;Pratik|प्रतीक;
Priya|प्रिया;Rahul|राहुल;Rajesh|राजेश;Rakesh|राकेश;Ravi|रवि;Rekha|रेखा;Ritu|ऋतु;Sadiq|सादिक;Sameer|समीर;
Sandhya|संध्या;Sanjana|संजना;Saurabh|सौरभ;Seema|सीमा;Shankar|शंकर;Shreya|श्रेया;Sneha|स्नेहा;Sudha|सुधा;
Sunil|सुनील;Suresh|सुरेश;Tanvi|तन्वी;Uma|उमा;Varun|वरुण;Vijay|विजय;Vinay|विनय;Vishal|विशाल;Yogesh|योगेश;Zoya|ज़ोया"""
LAST = """Acharya|आचार्य;Bhatt|भट्ट;Bose|बोस;Chatterjee|चटर्जी;Chawla|चावला;Das|दास;Deshmukh|देशमुख;Dutta|दत्ता;
Ghosh|घोष;Gupta|गुप्ता;Iyer|अय्यर;Jadhav|जाधव;Kapoor|कपूर;Khanna|खन्ना;Mehta|मेहता;Menon|मेनन;Nair|नायर;
Pandey|पांडेय;Patil|पाटिल;Pillai|पिल्लई;Prasad|प्रसाद;Raina|रैना;Rao|राव;Rathore|राठौर;Roy|रॉय;Sahu|साहू;
Saini|सैनी;Sarkar|सरकार;Sethi|सेठी;Shah|शाह;Sharma|शर्मा;Singh|सिंह;Sinha|सिन्हा;Tiwari|तिवारी;Verma|वर्मा;
Wagh|वाघ;Borkar|बोरकर;Chavan|चव्हाण;Dixit|दीक्षित;Kaul|कौल"""


def pairs(block):
    return [tuple(x.split("|")) for x in block.replace("\n", "").split(";") if x.strip()]


def main():
    cd = json.load(open(os.path.join(ROOT, "data", "cities.json"), encoding="utf-8"))
    C, A = cd["c"], cd["a"]
    index = {}
    for r in cd["r"]:
        index.setdefault((r[1], C[r[5]][0]), r)
        if r[2]:
            index.setdefault((r[2], C[r[5]][0]), r)

    def loc(name, cc):
        r = index[(name, cc)]
        return {"city": (r[2] or r[1]), "city_hi": (r[3].split("|")[0] if r[3] else ""),
                "state": A[r[4]] if r[4] >= 0 else "", "country": C[r[5]][1],
                "geo": r[0], "lat": r[6], "lon": r[7]}

    missing = [c for c in CITIES if (c[0], c[1]) not in index]
    assert not missing, "not in cities.json: %s" % missing

    prof_path = os.path.join(ROOT, "data", "profiles.json")
    pros_path = os.path.join(ROOT, "data", "professionals.json")
    P = json.load(open(prof_path, encoding="utf-8"))["profiles"]
    R = json.load(open(pros_path, encoding="utf-8"))["professionals"]

    used_names = {x["name"] for x in P} | {x["name"] for x in R}
    first, last = pairs(FIRST), pairs(LAST)
    rnd = random.Random(20261211)
    combos = [(f, l) for f in first for l in last]
    rnd.shuffle(combos)
    pool = iter(combos)

    def new_name():
        for (f, fh), (l, lh) in pool:
            nm = "%s %s (demo)" % (f, l)
            if nm not in used_names:
                used_names.add(nm)
                return nm, "%s %s (डेमो)" % (fh, lh)
        raise RuntimeError("name pool exhausted")

    # Needs are skewed on purpose: the skill-gap chart is only worth showing if demand is uneven.
    HIGH = {"cycle repair", "phone basics", "spoken english", "computer basics", "school tutoring",
            "online forms", "baking", "cooking", "maths help"}
    LOW = {"plumbing", "masonry", "pottery", "video editing", "water saving"}
    # Supply is one helper per skill per city, so it is flat by construction. Demand is what varies, and it
    # has to vary strongly or the skill-gap page reports nothing: the skills most people want taught are
    # asked for far more often than they are offered.
    weighted = [s for s in SKILLS for _ in range(12 if s in HIGH else 1 if s in LOW else 3)]

    # A city counts as covered for a skill only when a helper there can be reached at ANY of the three times.
    # The first 80 profiles were written by hand with one or two slots each, so a helper in the next city who
    # happens to match the time (8 + 10) outscores a local one who does not (15), and Patna stopped showing
    # Patna. Cities whose only helper for a skill is part-time get a full-time one added alongside.
    full = lambda x: set(x["available"]) == set(SLOTS) and set(x["languages"]) == {"hi", "en"}
    have_skill = collections.defaultdict(set)
    for p in P:
        if full(p):
            have_skill[p["loc"]["city"]].update(p["offers"])
    have_trade = collections.defaultdict(set)
    for r in R:
        if full(r):
            have_trade[r["loc"]["city"]].add(r["trade"])

    # Drop helpers generated by an earlier run and build them again: the skill list has grown, and one
    # helper per skill per city would mean thousands of people. Hand-written d01-d80 are kept untouched.
    P = [p for p in P if p["id"].startswith("d") and int(p["id"][1:]) <= 80]
    have_skill.clear()
    for p in P:
        if full(p):
            have_skill[p["loc"]["city"]].update(p["offers"])
    nxt_p = max(int(p["id"][1:]) for p in P) + 1
    nxt_r = max(int(r["id"][1:]) for r in R) + 1
    added_p = added_r = 0

    for name, cc in CITIES:
        L = loc(name, cc)
        city = L["city"]
        hindi = L["state"] in HINDI_STATES
        todo = [s for s in SKILLS if s not in have_skill[city]]
        bundles = [todo[i:i + PER_HELPER] for i in range(0, len(todo), PER_HELPER)]
        for i, offers in enumerate(bundles):
            nm, nm_hi = new_name()
            needs = []
            while len(needs) < rnd.choice([2, 3, 3]):
                n = rnd.choice(weighted)
                if n not in offers and n not in needs:
                    needs.append(n)
            P.append({"id": "d%02d" % nxt_p, "name": nm, "name_hi": nm_hi, "offers": list(offers), "needs": needs,
                      "level": LEVELS[(nxt_p + i) % 3],
                      # Bilingual as well as full-time: the shared-language bonus (10) is larger than the
                      # gap between "same city" (15) and "same state" (8), so a local helper who misses it
                      # loses to one in the next city. These are the only helper for their skill locally.
                      "languages": ["hi", "en"],
                      # Each city gets exactly one helper per skill, so that helper has to be reachable at any
                      # of the three times. With a slot missing, the time bonus (10) lets a helper in the next
                      # city (same state, 8) outscore the local one (15), and "nearby" stops meaning nearby.
                      "available": list(SLOTS), "loc": dict(L)})
            have_skill[city].update(offers)
            nxt_p += 1
            added_p += 1
        for j, trade in enumerate(TRADES):
            if trade in have_trade[city]:
                continue
            nm, nm_hi = new_name()
            R.append({"id": "p%02d" % nxt_r, "name": nm, "name_hi": nm_hi, "trade": trade,
                      "years": 3 + ((nxt_r * 7 + j * 5) % 26),
                      "languages": ["hi", "en"],
                      "available": list(SLOTS), "loc": dict(L)})
            have_trade[city].add(trade)
            nxt_r += 1
            added_r += 1

    json.dump({"profiles": P}, open(prof_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"professionals": R}, open(pros_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("profiles: +%d -> %d in %d cities" % (added_p, len(P), len({p["loc"]["city"] for p in P})))
    print("pros:     +%d -> %d in %d cities" % (added_r, len(R), len({r["loc"]["city"] for r in R})))


if __name__ == "__main__":
    main()
