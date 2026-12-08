"""Simulated demo data. All names are invented; every row has is_simulated=1."""
import catalog
import db

# (first_name, zone, role, skill_id, level, languages, slots, raw_text)
PEOPLE = [
    ("Meera", "zone_a", "offer", "tailoring_mending", "intermediate", "hi,en", "wd_evening,we_morning", "Main silai aur mending sikha sakti hoon, weekend subah free hoon."),
    ("Sunita", "zone_b", "offer", "tailoring_mending", "expert", "hi", "we_morning,we_afternoon", "Darzi ka kaam 20 saal se karti hoon, rafu aur silai sikha sakti hoon."),
    ("Farida", "zone_d", "offer", "tailoring_mending", "intermediate", "hi,en", "wd_morning", "Kapde ki mending kar sakti hoon, sirf weekday subah."),
    ("Ravi", "zone_a", "offer", "bicycle_repair", "expert", "hi,en", "we_morning,we_afternoon", "Cycle puncture aur chain theek kar sakta hoon, weekend ko free."),
    ("Imran", "zone_c", "offer", "bicycle_repair", "intermediate", "hi", "wd_evening", "Cycle repair sikha sakta hoon, shaam ko."),
    ("Kavita", "zone_a", "offer", "home_composting", "expert", "hi,en", "we_morning", "Ghar ke gile kachre se khaad banana sikha sakti hoon."),
    ("Anil", "zone_e", "offer", "home_composting", "intermediate", "hi", "wd_evening,we_evening", "Composting kar sakta hoon, rasoi ke kachre se khaad."),
    ("Neha", "zone_f", "offer", "home_composting", "intermediate", "en", "we_afternoon", "I can teach home composting for small flats."),
    ("Arjun", "zone_b", "offer", "small_electronics_repair", "intermediate", "hi,en", "wd_evening,we_evening", "Earphones aur charger repair kar sakta hoon, shaam ko."),
    ("Tara", "zone_d", "offer", "small_electronics_repair", "expert", "en,hi", "we_afternoon", "Can fix phones, chargers and earphones. Weekend afternoon."),
    ("Deepak", "zone_c", "offer", "furniture_repair", "intermediate", "hi", "we_morning", "Kursi aur mez ki repair kar sakta hoon, weekend subah."),
    ("Pooja", "zone_e", "offer", "clothes_upcycling", "intermediate", "hi,en", "we_afternoon", "Purane kapde se naya bag aur cushion cover banana sikha sakti hoon."),
    ("Rohan", "zone_f", "offer", "kitchen_gardening", "expert", "hi", "we_morning,we_evening", "Ghar mein sabzi ugana sikha sakta hoon, dhaniya aur pudina."),
    ("Sneha", "zone_b", "offer", "terrace_gardening", "intermediate", "hi,en", "wd_evening", "Terrace garden aur gamle ka setup sikha sakti hoon."),
    ("Mohan", "zone_a", "offer", "food_preservation", "expert", "hi", "we_afternoon", "Achar, papad aur murabba banana sikha sakta hoon."),
    ("Lata", "zone_d", "offer", "solar_cooking", "intermediate", "hi,en", "we_morning", "Solar cooker banana aur use karna sikha sakti hoon."),
    ("Gopal", "zone_c", "offer", "shoe_bag_repair", "expert", "hi", "wd_morning,we_morning", "Joota aur bag ki zip theek kar sakta hoon."),
    ("Ishita", "zone_e", "offer", "paper_recycling_crafts", "beginner", "en", "we_afternoon", "I can teach paper bags and paper mache from old newspapers."),
    ("Vikram", "zone_b", "offer", "appliance_repair_mains", "intermediate", "hi", "we_evening", "Mixer grinder aur pankha repair kar sakta hoon."),
    ("Zoya", "zone_f", "offer", "rainwater_harvesting", "intermediate", "hi,en", "we_morning", "Barish ka pani jama karne ka simple tareeka sikha sakti hoon."),
    ("Aarti", "zone_a", "need", "small_electronics_repair", "beginner", "hi,en", "we_afternoon", "Mera earphones kharab hai, koi theek karna sikha sakta hai?"),
    ("Sachin", "zone_b", "need", "appliance_repair_mains", "beginner", "hi", "wd_evening", "Mixer grinder nahi chalta, madad chahiye."),
    ("Rekha", "zone_c", "need", "home_composting", "beginner", "hi", "we_morning", "Ghar ke kachre se khaad kaise banate hain? Seekhna hai."),
    ("Karan", "zone_a", "need", "tailoring_mending", "beginner", "hi,en", "we_morning", "Kurta ki silai khul gayi hai, mending seekhna hai."),
    ("Nitin", "zone_e", "need", "gas_appliance_repair", "beginner", "hi", "we_morning", "Gas stove ka burner kharab hai, theek karwana hai."),
    ("Divya", "zone_d", "need", "jar_bottle_crafts", "beginner", "hi,en", "we_afternoon", "Kaanch ki bottle se kuch banana seekhna hai."),
]

# (name, zone, org_type, skill_id, handles_high_risk, raw_text)
ORGS = [
    ("Demo Repair Café", "zone_c", "repair_cafe", "appliance_repair_mains", 1, "Simulated partner: volunteers repair fans, mixers and irons on weekends."),
    ("Demo Professional Repairer", "zone_b", "professional", "gas_appliance_repair", 1, "Simulated partner: licensed gas appliance repair."),
    ("Demo NGO Volunteers", "zone_e", "ngo", "ewaste_sorting_awareness", 0, "Simulated partner: e-waste sorting awareness sessions."),
    ("Demo School Eco Club", "zone_d", "school", "waste_segregation_teaching", 0, "Simulated partner: students teach waste segregation."),
]


def wipe(conn):
    conn.executescript("DELETE FROM rule_log; DELETE FROM matches; DELETE FROM profiles;"
                       "DELETE FROM sqlite_sequence WHERE name IN ('rule_log','matches','profiles');")
    conn.commit()


def seed(conn):
    for name, zone, role, skill, level, langs, slots, text in PEOPLE:
        db.insert_profile(conn, first_name=name, locality_id=zone, role=role, skill_id=skill, level=level,
                          languages=langs, slots=slots, raw_text=text, parsed_by="manual",
                          risk=catalog.skill_risk(skill), is_simulated=1)
    for name, zone, org_type, skill, handles, text in ORGS:
        db.insert_profile(conn, first_name=name, locality_id=zone, role="offer", skill_id=skill, level="expert",
                          languages="hi,en", slots="we_morning,we_afternoon", raw_text=text, parsed_by="manual",
                          risk=catalog.skill_risk(skill), is_org=1, org_type=org_type,
                          handles_high_risk=handles, is_simulated=1)


def seed_if_empty(conn):
    if conn.execute("SELECT COUNT(*) FROM profiles").fetchone()[0] == 0:
        seed(conn)


def reset(conn):
    wipe(conn)
    seed(conn)
