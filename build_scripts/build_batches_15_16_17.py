import csv
import json
from pathlib import Path

MASTER_CSV = Path(r"d:\donner\nayepankh_donor_pipeline.csv")
BATCHES_DIR = Path(r"d:\donner\batches")
SCRATCH_DIR = Path(r"C:\Users\PC\.gemini\antigravity\brain\00d9623e-3c07-4aae-b038-587777007b8e\scratch")
BATCHES_DIR.mkdir(parents=True, exist_ok=True)

FIELDNAMES = [
    "ID", "Name", "Company", "Position", "Country", "Email", "LinkedIn", "Website",
    "Charity Evidence", "Lead Score", "Priority", "Research Sources", "Email Draft",
    "Contact Status", "Date Contacted", "Follow-up Date", "Response", "Donation Status",
]

DEC18_BLOCK = [
    "baif", "mmtc", "engineers india", "concor", "hpcl", "indianoil", "ongc", "ptc india",
    "gail", "idfc first", "linde", "pernod ricard", "glenmark", "infosys", "anil agarwal",
    "nand ghar", "vedanta", "hindustan zinc", "mahendra foundation", "bangur", "shree cement",
    "urvi ashok", "jindal", "jamnalal bajaj", "tata trusts", "reliance foundation",
    "godrej foundation", "mazumdar shaw",
]

def score_priority(score):
    return "HOT" if score >= 80 else ("WARM" if score >= 60 else "LOW")

def make_email(greeting, hook):
    return f"""Dear {greeting},

I am writing from NayePankh Foundation, a registered nonprofit based in Kanpur, Uttar Pradesh. {hook}

Our team serves underserved communities through three core programmes:
- **Food For All (Food Relief):** Warm meals and nutrition support delivered with dignity directly where families live and work.
- **Education For All (Child Education):** Learning kits (notebooks, bags, stationery), weekend and informal classes, and consistent mentorship for underprivileged children.
- **Health and Hygiene (Women's Health):** Sanitary pad distribution and open menstrual hygiene awareness sessions for women and adolescent girls.

We are registered under the Societies Registration Act (`R/KAP/08248/2026-2027`), NGO Darpan (`UP/2022/0304922`), Section 12A (`AAGAN9381E25LK01`), and Section 80G (`AAGAN9381E25LK02`). You can review our CSR overview at https://nayepankh.com/csr, and individual or voluntary contributions can be made via https://nayepankh.com/donate?ref=shiv3879.

Could you kindly route this note to the appropriate CSR coordinator or share your guidelines for collaborating with grassroots organisations in Uttar Pradesh? We would be glad to share our programme details and documentation upon request.

Warm regards,  
Shivam  
NayePankh Foundation Volunteer  
+91 9142841324 | https://nayepankh.com/"""

