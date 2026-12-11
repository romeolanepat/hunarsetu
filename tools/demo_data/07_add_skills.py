# -*- coding: utf-8 -*-
"""Widen HunarSetu from eight repair skills to a full range of work people can share.

Adds each new skill to data/rules.json: the keyword lexicon used by the local NLP and by the
no-AI fallback, the item name shown as the headline, and three likely reasons for the fallback.
Keywords avoid words the safety rules already block (oven, gas, cooker, microwave, toaster),
because text containing those is blocked before any skill is worked out.

Run from the repo root:  python tools/demo_data/07_add_skills.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# id, English name, Hindi name, keywords, item [en, hi], three likely reasons [en], [hi]
NEW = [
 ("cooking", "Cooking", "खाना बनाना",
  ["cook", "cooking", "recipes?", "curry", "sabzi", "subzi", "dal", "rotis?", "chapati", "masala", "khana",
   "पकान", "खाना", "सब्ज़ी", "सब्जी", "दाल", "रोटी", "मसाला", "रेसिपी", "पकाना", "khana banana"],
  ["a dish to cook", "पकाने की चीज़"],
  ["The method needs practice", "The timing or the heat was not right", "An ingredient or its amount was off"],
  ["तरीक़े में अभ्यास चाहिए", "समय या आँच सही नहीं थी", "कोई सामग्री या उसकी मात्रा ठीक नहीं थी"]),
 ("baking", "Baking", "बेकिंग",
  ["bake", "baking", "baked", "cakes?", "biscuits?", "cookies?", "bread", "pastry", "muffins?", "icing",
   "केक", "बिस्कुट", "ब्रेड", "बेकिंग", "पेस्ट्री", "आइसिंग", "cake banana", "cake banane"],
  ["a cake or baked item", "केक या बेकी हुई चीज़"],
  ["The mixture or its measurement needs practice", "The rising agent was old or missing", "The baking time needs adjusting"],
  ["मिश्रण या माप में अभ्यास चाहिए", "फुलाने वाला सामान पुराना था या नहीं डला", "बेक करने का समय ठीक करना है"]),
 ("pickling", "Pickles and preserves", "अचार और परिरक्षण",
  ["pickles?", "pickling", "achar", "achaar", "jams?", "chutney", "murabba", "preserv\\w*",
   "अचार", "मुरब्बा", "चटनी", "जैम", "परिरक्षण"],
  ["a pickle or preserve", "अचार या परिरक्षित चीज़"],
  ["Moisture got in", "The salt or oil was not enough", "It was not kept in the sun long enough"],
  ["नमी चली गई", "नमक या तेल कम रह गया", "धूप में पूरा नहीं रखा गया"]),
 ("knitting", "Knitting and crochet", "बुनाई और क्रोशिया",
  ["knit", "knitting", "knitted", "crochet", "wool", "woollen", "sweaters?", "mufflers?", "shawl",
   "बुनाई", "ऊन", "स्वेटर", "क्रोशिया", "बुनना", "शॉल"],
  ["a knitted item", "बुनी हुई चीज़"],
  ["A stitch was dropped", "The wool is of a different thickness", "The tension is uneven"],
  ["एक फंदा छूट गया", "ऊन की मोटाई अलग है", "कसाव एक जैसा नहीं है"]),
 ("embroidery", "Embroidery", "कढ़ाई",
  ["embroider\\w*", "kadhai", "needlework", "cross\\s*stitch", "zardozi", "कढ़ाई", "कसीदा", "ज़रदोज़ी"],
  ["an embroidered piece", "कढ़ाई वाला कपड़ा"],
  ["The thread is too thick or thin for the cloth", "The cloth was not held tight enough", "The stitch spacing is uneven"],
  ["धागा कपड़े के हिसाब से मोटा या पतला है", "कपड़ा पूरा कसा नहीं था", "टाँकों की दूरी एक जैसी नहीं है"]),
 ("shoe repair", "Shoe and sandal repair", "जूते-चप्पल की मरम्मत",
  ["shoes?", "sandals?", "chappal", "slippers?", "soles?", "heel", "laces?", "mochi",
   "जूत", "चप्पल", "सैंडल", "तल्ला", "मोची", "फीता"],
  ["a shoe or sandal", "जूता या चप्पल"],
  ["The sole has come away from the upper", "The stitching or glue has given way", "The strap has worn through"],
  ["तल्ला ऊपरी हिस्से से अलग हो गया", "सिलाई या गोंद छूट गया", "पट्टी घिस गई है"]),
 ("toy repair", "Toy repair", "खिलौनों की मरम्मत",
  ["toys?", "dolls?", "teddy", "khilona", "खिलौन", "गुड़िया", "टेडी"],
  ["a toy", "खिलौना"],
  ["A joint or seam has come apart", "A small part has broken off", "The stuffing or filling has shifted"],
  ["जोड़ या सिलाई खुल गई", "कोई छोटा हिस्सा टूट गया", "अंदर की भराई खिसक गई"]),
 ("wall painting", "Wall painting and whitewash", "दीवार की पुताई",
  ["whitewash\\w*", "distemper", "wall\\s*paint\\w*", "putai", "putaai", "primer", "chuna",
   "पुताई", "दीवार", "रंगाई", "चूना", "प्राइमर"],
  ["a wall or surface", "दीवार या सतह"],
  ["The surface was not cleaned first", "Damp is coming through from behind", "The coat was spread too thin"],
  ["सतह पहले साफ़ नहीं की गई", "पीछे से सीलन आ रही है", "परत बहुत पतली लगाई गई"]),
 ("masonry", "Masonry and tiles", "चिनाई और टाइल",
  ["masonry", "bricks?", "tiles?", "cement", "plaster\\w*", "grout", "mistri",
   "चिनाई", "ईंट", "टाइल", "सीमेंट", "प्लास्टर", "मिस्त्री"],
  ["brickwork or tiling", "चिनाई या टाइल का काम"],
  ["The surface underneath has moved", "The mix was too wet or too dry", "Water is getting into the joint"],
  ["नीचे की सतह खिसक गई", "मसाला ज़्यादा गीला या सूखा था", "जोड़ में पानी जा रहा है"]),
 ("furniture polish", "Furniture polish and restoring", "फर्नीचर पॉलिश",
  ["polish\\w*", "varnish\\w*", "lacquer", "sanding", "restor\\w*\\s*furniture", "पॉलिश", "वार्निश", "रगड़ाई"],
  ["a piece of furniture", "फर्नीचर का सामान"],
  ["The old coat was not rubbed down first", "Damp or sunlight has lifted the finish", "The coat went on unevenly"],
  ["पुरानी परत पहले नहीं रगड़ी गई", "सीलन या धूप से परत उखड़ी", "परत एक जैसी नहीं लगी"]),
 ("computer basics", "Computer basics", "कंप्यूटर की बुनियादी बातें",
  ["computers?", "laptops?", "typing", "mouse", "folder", "spreadsheet", "word\\s*file", "copy\\s*paste",
   "कंप्यूटर", "लैपटॉप", "टाइपिंग", "फ़ोल्डर", "माउस"],
  ["something on a computer", "कंप्यूटर की कोई बात"],
  ["The steps have not been practised yet", "A setting was changed by mistake", "The file was saved somewhere else"],
  ["अभी तरीक़े का अभ्यास नहीं हुआ", "कोई सेटिंग ग़लती से बदल गई", "फ़ाइल कहीं और सेव हो गई"]),
 ("online forms", "Online forms and apps", "ऑनलाइन फॉर्म और ऐप",
  ["online\\s*form\\w*", "form\\s*bharna", "aadhaar", "aadhar", "otp", "upi", "net\\s*banking", "e-?seva",
   "ऑनलाइन", "फ़ॉर्म", "फॉर्म", "आधार", "ओटीपी", "यूपीआई"],
  ["an online form or app", "ऑनलाइन फॉर्म या ऐप"],
  ["A required box was left empty", "The document size or format was wrong", "The one-time code expired"],
  ["कोई ज़रूरी खाना खाली रह गया", "दस्तावेज़ का आकार या रूप ग़लत था", "एक बार वाला कोड ख़त्म हो गया"]),
 ("photography", "Photography", "फोटोग्राफी",
  ["photography", "cameras?", "dslr", "tripod", "portrait", "फोटोग्राफी", "कैमरा", "तिपाई"],
  ["a photograph", "तस्वीर"],
  ["The light was behind the subject", "The camera moved while shooting", "The focus was on the wrong place"],
  ["रोशनी विषय के पीछे थी", "खींचते समय कैमरा हिल गया", "फ़ोकस ग़लत जगह था"]),
 ("video editing", "Video editing", "वीडियो एडिटिंग",
  ["video\\s*edit\\w*", "editing\\s*video", "reels?", "youtube", "subtitle\\w*", "वीडियो", "एडिटिंग", "रील", "सबटाइटल"],
  ["a video", "वीडियो"],
  ["The clips were not trimmed to the same length", "The sound and picture drifted apart", "The export setting was wrong"],
  ["क्लिप एक जैसी लंबाई में नहीं कटीं", "आवाज़ और तस्वीर आगे-पीछे हो गईं", "एक्सपोर्ट की सेटिंग ग़लत थी"]),
 ("school tutoring", "School tutoring", "स्कूल की पढ़ाई",
  ["tuitions?", "tutor\\w*", "homework", "exams?", "syllabus", "padhai", "padhna",
   "ट्यूशन", "पढ़ाई", "होमवर्क", "परीक्षा", "स्कूल", "पढ़ना"],
  ["a school subject", "स्कूल का विषय"],
  ["The earlier chapter was not clear", "There has not been enough practice", "The question was read in a hurry"],
  ["पिछला अध्याय साफ़ नहीं हुआ", "अभ्यास कम हुआ है", "सवाल जल्दबाज़ी में पढ़ा गया"]),
 ("spoken english", "Spoken English", "अंग्रेज़ी बोलना",
  ["spoken\\s*english", "english\\s*speaking", "english\\s*bolna", "grammar", "pronunciation", "vocabulary",
   "अंग्रेज़ी", "अंग्रेजी", "इंग्लिश", "ग्रामर", "उच्चारण"],
  ["speaking English", "अंग्रेज़ी बोलना"],
  ["There has been little chance to practise aloud", "The sentence order is being translated word by word", "A few sounds need repeating slowly"],
  ["बोलकर अभ्यास का मौक़ा कम मिला", "वाक्य शब्द-दर-शब्द अनुवाद हो रहा है", "कुछ ध्वनियाँ धीरे-धीरे दोहरानी हैं"]),
 ("maths help", "Maths help", "गणित",
  ["maths?", "mathematics", "algebra", "geometry", "arithmetic", "ganit", "hisaab",
   "गणित", "बीजगणित", "ज्यामिति", "हिसाब", "पहाड़ा"],
  ["a maths problem", "गणित का सवाल"],
  ["A step was skipped in the working", "The basic rule needs revising", "The question was understood differently"],
  ["हल में एक चरण छूट गया", "बुनियादी नियम दोहराना है", "सवाल दूसरे अर्थ में समझा गया"]),
 ("music", "Music and singing", "संगीत और गायन",
  ["music", "singing", "sings?", "guitars?", "tabla", "harmonium", "flute", "bansuri", "riyaz",
   "संगीत", "गाना", "गिटार", "तबला", "हारमोनियम", "बाँसुरी", "रियाज़", "सुर"],
  ["music practice", "संगीत का अभ्यास"],
  ["The timing needs steady practice", "The instrument is out of tune", "The breathing or hand position needs correcting"],
  ["ताल का नियमित अभ्यास चाहिए", "वाद्य बेसुरा है", "साँस या हाथ की स्थिति सुधारनी है"]),
 ("drawing", "Drawing and art", "चित्रकारी",
  ["draw", "drawing", "sketch\\w*", "rangoli", "mehndi", "mehandi", "calligraphy", "doodle",
   "चित्र", "स्केच", "रंगोली", "मेहंदी", "चित्रकारी", "सुलेख"],
  ["a drawing", "चित्र"],
  ["The proportions need measuring first", "The pressure on the pencil is uneven", "The shape was drawn before the outline"],
  ["पहले अनुपात नापना है", "पेंसिल का दबाव एक जैसा नहीं है", "रूपरेखा से पहले आकृति बन गई"]),
 ("dance", "Dance", "नृत्य",
  ["dance", "dancing", "dancer", "nritya", "नृत्य", "डांस", "नाच", "कथक"],
  ["a dance step", "नृत्य का क़दम"],
  ["The count was lost partway", "The weight is on the wrong foot", "The step needs breaking into smaller parts"],
  ["बीच में गिनती छूट गई", "वज़न ग़लत पैर पर है", "क़दम को छोटे हिस्सों में बाँटना है"]),
 ("yoga", "Yoga and stretching", "योग और स्ट्रेचिंग",
  ["yoga", "pranayam\\w*", "asanas?", "stretch\\w*", "meditation", "योग", "प्राणायाम", "आसन", "ध्यान"],
  ["a yoga practice", "योग का अभ्यास"],
  ["The body is not warmed up yet", "The breathing and the movement are not together", "The pose is being held too long too soon"],
  ["शरीर अभी गर्म नहीं हुआ", "साँस और गति साथ नहीं हैं", "आसन जल्दी ही बहुत देर रोका जा रहा है"]),
 ("pottery", "Pottery and clay work", "मिट्टी के बर्तन",
  ["pottery", "potters?", "clay", "matka", "kumhar", "terracotta", "मिट्टी", "घड़ा", "मटका", "कुम्हार", "चाक"],
  ["a clay item", "मिट्टी की चीज़"],
  ["The clay was too wet or too dry", "It was dried too quickly", "The walls were made uneven"],
  ["मिट्टी ज़्यादा गीली या सूखी थी", "बहुत जल्दी सुखा दिया गया", "दीवारें एक जैसी मोटी नहीं बनीं"]),
 ("book repair", "Book and paper repair", "किताब और कागज़ की मरम्मत",
  ["book\\s*bind\\w*", "binding", "origami", "paper\\s*craft", "notebooks?", "jild",
   "किताब", "कागज़", "कागज", "जिल्द", "ओरिगामी"],
  ["a book or paper item", "किताब या कागज़ की चीज़"],
  ["The glue along the spine has dried out", "The stitching through the fold has broken", "The paper has gone brittle"],
  ["जिल्द का गोंद सूख गया", "मोड़ की सिलाई टूट गई", "कागज़ भुरभुरा हो गया"]),
 ("water saving", "Saving water at home", "घर में पानी बचाना",
  ["rain\\s*water", "rainwater", "water\\s*harvest\\w*", "water\\s*saving", "greywater", "soak\\s*pit",
   "बारिश का पानी", "पानी बचाना", "वर्षा जल", "सोख्ता"],
  ["water use at home", "घर में पानी का उपयोग"],
  ["The run-off has nowhere to collect", "The filter or mesh is choked", "The slope sends the water the wrong way"],
  ["बहते पानी के जमा होने की जगह नहीं है", "छलनी या जाली बंद है", "ढलान पानी को ग़लत तरफ़ भेजती है"]),
 ("waste sorting", "Sorting and reusing waste", "कचरा छँटाई और दोबारा उपयोग",
  ["waste\\s*segregat\\w*", "segregat\\w*", "recycl\\w*", "reuse", "upcycl\\w*", "kabaad", "scrap",
   "कचरा", "कबाड़", "पुनर्चक्रण", "छँटाई", "दोबारा उपयोग"],
  ["household waste", "घर का कचरा"],
  ["Wet and dry waste are going into one bin", "There is no separate place for each kind", "The item can still be reused as it is"],
  ["गीला और सूखा कचरा एक ही डिब्बे में जा रहा है", "हर तरह के लिए अलग जगह नहीं है", "चीज़ अभी भी वैसे ही दोबारा काम आ सकती है"]),
]


def main():
    path = os.path.join(ROOT, "data", "rules.json")
    d = json.load(open(path, encoding="utf-8"))
    blocked = {t.lower() for cat in d["rules"].values() for t in cat}
    added = 0
    for sid, en, hi, kw, item, cen, chi in NEW:
        clash = [k for k in kw if k.lower() in blocked]
        assert not clash, "%s uses words the safety rules block: %s" % (sid, clash)
        assert len(cen) == 3 and len(chi) == 3, sid
        if sid in d["skill_name"]:
            continue
        d["kw"][sid] = kw
        d["item"][sid] = item
        d["causes"][sid] = [cen, chi]
        d["skill_name"][sid] = [en, hi]
        added += 1
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("added %d skills; rules.json now covers %d" % (added, len(d["skill_name"])))
    print(", ".join(sorted(d["skill_name"])))


if __name__ == "__main__":
    main()
