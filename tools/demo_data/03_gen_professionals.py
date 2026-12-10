import json
W,E,N="weekday_eve","weekend_morn","weekend_eve"
rows="""electrician|Anil Kumar Singh|अनिल कुमार सिंह
electrician|Bharat Lal Gupta|भरत लाल गुप्ता
electrician|Chandan Mehra|चंदन मेहरा
electrician|Dilip Varma|दिलीप वर्मा
electrician|Eshwar Prasad|ईश्वर प्रसाद
electrician|Firoz Ahmed|फिरोज अहमद
electrician|Govind Rao|गोविंद राव
electrician|Hari Om Sharma|हरि ओम शर्मा
electrician|Imtiyaz Sheikh|इम्तियाज शेख
electrician|Jagdish Patel|जगदीश पटेल
gas_technician|Kailash Chauhan|कैलाश चौहान
gas_technician|Laxman Gawde|लक्ष्मण गावडे
gas_technician|Mukesh Rathi|मुकेश राठी
gas_technician|Nasir Hussain|नासिर हुसैन
gas_technician|Omprakash Yadav|ओमप्रकाश यादव
gas_technician|Pradeep Nair|प्रदीप नायर
appliance_repair|Qasim Raza|कासिम रजा
appliance_repair|Rajiv Menon|राजीव मेनन
appliance_repair|Sudhir Kulkarni|सुधीर कुलकर्णी
appliance_repair|Tarun Bhatt|तरुण भट्ट
appliance_repair|Umesh Jadhav|उमेश जाधव
appliance_repair|Vinod Saini|विनोद सैनी
electronics_repair|Wasim Qureshi|वसीम कुरैशी
electronics_repair|Xavier Dsouza|जेवियर डिसूजा
electronics_repair|Yogesh Malhotra|योगेश मल्होत्रा
electronics_repair|Zubair Ansari|जुबैर अंसारी
electronics_repair|Abhay Joshi|अभय जोशी
electronics_repair|Bilal Khan|बिलाल खान
fire_safety|Chetan Rawat|चेतन रावत
fire_safety|Deepa Nambiar|दीपा नांबियार
fire_safety|Farida Sayyed|फरीदा सैयद
handyman|Gulshan Arora|गुलशन अरोड़ा
handyman|Himmat Singh|हिम्मत सिंह
handyman|Irfan Mulla|इरफान मुल्ला
handyman|Jaya Prakash|जयप्रकाश
handyman|Kamlesh Dubey|कमलेश दुबे""".split("\n")
SL=[[W,E],[E,N],[W,N],[W,E,N],[N],[E],[W]]
LG=[["hi","en"],["hi"],["hi","en"],["en","hi"],["hi"],["hi","en"]]
YEARS=[12,6,18,9,15,4,21,10,7,14,3,11,16,8,19,5,13,22]
out=[]
for i,r in enumerate(rows):
    tr,n,h=r.split("|")
    out.append({"id":"p%02d"%(i+1),"name":n+" (demo)","name_hi":h+" (डेमो)","trade":tr,"years":YEARS[i%len(YEARS)],
      "area":"a%d"%((i*3+2)%5+1),"languages":LG[i%6],"available":SL[(i*2+1)%7]})
assert len(out)==36 and len({p["id"] for p in out})==36
json.dump({"note":"All 36 professional listings are made-up demo data. No phone numbers, addresses or real licences. Always check real ID and licence and ask for a written quote.","professionals":out},open("/home/user/hunarsetu/data/professionals.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
import collections
print(collections.Counter(p["trade"] for p in out)); print(collections.Counter(p["area"] for p in out))
for t in ["electrician","gas_technician","appliance_repair","electronics_repair","fire_safety","handyman"]:
    print(t,"areas",sorted({p["area"] for p in out if p["trade"]==t}))
rules=json.load(open("/home/user/hunarsetu/data/rules.json",encoding="utf-8"))
rules["trade_map"]={"electric":["electrician"],"gas":["gas_technician"],"battery":["electronics_repair"],"heat":["appliance_repair","electrician"],
  "fire":["fire_safety","electrician"],"pressure":["appliance_repair"],"injury":["handyman"],"ai_text":["handyman","electrician"]}
rules["trade_name"]={"electrician":["Electrician","इलेक्ट्रीशियन"],"gas_technician":["Gas technician (LPG)","गैस तकनीशियन (LPG)"],
  "appliance_repair":["Appliance repairer","उपकरण मिस्त्री"],"electronics_repair":["Phone and electronics repairer","फोन व इलेक्ट्रॉनिक्स मिस्त्री"],
  "fire_safety":["Fire-safety inspector","अग्नि-सुरक्षा निरीक्षक"],"handyman":["Skilled handyman","कुशल मिस्त्री"]}
json.dump(rules,open("/home/user/hunarsetu/data/rules.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
