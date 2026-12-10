import json
S=["tailoring","carpentry","cycle repair","phone basics","composting","gardening","plumbing","electrical"]
A=["a1","a2","a3","a4","a5"]
W,E,N="weekday_eve","weekend_morn","weekend_eve"
# name, name_hi, offers, needs, level, area, langs, slots
R=[
("Asha Verma","आशा वर्मा",["tailoring"],["gardening"],"expert","a1",["hi","en"],[W,E]),
("Ravi Kumar","रवि कुमार",["carpentry"],["tailoring"],"expert","a2",["hi"],[E]),
("Meena Joshi","मीना जोशी",["gardening","composting"],["cycle repair"],"intermediate","a3",["hi","en"],[W]),
("Imran Sheikh","इमरान शेख",["cycle repair"],["phone basics"],"expert","a1",["hi","en"],[N,E]),
("Sunita Devi","सुनीता देवी",["tailoring","composting"],["carpentry"],"intermediate","a4",["hi"],[W,N]),
("Arjun Nair","अर्जुन नायर",["phone basics"],["plumbing"],"intermediate","a2",["en"],[N]),
("Pooja Singh","पूजा सिंह",["gardening"],["tailoring"],"beginner","a5",["hi","en"],[E,N]),
("Farhan Ali","फरहान अली",["plumbing"],["gardening"],"expert","a3",["hi","en"],[W,E]),
("Lata Patil","लता पाटिल",["tailoring"],["phone basics"],"intermediate","a1",["hi"],[E]),
("Dinesh Yadav","दिनेश यादव",["cycle repair","carpentry"],["composting"],"intermediate","a4",["hi"],[W]),
("Kavita Rao","कविता राव",["composting"],["tailoring"],"expert","a2",["hi","en"],[N]),
("Mohan Das","मोहन दास",["plumbing"],["carpentry"],"intermediate","a5",["hi"],[E,N]),
("Rekha Gupta","रेखा गुप्ता",["tailoring"],["plumbing"],"expert","a3",["hi","en"],[W,N]),
("Salim Khan","सलीम खान",["carpentry"],["cycle repair"],"intermediate","a1",["hi","en"],[E]),
("Anita Sharma","अनीता शर्मा",["gardening"],["phone basics"],"intermediate","a4",["hi","en"],[W,E]),
("Vikram Rathore","विक्रम राठौर",["cycle repair"],["gardening"],"beginner","a5",["hi"],[N]),
("Geeta Bhatt","गीता भट्ट",["composting","gardening"],["plumbing"],"expert","a1",["hi"],[E]),
("Harish Iyer","हरीश अय्यर",["phone basics"],["cycle repair"],"expert","a3",["en"],[W,N]),
("Nisha Kapoor","निशा कपूर",["tailoring"],["composting"],"beginner","a2",["hi","en"],[E,N]),
("Suresh Pillai","सुरेश पिल्लई",["carpentry"],["phone basics"],"expert","a4",["en"],[W]),
("Tara Menon","तारा मेनन",["gardening"],["carpentry"],"intermediate","a5",["en","hi"],[N]),
("Rajesh Tiwari","राजेश तिवारी",["plumbing","cycle repair"],["tailoring"],"intermediate","a2",["hi"],[E]),
("Shabnam Begum","शबनम बेगम",["tailoring"],["cycle repair"],"intermediate","a3",["hi"],[W,E]),
("Kiran Desai","किरण देसाई",["phone basics"],["tailoring"],"beginner","a1",["hi","en"],[N]),
("Manoj Pandey","मनोज पांडे",["electrical"],["gardening"],"expert","a4",["hi"],[W]),
("Leela Chopra","लीला चोपड़ा",["composting"],["phone basics"],"intermediate","a5",["hi","en"],[E]),
("Yusuf Mirza","यूसुफ मिर्जा",["carpentry"],["gardening"],"beginner","a3",["hi","en"],[N,E]),
("Divya Reddy","दिव्या रेड्डी",["phone basics"],["composting"],"expert","a2",["en","hi"],[W,E]),
("Bhavesh Shah","भावेश शाह",["plumbing"],["tailoring"],"beginner","a1",["en"],[E]),
("Zoya Qureshi","जोया कुरैशी",["tailoring"],["plumbing"],"intermediate","a5",["hi","en"],[W,N]),
]
out=[]
for i,(n,h,o,nd,l,a,lg,sl) in enumerate(R,1):
    assert all(x in S for x in o+nd)
    out.append({"id":"d%02d"%i,"name":n+" (demo)","name_hi":h+" (डेमो)","offers":o,"needs":nd,"level":l,"area":a,"languages":lg,"available":sl})
assert len(out)==30
json.dump({"note":"All 30 profiles are made-up demo data. No real people, phone numbers or addresses.","profiles":out},open("/home/user/hunarsetu/data/profiles.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
