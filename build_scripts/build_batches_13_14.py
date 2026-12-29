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

BATCH_13 = [
    ("NPF-241", "CSR Department (RITES)", "RITES Limited", "Dedicated CSR Email", "India (Gurugram, Haryana)",
     "csr.rites@rites.com", "", "https://www.rites.com/", "Dedicated CSR desk funding education, healthcare, sanitation, and women's empowerment.", 95,
     "https://www.rites.com/", "RITES CSR Team", "Attention: RITES CSR — Education, Health & Food Relief (UP)",
     "RITES' dedicated CSR commitment to education, healthcare, and community sanitation closely aligns with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-242", "CSR Department (NBCC)", "NBCC (India) Limited", "Dedicated CSR Email", "India (New Delhi, Delhi)",
     "csr@nbccindia.com", "", "https://www.nbccindia.in/", "Dedicated ED/CSR office supporting nutrition, education, sanitation, and women's welfare.", 95,
     "https://www.nbccindia.in/", "NBCC CSR Team", "Attention: NBCC CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "NBCC's PSU CSR focus on nutrition, education, and women's welfare aligns closely with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-243", "CSR Team (Tata Communications)", "Tata Communications Limited", "Dedicated CSR Feedback Email", "India (Mumbai, Maharashtra)",
     "CSR@tatacommunications.com", "", "https://www.tatacommunications.com/", "Dedicated CSR inbox supporting education, health, and women's empowerment initiatives.", 95,
     "https://www.tatacommunications.com/", "Tata Communications CSR Team", "Attention: Tata Communications CSR — Education & Women's Health (UP)",
     "Tata Communications' CSR dedication to education, community health, and women's empowerment resonates deeply with our work in Kanpur, Uttar Pradesh."),
    ("NPF-244", "Sangeeta Robinson (CSO)", "PVR INOX Limited", "Chief Sustainability Officer", "India (Gurugram, Haryana)",
     "sangeeta.robinson@pvrcinemas.com", "investorrelations@pvrinox.com", "https://www.pvrinox.com/", "PVR Nest runs child nutrition, education, healthcare, and women's sanitation programmes.", 95,
     "https://www.pvrinox.com/", "Ms. Robinson and PVR Nest CSR Team", "Attention: PVR Nest / CSO — Child Nutrition, Education & Hygiene (UP)",
     "PVR Nest's remarkable focus on underserved children's education, nutrition, and hygiene strongly mirrors our three core drives in Kanpur, Uttar Pradesh."),
    ("NPF-245", "Sustainability & ESG Desk (360 ONE)", "360 ONE WAM Limited", "ESG & Sustainability Desk", "India (Mumbai, Maharashtra)",
     "sustainability@360.one", "", "https://www.360.one/", "360 ONE Foundation funds education, maternal/child healthcare, and women's welfare.", 93,
     "https://www.360.one/", "360 ONE Foundation & Sustainability Team", "Attention: 360 ONE Foundation — Education, Health & Food Relief (UP)",
     "360 ONE's focus on education, maternal health, and sustainable community impact closely complements our work in Kanpur, Uttar Pradesh."),
    ("NPF-246", "Corporate Care / CSR Routing (IRCTC)", "IRCTC (Indian Railway Catering & Tourism)", "Official Corporate Routing Desk", "India (New Delhi, Delhi)",
     "care@irctc.co.in", "", "https://www.irctc.co.in/", "Major PSU supporting hunger relief, child education, sanitation, and women's health.", 87,
     "https://www.irctc.co.in/", "IRCTC CSR Team", "Attention: IRCTC CSR Team — Food Relief, Education & Women's Hygiene (UP)",
     "IRCTC's public-service heritage and CSR initiatives in nutrition, sanitation, and education resonate well with our drives in Kanpur, Uttar Pradesh."),
    ("NPF-247", "Corporate Desk (RVNL)", "Rail Vikas Nigam Limited (RVNL)", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "info@rvnl.org", "", "https://rvnl.org/", "Navratna PSU funding education, healthcare, nutrition, and sanitation initiatives.", 89,
     "https://rvnl.org/", "RVNL CSR Team", "Attention: RVNL CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "RVNL's CSR initiatives in education, health, and nutrition closely complement our grassroots community programmes in Kanpur, Uttar Pradesh."),
    ("NPF-248", "Corporate Desk (IRCON)", "Ircon International Limited", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "info@ircon.org", "", "https://www.ircon.org/", "Navratna PSU supporting healthcare, child education, sanitation, and women's welfare.", 89,
     "https://www.ircon.org/", "IRCON CSR Team", "Attention: IRCON CSR Team — Education, Health & Food Relief (UP)",
     "IRCON's CSR focus on education, healthcare, and community welfare aligns closely with our ongoing field drives in Kanpur, Uttar Pradesh."),
    ("NPF-249", "Corporate Desk (NCC Limited)", "NCC Limited", "Official Corporate Contact", "India (Hyderabad, Telangana)",
     "info@nccltd.in", "", "https://www.ncclimited.com/", "NCC Foundation supports education, healthcare, nutrition, and rural women's empowerment.", 89,
     "https://www.ncclimited.com/", "NCC Foundation & CSR Team", "Attention: NCC Foundation / CSR — Education, Health & Food Relief (UP)",
     "NCC Foundation's focus on education, healthcare, and community well-being resonates closely with our work in Kanpur, Uttar Pradesh."),
    ("NPF-250", "Corporate Desk (KNR Constructions)", "KNR Constructions Limited", "Official Corporate Contact", "India (Hyderabad, Telangana)",
     "info@knrcl.com", "", "https://www.knrcl.com/", "Supports education, healthcare camps, sanitation, and community food relief.", 86,
     "https://www.knrcl.com/", "KNR Constructions CSR Team", "Attention: KNR Constructions CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-251", "Head Office CSR Routing (PNC Infratech)", "PNC Infratech Limited", "Official UP HQ Contact", "India (Agra, Uttar Pradesh)",
     "ho@pncinfratech.com", "", "https://www.pncinfratech.com/", "Agra, Uttar Pradesh-headquartered infra leader funding education, healthcare, and women's welfare in UP.", 93,
     "https://www.pncinfratech.com/", "PNC Infratech CSR Team", "UP CSR Collaboration: Child Education, Food Relief & Hygiene (Kanpur)",
     "As a leading Uttar Pradesh-headquartered infrastructure company, PNC Infratech's community initiatives align closely with our active work in Kanpur, UP."),
    ("NPF-252", "Corporate Desk (IRB Infrastructure)", "IRB Infrastructure Developers Ltd", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "info@irb.co.in", "", "https://www.irb.co.in/", "IRB Foundation operates schools and supports education, health, and women's empowerment.", 89,
     "https://www.irb.co.in/", "IRB Foundation & CSR Team", "Attention: IRB Foundation / CSR — Child Education & Women's Health (UP)",
     "IRB's commitment to children's education and community well-being closely aligns with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-253", "Corporate Compliance & CSR (Medanta)", "Medanta (Global Health Limited)", "Official Corporate Routing Desk", "India (Gurugram, Haryana)",
     "compliance@medanta.org", "", "https://www.medanta.org/", "Major hospital network operating in UP (Lucknow) supporting preventive health, hygiene, and education.", 92,
     "https://www.medanta.org/", "Medanta CSR & Community Health Team", "Attention: Medanta CSR (UP) — Preventive Health, Hygiene & Education",
     "With Medanta's strong presence in Uttar Pradesh, your focus on preventive health and community well-being closely mirrors our drives in Kanpur, UP."),
    ("NPF-254", "Corporate Desk (Rainbow Children's)", "Rainbow Children's Medicare Ltd", "Official Corporate Contact", "India (Hyderabad, Telangana)",
     "info@rainbowhospitals.in", "", "https://www.rainbowhospitals.in/", "Pediatric & women's healthcare leader supporting child nutrition, maternal health, and education.", 90,
     "https://www.rainbowhospitals.in/", "Rainbow Hospitals CSR Team", "Attention: Rainbow CSR — Child Nutrition, Maternal Health & Hygiene (UP)",
     "Rainbow's mission in child and women's health closely resonates with our nutrition, education, and menstrual hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-255", "Investor & Corporate Desk (Vijaya)", "Vijaya Diagnostic Centre Ltd", "Official Corporate Routing Desk", "India (Hyderabad, Telangana)",
     "ir@vijayadiagnostic.in", "", "https://www.vijayadiagnostic.com/", "Diagnostics leader supporting community healthcare, nutrition, and education.", 87,
     "https://www.vijayadiagnostic.com/", "Vijaya Diagnostic CSR Team", "Attention: Vijaya Diagnostic CSR — Health, Hygiene & Education (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-256", "Secretarial & ESG Desk (Laurus Labs)", "Laurus Labs Limited", "Corporate Secretarial & ESG Desk", "India (Hyderabad, Telangana)",
     "secretarial@lauruslabs.com", "", "https://www.lauruslabs.com/", "Supports education, community healthcare, sanitation, and women's empowerment.", 88,
     "https://www.lauruslabs.com/", "Laurus Labs CSR & ESG Team", "Attention: Laurus Labs CSR — Education, Health & Women's Hygiene (UP)",
     "Laurus Labs' CSR commitment to education, healthcare, and community well-being aligns well with our work in Kanpur, Uttar Pradesh."),
    ("NPF-257", "Corporate Desk (Natco Pharma)", "Natco Pharma Limited", "Official Corporate Routing Desk", "India (Hyderabad, Telangana)",
     "investors@natcopharma.co.in", "", "https://www.natcopharma.co.in/", "Natco Trust runs schools, nutrition, healthcare, and women's welfare programmes.", 90,
     "https://www.natcopharma.co.in/", "Natco Trust & CSR Team", "Attention: Natco Trust / CSR — Child Education, Nutrition & Hygiene (UP)",
     "Natco Trust's dedicated work in child education, nutrition, and healthcare strongly mirrors our three core drives in Kanpur, Uttar Pradesh."),
    ("NPF-258", "Corporate Desk (Gland Pharma)", "Gland Pharma Limited", "Investor & Corporate Routing Desk", "India (Hyderabad, Telangana)",
     "investors@glandpharma.com", "", "https://glandpharma.com/", "Supports healthcare access, nutrition, education, and women's sanitation.", 88,
     "https://glandpharma.com/", "Gland Pharma CSR Team", "Attention: Gland Pharma CSR — Health, Hygiene & Child Education (UP)",
     "Gland Pharma's CSR focus on healthcare and community development aligns well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-259", "Corporate Desk (Akzo Nobel India)", "Akzo Nobel India Limited", "Official Corporate Routing Desk", "India (Gurugram, Haryana)",
     "investor.india@akzonobel.com", "", "https://www.akzonobel.co.in/", "Supports education, community health, sanitation, and women's empowerment.", 89,
     "https://www.akzonobel.co.in/", "Akzo Nobel India CSR Team", "Attention: Akzo Nobel India CSR — Education, Hygiene & Food Relief (UP)",
     "Akzo Nobel India's commitment to community development and education aligns closely with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-260", "Kaushal Agarwal (Compliance / BRSR)", "Greenply Industries Limited", "Company Secretary & BRSR Officer", "India (Kolkata, West Bengal)",
     "kaushal.agarwal@greenply.com", "", "https://www.greenply.com/", "Greenply Foundation supports education, healthcare, sanitation, and women's welfare.", 89,
     "https://www.greenply.com/", "Mr. Agarwal and Greenply CSR Team", "Attention: Greenply Foundation / CSR — Education, Health & Hygiene (UP)",
     "Greenply's CSR focus on education, sanitation, and community well-being resonates closely with our active drives in Kanpur, Uttar Pradesh."),
]

BATCH_14 = [
    ("NPF-261", "Corporate Desk (Page Industries)", "Page Industries Limited (Jockey)", "Investor & Corporate Routing Desk", "India (Bengaluru, Karnataka)",
     "investors@jockeyindia.com", "", "https://pageind.com/", "Strong CSR commitment to women's empowerment, health, hygiene, and education.", 89,
     "https://pageind.com/", "Page Industries CSR Team", "Attention: Page Industries CSR — Women's Hygiene, Health & Education (UP)",
     "Page Industries' CSR emphasis on women's health, hygiene, and education strongly aligns with our drives in Kanpur, Uttar Pradesh."),
    ("NPF-262", "Corporate Office (KPR Mill)", "KPR Mill Limited", "Official Corporate Contact", "India (Coimbatore, Tamil Nadu)",
     "corporate@kprmill.com", "", "https://www.kprmilllimited.com/", "Major textile leader supporting women's education, healthcare, and empowerment.", 88,
     "https://www.kprmilllimited.com/", "KPR Mill CSR Team", "Attention: KPR Mill CSR — Women's Education, Health & Food Relief (UP)",
     "KPR Mill's celebrated commitment to women's education and well-being closely mirrors our ongoing work in Kanpur, Uttar Pradesh."),
    ("NPF-263", "Secretarial & Sustainability (Vardhman)", "Vardhman Textiles Limited", "Corporate Secretarial & Sustainability", "India (Ludhiana, Punjab)",
     "secretarial.lud@vardhman.com", "", "https://www.vardhman.com/", "North India textile major funding education, sanitation, healthcare, and women's empowerment.", 90,
     "https://www.vardhman.com/", "Vardhman Textiles CSR Team", "Attention: Vardhman CSR Team — Education, Health & Women's Hygiene (UP)",
     "Vardhman's longstanding North India focus on education, health, and women's empowerment resonates deeply with our drives in Kanpur, Uttar Pradesh."),
    ("NPF-264", "Corporate Desk (Avenue Supermarts / DMart)", "Avenue Supermarts Limited (DMart)", "Investor & Corporate Routing Desk", "India (Thane, Maharashtra)",
     "investorrelations@dmartindia.com", "", "https://www.dmartindia.com/", "Large retail CSR focused on primary education, nutrition, sanitation, and healthcare.", 90,
     "https://www.dmartindia.com/", "Avenue Supermarts / DMart CSR Team", "Attention: DMart CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "DMart's grassroots focus on child education, nutrition, and school sanitation strongly aligns with our three active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-265", "Corporate Desk (Metro Brands)", "Metro Brands Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "info@metrobrands.com", "", "https://metrobrands.com/", "Supports education, women's welfare, healthcare, and community nutrition.", 87,
     "https://metrobrands.com/", "Metro Brands CSR Team", "Attention: Metro Brands CSR — Education, Health & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-266", "R.J. Saboo (CS / Corporate Affairs)", "The Supreme Industries Limited", "Company Secretary & Corporate Affairs", "India (Mumbai, Maharashtra)",
     "rj_saboo@supreme.co.in", "", "https://www.supreme.co.in/", "Supports education, sanitation, healthcare, and community welfare.", 89,
     "https://www.supreme.co.in/", "Mr. Saboo and Supreme Industries CSR Team", "Attention: Supreme Industries CSR — Education, Sanitation & Food Relief (UP)",
     "Supreme Industries' CSR commitment to sanitation, education, and community welfare aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-267", "Corporate Desk (Astral Limited)", "Astral Limited", "Official Corporate Contact", "India (Ahmedabad, Gujarat)",
     "info@astralltd.com", "", "https://www.astralltd.com/", "Astral Foundation supports child education, healthcare, sanitation, and women's welfare.", 88,
     "https://www.astralltd.com/", "Astral Foundation & CSR Team", "Attention: Astral Foundation / CSR — Education, Hygiene & Health (UP)",
     "Astral Foundation's focus on sanitation, education, and community health complements our ongoing programmes in Kanpur, Uttar Pradesh."),
    ("NPF-268", "Hemal Sadiwala (Company Secretary)", "Cera Sanitaryware Limited", "Company Secretary / Corporate Liaison", "India (Ahmedabad, Gujarat)",
     "hemal.sadiwala@cera-india.com", "", "https://www.cera-india.com/", "Sanitation & hygiene brand supporting education, health, and women's hygiene.", 88,
     "https://www.cera-india.com/", "Mr. Sadiwala and Cera CSR Team", "Attention: Cera CSR Team — Women's Hygiene, Sanitation & Education (UP)",
     "Cera's leadership in hygiene and sanitation strongly aligns with our menstrual hygiene, education, and food-relief drives in Kanpur, Uttar Pradesh."),
    ("NPF-269", "Corporate Desk (Kajaria Ceramics)", "Kajaria Ceramics Limited", "Investor & Corporate Routing Desk", "India (New Delhi, Delhi)",
     "investors@kajariaceramics.com", "", "https://www.kajariaceramics.com/", "Supports education, healthcare, sanitation, and community development in North India.", 88,
     "https://www.kajariaceramics.com/", "Kajaria Ceramics CSR Team", "Attention: Kajaria Ceramics CSR — Education, Health & Food Relief (UP)",
     "Kajaria's strong North India footprint and CSR commitment to education and health align well with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-270", "Corporate Desk (Century Plyboards)", "Century Plyboards (India) Limited", "Investor & Corporate Routing Desk", "India (Kolkata, West Bengal)",
     "investors@centuryply.com", "", "https://www.centuryply.com/", "Supports child education, healthcare, women's empowerment, and sanitation.", 87,
     "https://www.centuryply.com/", "Century Plyboards CSR Team", "Attention: Century Ply CSR — Child Education, Health & Hygiene (UP)",
     "Century Ply's CSR initiatives in child education and community well-being resonate well with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-271", "Corporate Compliance (Varun Beverages)", "Varun Beverages Limited (RJ Corp)", "Corporate Compliance / CSR Routing", "India (Gurugram, Haryana)",
     "complianceofficer@rjcorp.in", "", "https://www.varunbeverages.com/", "Large beverage leader with UP bottling plants supporting education, water, nutrition, and healthcare.", 91,
     "https://www.varunbeverages.com/", "Varun Beverages / RJ Corp CSR Team", "Attention: Varun Beverages CSR (UP) — Nutrition, Education & Hygiene",
     "With Varun Beverages' strong presence in Uttar Pradesh, your CSR commitment to nutrition, education, and community health aligns closely with our work in Kanpur."),
    ("NPF-272", "Corporate Desk (United Breweries)", "United Breweries Limited", "Investor & Corporate Routing Desk", "India (Bengaluru, Karnataka)",
     "ublinvestor@ubmail.com", "", "https://www.unitedbreweries.com/", "Supports water, community health, education, and women's empowerment.", 87,
     "https://www.unitedbreweries.com/", "United Breweries CSR Team", "Attention: United Breweries CSR — Health, Education & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-273", "Corporate Contact (Diageo India / USL)", "United Spirits Limited (Diageo India)", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "Contactus.india@diageo.com", "", "https://www.diageoindia.com/", "Diageo India CSR supports women's empowerment, health, water, and education.", 90,
     "https://www.diageoindia.com/", "Diageo India CSR Team", "Attention: Diageo India CSR — Women's Empowerment, Health & Education (UP)",
     "Diageo India's strong commitment to women's empowerment and community well-being closely aligns with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-274", "Company Secretary (Bikaji Foods)", "Bikaji Foods International Limited", "Corporate Secretarial Routing", "India (Bikaner, Rajasthan)",
     "cs@bikaji.com", "", "https://www.bikaji.com/", "Indian food brand supporting food relief, education, healthcare, and women's welfare.", 88,
     "https://www.bikaji.com/", "Bikaji Foods CSR Team", "Attention: Bikaji Foods CSR — Food Relief, Child Education & Hygiene (UP)",
     "As a leading Indian food company, Bikaji's CSR focus on community nutrition and welfare strongly complements our Food For All and education drives in Kanpur, UP."),
    ("NPF-275", "Atul Sud (Company Secretary)", "Mrs. Bectors Food Specialities Ltd", "Company Secretary / Corporate Liaison", "India (Gurugram / Ludhiana)",
     "atul.sud@bectorfoods.com", "", "https://www.bectorfoods.com/", "Leading food & bakery company supporting nutrition, education, and community health.", 88,
     "https://www.bectorfoods.com/", "Mr. Sud and Mrs. Bectors CSR Team", "Attention: Mrs. Bectors CSR — Food Relief, Education & Hygiene (UP)",
     "Mrs. Bectors' commitment to community welfare and nutrition resonates closely with our Food For All, education, and women's hygiene work in Kanpur, UP."),
    ("NPF-276", "Monika Jaggia (CS & Corp Dev)", "LT Foods Limited (Daawat)", "VP / Company Secretary", "India (Gurugram, Haryana)",
     "monika.jaggia@ltfoods.com", "", "https://www.ltfoods.com/", "Global food company supporting hunger relief, child education, and women's empowerment.", 90,
     "https://www.ltfoods.com/", "Ms. Jaggia and LT Foods CSR Team", "Attention: LT Foods CSR — Food Relief, Education & Women's Hygiene (UP)",
     "LT Foods' leadership in nutrition and community development aligns strongly with our Food For All, child education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-277", "Company Secretary (KRBL Limited)", "KRBL Limited (India Gate)", "Corporate Secretarial Routing", "India (Noida, Uttar Pradesh)",
     "cs@krblindia.com", "", "https://www.krblrice.com/", "Noida, UP-headquartered food giant supporting hunger relief, education, and women's empowerment.", 92,
     "https://www.krblrice.com/", "KRBL CSR Team", "UP CSR Collaboration: Food Relief, Child Education & Hygiene (Kanpur)",
     "As a major Uttar Pradesh-headquartered food organisation, KRBL's CSR focus on nutrition, education, and community welfare closely matches our work in Kanpur, UP."),
    ("NPF-278", "Secretarial Desk (Hatsun Agro)", "Hatsun Agro Product Limited", "Corporate Secretarial Routing", "India (Chennai, Tamil Nadu)",
     "secretarial@hap.in", "", "https://www.hap.in/", "Dairy & nutrition leader supporting child nutrition, education, and rural women.", 88,
     "https://www.hap.in/", "Hatsun Agro CSR Team", "Attention: Hatsun Agro CSR — Child Nutrition, Education & Women's Health (UP)",
     "Hatsun Agro's focus on nutrition and community welfare resonates well with our grassroots food-relief, education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-279", "Compliance Officer (Indus Towers)", "Indus Towers Limited", "Corporate Compliance & CSR Routing", "India (Gurugram, Haryana)",
     "compliance.officer@industowers.com", "", "https://www.industowers.com/", "Pragati CSR programme supports digital/primary education, health, and women's empowerment.", 90,
     "https://www.industowers.com/", "Indus Towers Pragati CSR Team", "Attention: Indus Towers Pragati CSR — Education & Women's Health (UP)",
     "Indus Towers' Pragati CSR focus on education, health, and women's empowerment closely complements our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-280", "Corporate Compliance (KFintech)", "KFin Technologies Limited (KFintech)", "Corporate Compliance Routing", "India (Hyderabad, Telangana)",
     "compliance.corp@kfintech.com", "", "https://www.kfintech.com/", "Supports education, healthcare, women's welfare, and community nutrition.", 87,
     "https://www.kfintech.com/", "KFintech CSR Team", "Attention: KFintech CSR Team — Child Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
]

def main():
    existing = list(csv.DictReader(open(MASTER_CSV, encoding="utf-8-sig")))
    existing_ids = {r["ID"] for r in existing}
    existing_emails = {r["Email"].strip().lower() for r in existing}
    existing_cos = {r["Company"].split("(")[0].strip().lower() for r in existing}

    all_new_rows = []
    sheet_ops = []

    for b_num, start_row, data_list in [(13, 242, BATCH_13), (14, 262, BATCH_14)]:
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
                "Contact Status": "Draft Ready - Auto-Send Authorized",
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

    payload_path = SCRATCH_DIR / "sheet_b13_b14_payload.json"
    payload_path.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"MASTER CSV TOTAL: {len(existing) + len(all_new_rows)} unique rows!")

if __name__ == "__main__":
    main()