BATCH_15 = [
    ("NPF-281", "CSR Department (Cochin Shipyard)", "Cochin Shipyard Limited", "Dedicated CSR Email", "India (Kochi, Kerala)",
     "csr@cochinshipyard.in", "", "https://cochinshipyard.in/", "Dedicated CSR desk funding education, healthcare, sanitation, and women's empowerment.", 95,
     "https://cochinshipyard.in/", "Cochin Shipyard CSR Team", "Attention: Cochin Shipyard CSR — Education, Health & Food Relief (UP)",
     "Cochin Shipyard's dedicated CSR commitment to education, healthcare, and community welfare closely aligns with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-282", "CSR Nodal Office (BDL)", "Bharat Dynamics Limited (BDL)", "Dedicated CSR Email", "India (Hyderabad, Telangana)",
     "csr.bdl@bdl-india.in", "bdbdl@bdl-india.in", "https://bdl-india.in/", "Defence PSU with dedicated CSR nodal desk supporting education, health, and nutrition.", 95,
     "https://bdl-india.in/", "BDL CSR Team", "Attention: BDL CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "BDL's PSU CSR focus on education, nutrition, and healthcare resonates strongly with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-283", "Community & CSR Dept (Hindustan Copper)", "Hindustan Copper Limited", "Dedicated CSR Email", "India (Kolkata, West Bengal)",
     "community_hcl@hindustancopper.com", "", "https://www.hindustancopper.com/", "Dedicated community/CSR cell supporting education, health, sanitation, and women's welfare.", 94,
     "https://www.hindustancopper.com/", "Hindustan Copper CSR Team", "Attention: Hindustan Copper CSR — Education, Health & Women's Hygiene (UP)",
     "Hindustan Copper's dedicated community welfare initiatives in education, health, and sanitation align closely with our work in Kanpur, Uttar Pradesh."),
    ("NPF-284", "CSR Dept (Shipping Corp of India)", "The Shipping Corporation of India Ltd (SCI)", "Dedicated CSR Email", "India (Mumbai, Maharashtra)",
     "csr@sci.co.in", "", "https://www.shipindia.com/", "Dedicated CSR department supporting education, healthcare, nutrition, and women's welfare.", 94,
     "https://www.shipindia.com/", "SCI CSR Team", "Attention: SCI CSR Team — Food Relief, Child Education & Hygiene (UP)",
     "SCI's CSR commitment to education, nutrition, and community healthcare closely mirrors our three core drives in Kanpur, Uttar Pradesh."),
    ("NPF-285", "CSR Team (Spark Minda Foundation)", "Minda Corporation Limited", "Dedicated CSR Email", "India (Noida, Uttar Pradesh)",
     "csr@mindacorporation.com", "", "https://sparkminda.com/", "UP-headquartered Spark Minda Foundation driving education, healthcare, women's empowerment, and sanitation.", 96,
     "https://sparkminda.com/", "Spark Minda Foundation CSR Team", "UP CSR Collaboration: Child Education, Women's Hygiene & Food Relief (Kanpur)",
     "As a leading Uttar Pradesh-headquartered organisation, Spark Minda Foundation's focus on education and women's empowerment closely complements our work in Kanpur, UP."),
    ("NPF-286", "CSR Committee (eClerxCares)", "eClerx Services Limited", "Dedicated CSR Committee Email", "India (Mumbai, Maharashtra)",
     "CSRCommittee@eClerx.com", "eClerxCares@eclerx.com", "https://eclerx.com/", "Dedicated CSR Committee & eClerxCares council funding education, nutrition, and women's health.", 96,
     "https://eclerx.com/", "eClerx CSR Committee & eClerxCares Team", "Attention: eClerxCares — Education, Nutrition & Women's Hygiene (UP)",
     "eClerxCares' strong commitment to child education, community health, and women's empowerment resonates deeply with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-287", "ESAF Foundation Partnerships", "ESAF Small Finance Bank (ESAF Foundation)", "Dedicated CSR Foundation Email", "India (Thrissur, Kerala)",
     "hello@esaffoundation.org", "", "https://esaffoundation.org/", "Dedicated CSR foundation focused on women's empowerment, health, nutrition, and education.", 95,
     "https://esaffoundation.org/", "ESAF Foundation Team", "Attention: ESAF Foundation — Women's Empowerment, Health & Education (UP)",
     "ESAF Foundation's mission in women's welfare, health, and education aligns closely with our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-288", "Gaurav Mehta (Head - Marketing, PR & CSR)", "DCB Bank Limited", "Head - Marketing, PR & CSR", "India (Mumbai, Maharashtra)",
     "gauravm@dcbbank.com", "", "https://www.dcbbank.com/", "Named Head of CSR leading DCB Bank's education, health, water, and women's empowerment projects.", 95,
     "https://www.dcbbank.com/", "Mr. Mehta and DCB Bank CSR Team", "Attention: Mr. Gaurav Mehta — Education, Health & Hygiene CSR (UP)",
     "DCB Bank's CSR focus on education, preventive health, and community resilience aligns well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-289", "Ishanya Foundation (DFPCL CSR)", "Deepak Fertilisers & Petrochemicals (Ishanya Foundation)", "CSR Foundation Desk", "India (Pune, Maharashtra)",
     "ishanyafoundation@ishanyafoundation.org", "", "https://www.dfpcl.com/", "Dedicated CSR foundation driving women's livelihoods, education, healthcare, and nutrition.", 94,
     "https://www.dfpcl.com/", "Ishanya Foundation Team", "Attention: Ishanya Foundation — Women's Health, Education & Food Relief (UP)",
     "Ishanya Foundation's grassroots work in women's empowerment, health, and education resonates closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-290", "ESG & Sustainability Desk (CIE India)", "CIE Automotive India Limited", "ESG & Sustainability Email", "India (Pune, Maharashtra)",
     "ESG.Sustain@cie-india.com", "", "https://www.cie-india.com/", "Supports education, healthcare, sanitation, and women's empowerment under ESG/CSR.", 92,
     "https://www.cie-india.com/", "CIE India ESG & CSR Team", "Attention: CIE India CSR — Child Education, Hygiene & Food Relief (UP)",
     "CIE India's sustainability and CSR commitment to education, health, and community well-being complements our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-291", "Sustainability Officer (Sapphire Foods)", "Sapphire Foods India Limited", "Sustainability & CSR Officer", "India (Mumbai, Maharashtra)",
     "sustainability.officer@sapphirefoods.in", "", "https://www.sapphirefoods.in/", "QSR operator supporting nutrition, food security, education, and women's welfare.", 92,
     "https://www.sapphirefoods.in/", "Sapphire Foods Sustainability & CSR Team", "Attention: Sapphire Foods CSR — Food Relief, Education & Hygiene (UP)",
     "Sapphire Foods' focus on food, nutrition, and community welfare aligns closely with our Food For All, education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-292", "Christabelle Baptista (CS & ESG)", "Chalet Hotels Limited", "Company Secretary & ESG Contact", "India (Mumbai, Maharashtra)",
     "christabelle.baptista@chalethotels.com", "", "https://www.chalethotels.com/", "Hospitality leader supporting education, nutrition, sanitation, and women's empowerment.", 90,
     "https://www.chalethotels.com/", "Ms. Baptista and Chalet Hotels CSR Team", "Attention: Chalet Hotels CSR — Education, Health & Food Relief (UP)",
     "Chalet Hotels' commitment to social responsibility and community health resonates well with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-293", "Corporate Desk (Oil India Limited)", "Oil India Limited", "Official Corporate Contact", "India (Noida, Uttar Pradesh)",
     "oilindia@oilindia.in", "", "https://www.oil-india.com/", "Maharatna PSU with Noida corporate HQ funding education, health, nutrition, and women's empowerment.", 92,
     "https://www.oil-india.com/", "Oil India CSR Team", "Attention: Oil India CSR (UP HQ) — Education, Health & Food Relief",
     "With Oil India's corporate office in Uttar Pradesh, your CSR programmes in education, healthcare, and women's welfare closely fit our drives in Kanpur, UP."),
    ("NPF-294", "Company Secretary (NLC India)", "NLC India Limited", "Corporate Secretarial & CSR Routing", "India (Neyveli, Tamil Nadu)",
     "cosec@nlcindia.in", "", "https://www.nlcindia.in/", "Navratna PSU funding health, sanitation, education, and women's welfare.", 89,
     "https://www.nlcindia.in/", "NLC India CSR Team", "Attention: NLC India CSR Team — Education, Health & Women's Hygiene (UP)",
     "NLC India's CSR commitment to education, healthcare, and sanitation aligns closely with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-295", "Secretarial Desk (CESC / RPSG)", "CESC Limited (RPSG Group)", "Corporate Secretarial Routing", "India (Kolkata, West Bengal)",
     "secretarial@rpsg.in", "", "https://www.cesc.co.in/", "RPSG Group flagship funding education, healthcare, sanitation, and women's empowerment.", 89,
     "https://www.rpsg.in/", "CESC / RPSG CSR Team", "Attention: CESC / RPSG CSR — Education, Health & Food Relief (UP)",
     "CESC's commitment to community education, healthcare, and sanitation resonates closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-296", "Corporate Desk (Aarti Industries)", "Aarti Industries Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "info@aarti-industries.com", "", "https://www.aarti-industries.com/", "Aarti Foundation executes education, healthcare, women's empowerment, and sanitation drives.", 90,
     "https://www.aarti-industries.com/", "Aarti Foundation & CSR Team", "Attention: Aarti Foundation / CSR — Education, Health & Hygiene (UP)",
     "Aarti Foundation's focus on education, women's welfare, and healthcare aligns closely with our ongoing programmes in Kanpur, Uttar Pradesh."),
    ("NPF-297", "Grievance / Corporate Routing (Mazagon Dock)", "Mazagon Dock Shipbuilders Limited", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "grievance@mazdock.com", "", "https://mazagondock.in/", "Defence PSU investing in child education, nutrition, sanitation, and women's healthcare.", 88,
     "https://mazagondock.in/", "Mazagon Dock CSR Team", "Attention: Mazagon Dock CSR Team — Education, Nutrition & Hygiene (UP)",
     "Mazagon Dock's PSU CSR investments in education, nutrition, and sanitation align well with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-298", "Corporate Comms (GRSE)", "Garden Reach Shipbuilders & Engineers (GRSE)", "Corporate Communications Desk", "India (Kolkata, West Bengal)",
     "senroy.swagata@grse.co.in", "", "https://www.grse.in/", "Defence PSU supporting child education, healthcare, nutrition, and women's welfare.", 89,
     "https://www.grse.in/", "GRSE CSR & Corporate Comms Team", "Attention: GRSE CSR Team — Child Education, Health & Food Relief (UP)",
     "GRSE's CSR initiatives in education, health, and community development resonate closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-299", "Compliance & CSR Routing (MOIL)", "MOIL Limited", "Corporate Compliance Routing", "India (Nagpur, Maharashtra)",
     "compliance@moil.nic.in", "", "https://www.moil.nic.in/", "PSU funding nutrition, healthcare, education, and women's empowerment.", 88,
     "https://www.moil.nic.in/", "MOIL CSR Team", "Attention: MOIL CSR Team — Education, Nutrition & Women's Hygiene (UP)",
     "MOIL's PSU CSR commitment to education, healthcare, and nutrition aligns well with our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-300", "Head Office (Dredging Corp of India)", "Dredging Corporation of India Limited", "Official Head Office Routing", "India (Visakhapatnam, AP)",
     "hodci@dcil.co.in", "", "https://dredge-india.com/", "PSU supporting community education, health, sanitation, and food relief.", 86,
     "https://dredge-india.com/", "DCI CSR Team", "Attention: DCI CSR Team — Child Education, Health & Food Relief (UP)",
     "I am writing from NayePankh Foundation to share our grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
]

BATCH_16 = [
    ("NPF-301", "Corporate Comms (Granules India)", "Granules India Limited", "Corporate Communications Desk", "India (Hyderabad, Telangana)",
     "GILCorporateCommunication@granulesindia.com", "", "https://www.granulesindia.com/", "Supports education, healthcare, sanitation, and women's welfare.", 88,
     "https://www.granulesindia.com/", "Granules India CSR Team", "Attention: Granules India CSR — Education, Health & Hygiene (UP)",
     "Granules India's CSR commitment to healthcare and education aligns closely with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-302", "Corporate Comms (Strides Pharma)", "Strides Pharma Science Limited", "Corporate Communications Desk", "India (Bengaluru, Karnataka)",
     "corpcomm@strides.com", "", "https://www.strides.com/", "Supports healthcare access, education, nutrition, and women's empowerment.", 88,
     "https://www.strides.com/", "Strides Pharma CSR Team", "Attention: Strides Pharma CSR — Health, Hygiene & Child Education (UP)",
     "Strides' focus on healthcare access and community well-being resonates well with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-303", "Corporate Desk (JB Pharma)", "JB Chemicals & Pharmaceuticals Ltd (JB Pharma)", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "corporate@jbcpl.com", "", "https://www.jbpharma.com/", "Supports preventive healthcare, education, sanitation, and women's welfare.", 88,
     "https://www.jbpharma.com/", "JB Pharma CSR Team", "Attention: JB Pharma CSR — Maternal/Women's Health & Education (UP)",
     "JB Pharma's CSR emphasis on healthcare and community welfare closely aligns with our work in Kanpur, Uttar Pradesh."),
    ("NPF-304", "Corporate Comms (Eris Lifesciences)", "Eris Lifesciences Limited", "HR & Corporate Comms", "India (Ahmedabad, Gujarat)",
     "info@eris.co.in", "", "https://www.eris.co.in/", "Supports healthcare awareness, education, and community welfare.", 86,
     "https://www.eris.co.in/", "Eris Lifesciences CSR Team", "Attention: Eris Lifesciences CSR — Health, Hygiene & Education (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-305", "Corporate Desk (Endurance Tech)", "Endurance Technologies Limited", "Official Corporate Contact", "India (Chh. Sambhajinagar, MH)",
     "corporate@endurance.co.in", "", "https://www.endurancegroup.com/", "Sevak Trust drives education, healthcare, sanitation, and women's empowerment.", 89,
     "https://www.endurancegroup.com/", "Endurance / Sevak Trust CSR Team", "Attention: Endurance CSR / Sevak Trust — Education & Hygiene (UP)",
     "Endurance's commitment to education, healthcare, and community welfare aligns closely with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-306", "Corporate Desk (BKT Tyres)", "Balkrishna Industries Limited (BKT)", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "shares@bkt-tires.com", "", "https://www.bkt-tires.com/", "Major CSR spender supporting schools, healthcare, nutrition, and women's welfare.", 88,
     "https://www.bkt-tires.com/", "BKT Tyres CSR Team", "Attention: BKT CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "BKT's strong CSR commitment to education and healthcare resonates well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-307", "Corporate Desk (Tube Investments)", "Tube Investments of India Limited (TII)", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "info@tii.murugappa.com", "", "https://www.tiindia.com/", "Supports education, healthcare, nutrition, and community welfare.", 88,
     "https://www.tiindia.com/", "Tube Investments CSR Team", "Attention: TII CSR Team — Child Education, Health & Food Relief (UP)",
     "Tube Investments' focus on education and community development aligns well with our work in Kanpur, Uttar Pradesh."),
    ("NPF-308", "Headquarters Desk (Sundram Fasteners)", "Sundram Fasteners Limited", "Official Corporate HQ", "India (Chennai, Tamil Nadu)",
     "hq@sfl.co.in", "", "https://www.sundram.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 88,
     "https://www.sundram.com/", "Sundram Fasteners CSR Team", "Attention: Sundram Fasteners CSR — Education, Health & Hygiene (UP)",
     "I am writing from NayePankh Foundation to share our grassroots education, food-relief, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-309", "Anoop Sharma (ESG / Sustainability)", "Varroc Engineering Limited", "ESG & Sustainability Contact", "India (Chh. Sambhajinagar, MH)",
     "Anoop.sharma@varroc.com", "", "https://www.varroc.com/", "Varroc Foundation supports education, healthcare, sanitation, and women's empowerment.", 90,
     "https://www.varroc.com/", "Mr. Sharma and Varroc CSR Team", "Attention: Varroc Foundation / CSR — Education, Health & Hygiene (UP)",
     "Varroc's commitment to education, healthcare, and community well-being resonates closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-310", "Corporate Desk (Ramkrishna Forgings)", "Ramkrishna Forgings Limited", "Official Corporate Contact", "India (Kolkata, West Bengal)",
     "info@ramkrishnaforgings.com", "", "https://www.ramkrishnaforgings.com/", "Supports education, healthcare, sanitation, and community nutrition.", 87,
     "https://www.ramkrishnaforgings.com/", "Ramkrishna Forgings CSR Team", "Attention: Ramkrishna Forgings CSR — Education & Food Relief (UP)",
     "Ramkrishna Forgings' CSR focus on education and community welfare aligns well with our grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-311", "Corporate Desk (Gujarat Pipavav Port)", "Gujarat Pipavav Port Limited (APM Terminals)", "Official Corporate Routing", "India (Pipavav / Mumbai)",
     "investorrelationinppv@apmterminals.com", "", "https://www.pipavav.com/", "Supports women's empowerment, health, nutrition, and education.", 87,
     "https://www.pipavav.com/", "APM Terminals Pipavav CSR Team", "Attention: Pipavav Port CSR — Women's Health, Education & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-312", "Corporate Comms (Blue Dart)", "Blue Dart Express Limited", "Corporate Communications Desk", "India (Mumbai, Maharashtra)",
     "communications@bluedart.com", "", "https://www.bluedart.com/", "GoTeach/GoHelp CSR supports child education, nutrition, and humanitarian relief.", 90,
     "https://www.bluedart.com/", "Blue Dart Corporate Comms & CSR Team", "Attention: Blue Dart CSR — Child Education, Food Relief & Hygiene (UP)",
     "Blue Dart's commitment to child education and community relief closely aligns with our three core programmes in Kanpur, Uttar Pradesh."),
    ("NPF-313", "Corporate Desk (TCI Express)", "TCI Express Limited", "Official Corporate Contact", "India (Gurugram, Haryana)",
     "info@tciexpress.in", "", "https://www.tciexpress.in/", "TCI Foundation supports healthcare, education, sanitation, and women's empowerment.", 89,
     "https://www.tciexpress.in/", "TCI Express & TCI Foundation CSR Team", "Attention: TCI Foundation / CSR — Education, Health & Hygiene (UP)",
     "TCI's longstanding work in community healthcare and education resonates strongly with our ongoing programmes in Kanpur, Uttar Pradesh."),
    ("NPF-314", "Corporate Desk (Gateway Distriparks)", "Gateway Distriparks Limited", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "mail@gatewaydistriparks.com", "", "https://www.gatewaydistriparks.com/", "Supports education, healthcare, sanitation, and community nutrition.", 86,
     "https://www.gatewaydistriparks.com/", "Gateway Distriparks CSR Team", "Attention: Gateway Distriparks CSR — Education, Health & Food Relief (UP)",
     "I am reaching out to share NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-315", "Head Office (VRL Logistics)", "VRL Logistics Limited", "Official Head Office Contact", "India (Hubballi, Karnataka)",
     "headoffice@vrllogistics.com", "", "https://www.vrlgroup.in/", "Supports education, healthcare, nutrition, and community welfare.", 86,
     "https://www.vrlgroup.in/", "VRL Logistics CSR Team", "Attention: VRL Logistics CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-316", "Corporate Routing (Aegis Logistics)", "Aegis Logistics Limited", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "customercare@aegisindia.com", "", "https://www.aegisindia.com/", "Partners with Anarde Foundation on health, education, and women's welfare.", 86,
     "https://www.aegisindia.com/", "Aegis Logistics CSR Team", "Attention: Aegis Logistics CSR — Education, Health & Women's Hygiene (UP)",
     "Aegis Logistics' community initiatives in education and healthcare align well with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-317", "Company Secretary (IndiaMART)", "IndiaMART InterMESH Limited", "Corporate Secretarial Routing", "India (Noida, Uttar Pradesh)",
     "cs@indiamart.com", "", "https://corporate.indiamart.com/", "Noida, UP-headquartered tech leader funding education, healthcare, and women's welfare.", 92,
     "https://corporate.indiamart.com/", "IndiaMART CSR Team", "UP CSR Collaboration: Child Education, Nutrition & Women's Hygiene (Kanpur)",
     "As a leading Uttar Pradesh-headquartered tech company, IndiaMART's CSR commitment to education and welfare closely aligns with our work in Kanpur, UP."),
    ("NPF-318", "Compliance Desk (Affle India)", "Affle (India) Limited", "Corporate Compliance & CSR Routing", "India (Gurugram, Haryana)",
     "compliance@affle.com", "", "https://affle.com/", "Supports education, digital literacy, healthcare, and women's empowerment.", 87,
     "https://affle.com/", "Affle India CSR Team", "Attention: Affle India CSR — Child Education, Health & Hygiene (UP)",
     "Affle's focus on education and inclusive community development aligns well with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-319", "Compliance Officer (Route Mobile)", "Route Mobile Limited", "Corporate Compliance Routing", "India (Mumbai, Maharashtra)",
     "complianceofficer@routemobile.com", "", "https://routemobile.com/", "Supports education, nutrition, healthcare, and women's welfare.", 87,
     "https://routemobile.com/", "Route Mobile CSR Team", "Attention: Route Mobile CSR — Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-320", "Investor & Corporate Desk (Tanla)", "Tanla Platforms Limited", "Corporate Routing Desk", "India (Hyderabad, Telangana)",
     "investorhelp@tanla.com", "", "https://www.tanla.com/", "Supports education, healthcare, and women's empowerment CSR projects.", 86,
     "https://www.tanla.com/", "Tanla Platforms CSR Team", "Attention: Tanla CSR Team — Child Education, Health & Hygiene (UP)",
     "I am writing from NayePankh Foundation to share our grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
]

BATCH_17 = [
    ("NPF-321", "Corporate Desk (Happiest Minds)", "Happiest Minds Technologies Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "investors@happiestminds.com", "", "https://www.happiestminds.com/", "Circle of Happiness CSR supports child nutrition (Akshaya Patra), education, and women's welfare.", 90,
     "https://www.happiestminds.com/", "Happiest Minds CSR Team", "Attention: Happiest Minds CSR — Child Nutrition, Education & Hygiene (UP)",
     "Happiest Minds' Circle of Happiness commitment to child nutrition and education closely mirrors our Food For All and education drives in Kanpur, UP."),
    ("NPF-322", "Corporate Desk (IHCL / Taj Hotels)", "The Indian Hotels Company Limited (IHCL / Taj)", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "info@ihcltata.com", "", "https://www.ihcltata.com/", "Paathya CSR supports nutrition, skilling, education, and women's livelihoods.", 90,
     "https://www.ihcltata.com/", "IHCL Paathya CSR Team", "Attention: IHCL Paathya CSR — Nutrition, Education & Women's Health (UP)",
     "IHCL's Paathya commitment to community nutrition, education, and women's welfare aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-323", "Corporate Comms (EIH / Oberoi Group)", "EIH Limited (The Oberoi Group)", "Corporate Communications Desk", "India (New Delhi, Delhi)",
     "silki.sehgal@oberoigroup.com", "", "https://www.eihltd.com/", "Supports child education, healthcare, sanitation, and women's empowerment.", 89,
     "https://www.eihltd.com/", "Ms. Sehgal and Oberoi Group CSR Team", "Attention: Oberoi Group / EIH CSR — Education, Health & Hygiene (UP)",
     "EIH's community investments in education, health, and hygiene resonate well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-324", "Corporate Desk (Lemon Tree Hotels)", "Lemon Tree Hotels Limited", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "hi@lemontreehotels.com", "", "https://www.lemontreehotels.com/", "Award-winning inclusive employer supporting education, nutrition, and marginalized communities.", 88,
     "https://www.lemontreehotels.com/", "Lemon Tree Hotels CSR Team", "Attention: Lemon Tree CSR — Inclusion, Education & Food Relief (UP)",
     "Lemon Tree's commitment to inclusion and underserved communities closely complements our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-325", "Corporate Desk (Thomas Cook India)", "Thomas Cook (India) Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "enquiry@thomascook.in", "", "https://www.thomascook.in/", "Supports child education, healthcare, nutrition, and women's welfare.", 87,
     "https://www.thomascook.in/", "Thomas Cook India CSR Team", "Attention: Thomas Cook India CSR — Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-326", "Secretarial & Foundation (EaseMyTrip)", "Easy Trip Planners Limited (EaseMyTrip)", "Secretarial / Foundation Routing", "India (New Delhi, Delhi)",
     "emt.secretarial@easemytrip.com", "", "https://www.easemytrip.com/", "EaseMyTrip Foundation supports education, healthcare, food relief, and women's empowerment.", 88,
     "https://www.easemytrip.com/", "EaseMyTrip Foundation & CSR Team", "Attention: EaseMyTrip Foundation — Food Relief, Education & Hygiene (UP)",
     "EaseMyTrip's commitment to community welfare and education aligns well with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-327", "Darpan Batra (Company Secretary)", "Yatra Online Limited", "Company Secretary & Compliance", "India (Gurugram, Haryana)",
     "darpan.batra@yatra.com", "", "https://www.yatra.com/", "Supports education, healthcare, and community welfare initiatives.", 86,
     "https://www.yatra.com/", "Mr. Batra and Yatra CSR Team", "Attention: Yatra Online CSR — Child Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-328", "Company Secretary (Devyani Intl)", "Devyani International Limited", "Corporate Secretarial Routing", "India (Gurugram, Haryana)",
     "companysecretary@dil-rjcorp.com", "", "https://www.dil-rjcorp.com/", "Major QSR operator supporting food security, education, and women's empowerment.", 88,
     "https://www.dil-rjcorp.com/", "Devyani International CSR Team", "Attention: Devyani International CSR — Food Relief, Education & Hygiene (UP)",
     "Devyani International's focus on nutrition and community welfare resonates with our Food For All, education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-329", "Dr. Shatadru Sengupta (CS & Compliance)", "Westlife Foodworld Limited (McDonald's W&S)", "Company Secretary & Compliance", "India (Mumbai, Maharashtra)",
     "shatadru@westlife.co.in", "", "https://www.westlife.co.in/", "Ronald McDonald House Charities & CSR support child health, nutrition, and education.", 89,
     "https://www.westlife.co.in/", "Dr. Sengupta and Westlife CSR Team", "Attention: Westlife Foodworld CSR — Child Nutrition, Health & Education (UP)",
     "Westlife's focus on children's nutrition and community health aligns closely with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-330", "Corporate Desk (CreditAccess Grameen)", "CreditAccess Grameen Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "info@cagrameen.in", "", "https://www.creditaccessgrameen.in/", "CA India Foundation serves rural women with health, menstrual hygiene, education, and nutrition.", 92,
     "https://www.creditaccessgrameen.in/", "CA India Foundation & CreditAccess CSR Team", "Attention: CA India Foundation — Women's Hygiene, Health & Education (UP)",
     "CA India Foundation's remarkable focus on women's health, hygiene, and education closely mirrors our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-331", "Corporate Secretarial (Ujjivan SFB)", "Ujjivan Small Finance Bank Limited", "Corporate Secretarial Routing", "India (Bengaluru, Karnataka)",
     "corporatesecretarial@ujjivan.com", "", "https://www.ujjivansfb.in/", "Chote Kadam & CSR focus on education, sanitation, healthcare, and women's welfare.", 90,
     "https://www.ujjivansfb.in/", "Ujjivan SFB CSR Team", "Attention: Ujjivan SFB CSR — Education, Sanitation & Women's Health (UP)",
     "Ujjivan's focus on education, sanitation, and women's well-being closely aligns with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-332", "Corporate Routing (Equitas SFB)", "Equitas Small Finance Bank Limited", "Official Corporate Routing Desk", "India (Chennai, Tamil Nadu)",
     "customerservice@equitas.bank.in", "", "https://www.equitasbank.com/", "Equitas Development Initiatives Trust runs schools, healthcare, and women's welfare drives.", 89,
     "https://www.equitasbank.com/", "Equitas EDIT & CSR Team", "Attention: Equitas Foundation / CSR — Education, Health & Women's Hygiene (UP)",
     "Equitas' dedication to underprivileged children's education and women's empowerment resonates deeply with our work in Kanpur, Uttar Pradesh."),
    ("NPF-333", "Corporate Routing (Jana SFB)", "Jana Small Finance Bank Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "info@jana.bank.in", "", "https://www.janabank.com/", "Supports education, healthcare, sanitation, and women's livelihoods.", 87,
     "https://www.janabank.com/", "Jana SFB CSR Team", "Attention: Jana SFB CSR Team — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-334", "Investor & BRSR Desk (Suryoday SFB)", "Suryoday Small Finance Bank Limited", "Investor Relations & BRSR Desk", "India (Navi Mumbai, Maharashtra)",
     "inv.relations@suryodaybank.com", "", "https://www.suryodaybank.com/", "Suryoday Foundation focuses on financial/child education, health, and women's empowerment.", 88,
     "https://www.suryodaybank.com/", "Suryoday Foundation & CSR Team", "Attention: Suryoday Foundation / CSR — Education & Women's Hygiene (UP)",
     "Suryoday Foundation's commitment to education and women's welfare closely aligns with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-335", "Board / Secretarial (CSB Bank)", "CSB Bank Limited", "Corporate Secretarial Routing", "India (Thrissur, Kerala)",
     "board@csb.co.in", "", "https://www.csb.co.in/", "Supports child education, healthcare, nutrition, and sanitation.", 86,
     "https://www.csb.co.in/", "CSB Bank CSR Team", "Attention: CSB Bank CSR Team — Child Education, Health & Food Relief (UP)",
     "CSB Bank's CSR initiatives in education, health, and nutrition align well with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-336", "Investor Relations (Firstsource)", "Firstsource Solutions Limited", "Corporate Desk (RPSG Group)", "India (Mumbai, Maharashtra)",
     "investors@firstsource.com", "", "https://www.firstsource.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 86,
     "https://www.firstsource.com/", "Firstsource CSR Team", "Attention: Firstsource CSR — Education, Health & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-337", "Corporate Desk (Hexaware)", "Hexaware Technologies Limited", "Official Corporate Contact", "India (Navi Mumbai, Maharashtra)",
     "info@hexaware.com", "", "https://hexaware.com/", "Supports education, digital literacy, healthcare, and women's empowerment.", 87,
     "https://hexaware.com/", "Hexaware CSR Team", "Attention: Hexaware CSR Team — Child Education, Health & Food Relief (UP)",
     "Hexaware's CSR focus on education and community development aligns well with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-338", "Corporate Desk (L&T Technology Services)", "L&T Technology Services Limited (LTTS)", "Official Corporate Contact", "India (Vadodara, Gujarat)",
     "info@ltts.com", "", "https://www.ltts.com/", "Engineering services leader funding STEM/child education, health, and sanitation.", 88,
     "https://www.ltts.com/", "LTTS CSR Team", "Attention: LTTS CSR Team — Child Education, Health & Women's Hygiene (UP)",
     "LTTS's commitment to education, healthcare, and sustainable community impact resonates closely with our work in Kanpur, Uttar Pradesh."),
    ("NPF-339", "Investor & Corporate Desk (Jubilant FoodWorks)", "Jubilant FoodWorks Limited", "Investor & Corporate Routing", "India (Noida, Uttar Pradesh)",
     "investor@jublfood.com", "", "https://www.jubilantfoodworks.com/", "Noida, UP-headquartered food giant supporting food security, nutrition, and education.", 91,
     "https://www.jubilantfoodworks.com/", "Jubilant FoodWorks CSR Team", "UP CSR Collaboration: Food Relief, Child Education & Hygiene (Kanpur)",
     "As a leading Uttar Pradesh-headquartered food organisation, your commitment to nutrition and community welfare strongly matches our Food For All and education drives in Kanpur, UP."),
    ("NPF-340", "Investor Relations (AU Small Finance Bank)", "AU Small Finance Bank Limited", "Official Corporate Contact", "India (Jaipur, Rajasthan)",
     "customercare@aubank.in", "", "https://www.aubank.in/", "AU Foundation runs large-scale education, healthcare, nutrition, and women's empowerment drives.", 89,
     "https://www.aubank.in/", "AU Foundation & CSR Team", "Attention: AU Foundation / CSR — Education, Health & Women's Hygiene (UP)",
     "AU Foundation's inspiring work in education, health, and women's welfare closely aligns with our active programmes in Kanpur, Uttar Pradesh."),
]

def main():
    existing = list(csv.DictReader(open(MASTER_CSV, encoding="utf-8-sig")))
    existing_ids = {r["ID"] for r in existing}
    existing_emails = {r["Email"].strip().lower() for r in existing}
    existing_cos = {r["Company"].split("(")[0].strip().lower() for r in existing}

    all_new_rows = []
    sheet_ops = []

    for b_num, start_row, data_list in [(15, 282, BATCH_15), (16, 302, BATCH_16), (17, 322, BATCH_17)]:
        b_rows = []
        manifest = []
        body_dir = SCRATCH_DIR / f"gmail_bodies_b{b_num}"
        body_dir.mkdir(parents=True, exist_ok=True)
        md_lines = [f"# Batch {b_num} — Personalised Email Drafts ({data_list[0][0]} to {data_list[-1][0]})\n"]

        for rec in data_list:
            pid, name, company, position, country, email, cc, website, evidence, score, sources, greeting, subject, hook = rec
            el = email.strip().lower()
            cl = company.split("(")[0].strip().lower()
            assert pid not in existing_ids, f"Duplicate ID: {pid}"
            assert el not in existing_emails, f"Duplicate email: {email}"
            assert cl not in existing_cos, f"Duplicate company: {company}"
            for kw in DEC18_BLOCK:
                assert kw not in company.lower(), f"Dec 18 blocklist hit ({kw}) on {company}"
            existing_ids.add(pid)
            existing_emails.add(el)
            existing_cos.add(cl)

            body = make_email(greeting, hook)
            prio = score_priority(score)
            row = {
                "ID": pid,
                "Name": name,
                "Company": company,
                "Position": position,
                "Country": country,
                "Email": email,
                "LinkedIn": "Not verified in search - lookup manually",
                "Website": website,
                "Charity Evidence": evidence,
                "Lead Score": str(score),
                "Priority": prio,
                "Research Sources": sources,
                "Email Draft": body,
                "Contact Status": "Draft Ready - Auto-Send Authorized (Pending Auth)",
                "Date Contacted": "",
                "Follow-up Date": "",
                "Response": "",
                "Donation Status": "Not Contacted",
            }
            b_rows.append(row)
            all_new_rows.append(row)

            body_file = body_dir / f"{pid}.md"
            body_file.write_text(body, encoding="utf-8")
            manifest.append({"id": pid, "to": email, "cc": cc, "subject": subject, "body_file": str(body_file)})
            md_lines.append(f"## {pid} — {company} ({prio} {score}/100)\n**To:** `{email}`" + (f" | **CC:** `{cc}`" if cc else "") + f"\n**Subject:** {subject}\n\n{body}\n\n---\n")

        b_csv = BATCHES_DIR / f"batch_{b_num}_prospects.csv"
        with open(b_csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=FIELDNAMES)
            w.writeheader()
            w.writerows(b_rows)
        (BATCHES_DIR / f"batch_{b_num}_email_drafts.md").write_text("\n".join(md_lines), encoding="utf-8")
        (body_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

        end_row = start_row + len(b_rows) - 1
        sheet_ops.append({
            "op": "write",
            "range": f"DonorPipeline!A{start_row}:R{end_row}",
            "data": [[r[k] for k in FIELDNAMES] for r in b_rows],
        })
        counts = {p: sum(1 for r in b_rows if r["Priority"] == p) for p in ("HOT", "WARM", "LOW")}
        print(f"Batch {b_num}: {len(b_rows)} rows, breakdown={counts}")

    with open(MASTER_CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        w.writerows(existing + all_new_rows)

    payload_path = SCRATCH_DIR / "sheet_b15_b16_b17_payload.json"
    payload_path.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"MASTER CSV TOTAL: {len(existing) + len(all_new_rows)} unique rows!")

if __name__ == "__main__":
    main()
