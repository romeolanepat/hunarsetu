import json, collections
P="/home/user/hunarsetu/data/profiles.json"
d=json.load(open(P,encoding="utf-8"))
base=[p for p in d["profiles"] if p["id"].startswith("d") and int(p["id"][1:])<=30]
N=["tailoring","carpentry","cycle repair","phone basics","composting","gardening","plumbing"]
W,E,Nn="weekday_eve","weekend_morn","weekend_eve"
names="""Neelam Arora|नीलम अरोड़ा
Gaurav Mishra|गौरव मिश्रा
Fatima Siddiqui|फातिमा सिद्दीकी
Harpreet Kaur|हरप्रीत कौर
Sanjay Kulkarni|संजय कुलकर्णी
Rina Banerjee|रीना बनर्जी
Amit Chauhan|अमित चौहान
Prerna Jain|प्रेरणा जैन
Deepak Soni|दीपक सोनी
Usha Nambiar|उषा नांबियार
Karan Malhotra|करण मल्होत्रा
Sarita Yadav|सरिता यादव
Naveen Reddy|नवीन रेड्डी
Pallavi Joshi|पल्लवी जोशी
Ashok Bansal|अशोक बंसल
Mehnaz Khan|मेहनाज खान
Tejas Patel|तेजस पटेल
Lakshmi Sundaram|लक्ष्मी सुंदरम
Omkar Gaikwad|ओमकार गायकवाड
Shalini Dubey|शालिनी दुबे
Rohit Saxena|रोहित सक्सेना
Jyoti Mahajan|ज्योति महाजन
Waseem Ansari|वसीम अंसारी
Bhavna Trivedi|भावना त्रिवेदी
Pritam Sen|प्रीतम सेन
Komal Agarwal|कोमल अग्रवाल
Ramesh Naidu|रमेश नायडू
Swati Kamat|स्वाति कामत
Aman Thakur|अमन ठाकुर
Hema Krishnan|हेमा कृष्णन
Pankaj Shukla|पंकज शुक्ला
Rukhsar Shaikh|रुखसार शेख
Vivek Chandra|विवेक चंद्रा
Madhuri Phadke|माधुरी फडके
Sandeep Lal|संदीप लाल
Anjali Bose|अंजलि बोस
Ibrahim Qadri|इब्राहिम कादरी
Tanvi Gokhale|तन्वी गोखले
Dhruv Sethi|ध्रुव सेठी
Parveen Akhtar|परवीन अख्तर
Kunal Bhatia|कुणाल भाटिया
Ritu Awasthi|ऋतु अवस्थी
Naresh Goyal|नरेश गोयल
Sabina Fernandes|सबीना फर्नांडिस
Girish Hegde|गिरीश हेगड़े
Mamta Rawat|ममता रावत
Yash Vardhan|यश वर्धन
Nandini Rao|नंदिनी राव
Tariq Hussain|तारिक हुसैन
Charu Bhardwaj|चारु भारद्वाज""".split("\n")
assert len(names)==50
LEV=["beginner","intermediate","expert"]
SL=[[W],[E],[Nn],[W,E],[E,Nn],[W,Nn],[W,E,Nn]]
LG=[["hi","en"],["hi"],["hi","en"],["en"],["hi"],["hi","en"]]
new=[]
for i,line in enumerate(names):
    n,h=line.split("|")
    if i in (12,37): offers=["electrical"]
    else:
        offers=[N[i%7]]
        s2=N[(i*2+3)%7]
        if i%3==0 and s2 not in offers: offers.append(s2)
    needs=[]
    for s in (N[(i*3+2)%7], N[(i+5)%7] if i%2==0 else None):
        if s and s not in offers and s not in needs: needs.append(s)
    new.append({"id":"d%02d"%(31+i),"name":n+" (demo)","name_hi":h+" (डेमो)","offers":offers,"needs":needs,
      "level":LEV[(i//2)%3],"area":"a%d"%((i*2+1)%5+1),"languages":LG[i%6],"available":SL[(i*3)%7]})
allp=base+new
d["profiles"]=allp
d["note"]="All 80 profiles are made-up demo data. No real people, phone numbers or addresses."
json.dump(d,open(P,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
off=collections.Counter(s for p in allp for s in p["offers"]); need=collections.Counter(s for p in allp for s in p["needs"])
print(len(allp),"offers",dict(off)); print("needs",dict(need))
print("areas",collections.Counter(p["area"] for p in allp)); print("langs hi",sum("hi" in p["languages"] for p in allp),"en",sum("en" in p["languages"] for p in allp))
print("slots",collections.Counter(s for p in allp for s in p["available"]))
ids=[p["id"] for p in allp]; assert len(set(ids))==80
