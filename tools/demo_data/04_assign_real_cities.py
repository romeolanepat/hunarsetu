import json
ROOT="/home/user/hunarsetu/"
cd=json.load(open(ROOT+"data/cities.json",encoding="utf-8")); C,A=cd["c"],cd["a"]
index={}
for r in cd["r"]:
    index.setdefault((r[1],C[r[5]][0]),r)
    if r[2]: index.setdefault((r[2],C[r[5]][0]),r)
def loc(name,cc):
    r=index[(name,cc)]
    return {"city":(r[2] or r[1]),"city_hi":(r[3].split("|")[0] if r[3] else ""),"state":A[r[4]] if r[4]>=0 else "","country":C[r[5]][1],"geo":r[0],"lat":r[6],"lon":r[7]}
PEER=[("Patna","IN",6),("Delhi","IN",6),("Mumbai","IN",5),("Kolkata","IN",5),("Bengaluru","IN",4),("Hyderabad","IN",4),("Chennai","IN",4),("Pune","IN",4),("Lucknow","IN",4),
("Jaipur","IN",3),("Ahmedabad","IN",3),("Ranchi","IN",3),("Varanasi","IN",3),("Gaya","IN",2),("Bhopal","IN",2),("Indore","IN",2),("Chandigarh","IN",2),("Nagpur","IN",2),
("Surat","IN",2),("Kanpur","IN",2),("Guwahati","IN",2),("Bhubaneswar","IN",2),("Muzaffarpur","IN",1),("Bhagalpur","IN",1),("Dhaka","BD",1),("Kathmandu","NP",1),("Colombo","LK",1),
("London","GB",1),("New York City","US",1),("Dubai","AE",1)]
PRO=[("Patna","IN",6),("Delhi","IN",4),("Mumbai","IN",4),("Kolkata","IN",3),("Bengaluru","IN",2),("Hyderabad","IN",2),("Chennai","IN",2),("Pune","IN",2),("Lucknow","IN",2),
("Jaipur","IN",1),("Ahmedabad","IN",1),("Ranchi","IN",1),("Gaya","IN",1),("Varanasi","IN",1),("Bhopal","IN",1),("Indore","IN",1),("Muzaffarpur","IN",1),("Guwahati","IN",1)]
def assign(items, spec, keyfn):
    """Greedy: fill the biggest cities first, giving each city people with skills/trades it does not have yet."""
    slots=[(nm,cc) for nm,cc,k in spec for _ in range(k)]
    assert len(slots)==len(items),(len(slots),len(items))
    left=list(range(len(items))); have={}; out={}
    for (nm,cc) in slots:
        covered=have.setdefault(nm,set())
        pick=next((i for i in left if not (set(keyfn(items[i])) & covered)), None)
        if pick is None: pick=left[0]
        left.remove(pick); covered.update(keyfn(items[pick])); out[pick]=(nm,cc)
    return out
for fn,key,spec,kf in (("profiles.json","profiles",PEER,lambda x:x["offers"]),("professionals.json","professionals",PRO,lambda x:[x["trade"]])):
    d=json.load(open(ROOT+"data/"+fn,encoding="utf-8")); items=d[key]
    m=assign(items,spec,kf)
    for i,it in enumerate(items):
        it.pop("area",None); it["loc"]=loc(*m[i])
    json.dump(d,open(ROOT+"data/"+fn,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    import collections
    print(fn,len(items))
    for c in ("Patna","Delhi","Mumbai","Kolkata"):
        print("  ",c, sorted(x for it in items if it["loc"]["city"]==c for x in kf(it)))
