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

# Pre-Batch Dec 18 blocklist keywords (strict)
DEC18_BLOCK = [
    "baif", "mmtc", "engineers india", "concor", "hpcl", "indianoil", "ongc", "ptc india",
    "gail", "idfc first", "linde", "pernod ricard", "glenmark", "infosys", "anil agarwal",
    "nand ghar", "vedanta", "hindustan zinc", "mahendra foundation", "bangur", "shree cement",
    "urvi ashok", "jindal", "jamnalal bajaj", "tata trusts", "reliance foundation",
    "godrej foundation", "mazumdar shaw",
]

def score_priority(score):
    return "HOT" if score >= 80 else ("WARM" if score >= 60 else "LOW")

def make_email(greeting, company_short, hook, routing_line=None):
    routing = routing_line or (
        "Could you kindly route this note to the appropriate CSR coordinator or share your guidelines "
        "for collaborating with grassroots organisations in Uttar Pradesh? We would be glad to share "
        "our programme details and documentation upon request."
    )
    return f"""Dear {greeting},

I am writing from NayePankh Foundation, a registered nonprofit based in Kanpur, Uttar Pradesh. {hook}

Our team serves underserved communities through three core programmes:
- **Food For All (Food Relief):** Warm meals and nutrition support delivered with dignity directly where families live and work.
- **Education For All (Child Education):** Learning kits (notebooks, bags, stationery), weekend and informal classes, and consistent mentorship for underprivileged children.
- **Health and Hygiene (Women's Health):** Sanitary pad distribution and open menstrual hygiene awareness sessions for women and adolescent girls.

We are registered under the Societies Registration Act (`R/KAP/08248/2026-2027`), NGO Darpan (`UP/2022/0304922`), Section 12A (`AAGAN9381E25LK01`), and Section 80G (`AAGAN9381E25LK02`). You can review our CSR overview at https://nayepankh.com/csr, and individual or voluntary contributions can be made via https://nayepankh.com/donate?ref=shiv3879.

{routing}

Warm regards,  
Shivam  
NayePankh Foundation Volunteer  
+91 9142841324 | https://nayepankh.com/"""

# Tuple format:
# (id, name, company, position, city_state, email, cc, website, evidence, score, sources, greeting, subject, hook)
BATCH_10 = [
    ("NPF-181", "CSR Department (HUDCO)", "HUDCO (Housing and Urban Development Corp)", "Dedicated CSR Email", "India (New Delhi, Delhi)",
     "csr@hudco.org", "", "https://www.hudco.org.in/", "Dedicated CSR desk supporting community sanitation, health, education, and vulnerable urban communities.", 95,
     "https://www.hudco.org.in/", "HUDCO CSR Team", "Attention: HUDCO CSR — Education, Health & Food Relief (Kanpur, UP)",
     "HUDCO's CSR commitment to inclusive urban communities, health, and education aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-182", "CSR Department (IREDA)", "IREDA (Indian Renewable Energy Development Agency)", "Dedicated CSR Email", "India (New Delhi, Delhi)",
     "csr@ireda.in", "", "https://www.ireda.in/", "Dedicated CSR cell supporting nutrition, education, healthcare, and women's empowerment.", 95,
     "https://www.ireda.in/", "IREDA CSR Team", "Attention: IREDA CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "IREDA's CSR initiatives in education, health, and community well-being resonate strongly with our field work in Kanpur, Uttar Pradesh."),
    ("NPF-183", "CSR Department (IGL)", "Indraprastha Gas Limited (IGL)", "Dedicated CSR Email", "India (New Delhi, Delhi)",
     "csr@igl.co.in", "", "https://www.iglonline.net/", "Dedicated CSR inbox funding preventive health, women's welfare, education, and sanitation in North India.", 96,
     "https://www.iglonline.net/", "IGL CSR Team", "Attention: IGL CSR — Preventive Health, Hygiene & Education (UP)",
     "IGL's strong North India CSR focus on education, preventive health, and women's welfare closely matches our community drives in Kanpur, Uttar Pradesh."),
    ("NPF-184", "CSR Team (Can Fin Homes)", "Can Fin Homes Limited", "Dedicated CSR Email", "India (Bengaluru, Karnataka)",
     "csr@canfinhomes.com", "", "https://www.canfinhomes.com/", "Dedicated CSR email supporting child education, healthcare, nutrition, and women's empowerment.", 94,
     "https://www.canfinhomes.com/", "Can Fin Homes CSR Team", "Attention: Can Fin Homes CSR — Education, Health & Food Relief (UP)",
     "Can Fin Homes' dedicated CSR programmes in education, healthcare, and nutrition align closely with our grassroots initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-185", "Federal Bank CSR / Hormis Memorial Foundation", "The Federal Bank Limited", "Dedicated CSR Department", "India (Kochi, Kerala)",
     "csr@federalbank.co.in", "", "https://www.federalbank.co.in/", "Dedicated CSR desk supporting education scholarships, healthcare, hunger relief, and women's empowerment.", 95,
     "https://www.federal.bank.in/", "Federal Bank CSR Team", "Attention: Hormis Memorial Foundation / CSR — Education & Women's Health (UP)",
     "Federal Bank's CSR programmes supporting education, healthcare, and community welfare closely complement our work in Kanpur, Uttar Pradesh."),
    ("NPF-186", "Ashok Leyland Foundation Team", "Ashok Leyland Foundation", "CSR Foundation Desk", "India (Chennai, Tamil Nadu)",
     "reachus@ashokleylandfoundation.com", "", "https://www.ashokleylandfoundation.com/", "Dedicated corporate foundation supporting child education (Road to School), health, and women's empowerment.", 95,
     "https://www.ashokleylandfoundation.com/", "Ashok Leyland Foundation Team", "Attention: Ashok Leyland Foundation — Child Education & Women's Health (UP)",
     "Ashok Leyland Foundation's flagship commitment to child education and community health strongly aligns with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-187", "Avashya Foundation / CSR Partnerships", "Allcargo Logistics (Avashya Foundation)", "CSR Partnerships Desk", "India (Mumbai, Maharashtra)",
     "letspartner@allcargo.group", "", "https://www.allcargologistics.com/", "Dedicated CSR partnership inbox supporting education, health, nutrition, and women's empowerment.", 95,
     "https://www.allcargo.group/", "Avashya Foundation & Allcargo CSR Team", "Grassroots Partnership: Education, Nutrition & Women's Hygiene (Kanpur, UP)",
     "Avashya Foundation's focus on education, health, and women's empowerment resonates deeply with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-188", "Rishi Pathania (Global Head - CSR)", "UPL Limited", "Global Head - CSR", "India (Mumbai, Maharashtra)",
     "rishi.pathania@uplonline.com", "contact@uplonline.com", "https://www.upl-ltd.com/", "Named Global Head of CSR leading UPL's education, healthcare, sanitation, and women's empowerment initiatives.", 96,
     "https://www.upl-ltd.com/", "Mr. Pathania and UPL CSR Team", "Attention: Mr. Rishi Pathania — Education, Health & Women's Hygiene (UP)",
     "UPL's global CSR commitment to education, community health, and women's empowerment closely mirrors our three core drives in Kanpur, Uttar Pradesh."),
    ("NPF-189", "Vikas Yadav (CSR Contact)", "PI Industries Limited", "CSR Team Contact", "India (Udaipur / Gurugram)",
     "vikasyadav@piind.com", "", "https://www.piindustries.com/", "PI Foundation focuses on education, healthcare, women's empowerment, and rural community development.", 93,
     "https://www.piindustries.com/", "Vikas and PI Industries CSR Team", "Grassroots CSR Collaboration: Education, Health & Food Relief (UP)",
     "PI Industries' community investments in education, healthcare, and women's welfare closely align with our work in Kanpur, Uttar Pradesh."),
    ("NPF-190", "V-Guard Foundation CSR Team", "V-Guard Industries Limited", "Foundation Compliance & CSR", "India (Kochi, Kerala)",
     "cscompliance@vguard.in", "mail@vguard.in", "https://www.vguard.in/", "V-Guard Foundation focuses on education, healthcare, nutrition, and community hygiene.", 92,
     "https://www.vguard.in/", "V-Guard Foundation Team", "Attention: V-Guard Foundation — Child Education & Women's Health (UP)",
     "V-Guard Foundation's initiatives in education, health, and community well-being align well with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-191", "Ashish Kumar (Group CS / CSR Liaison)", "Dixon Technologies (India) Limited", "Chief Legal Counsel & Group CS", "India (Noida, Uttar Pradesh)",
     "ashish.k@dixoninfo.com", "investorrelations@dixoninfo.com", "https://www.dixoninfo.com/", "UP-headquartered electronics leader supporting education, healthcare, and women's welfare in Uttar Pradesh.", 94,
     "https://www.dixoninfo.com/", "Mr. Kumar and Dixon CSR Team", "UP CSR Collaboration: Child Education, Nutrition & Hygiene (Kanpur)",
     "As a leading Uttar Pradesh-based organisation, Dixon's CSR focus on education and community health closely complements our active programmes in Kanpur, UP."),
    ("NPF-192", "Sustainability & ESG Team (Lodha)", "Macrotech Developers (Lodha Foundation)", "ESG & Sustainability Desk", "India (Mumbai, Maharashtra)",
     "sustainability@lodhagroup.com", "", "https://www.lodhagroup.in/", "Lodha Foundation drives education, women's empowerment (Unnati), healthcare, and nutrition initiatives.", 93,
     "https://www.lodhagroup.in/", "Lodha Sustainability & Foundation Team", "Attention: Lodha Foundation / CSR — Education & Women's Welfare (UP)",
     "Lodha's community focus on women's empowerment, education, and well-being resonates closely with our three core initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-193", "Sustainability & BRSR Desk (GNFC)", "Gujarat Narmada Valley Fertilizers & Chemicals (GNFC)", "Sustainability & CSR Desk", "India (Bharuch, Gujarat)",
     "sustainability@gnfc.in", "", "https://www.gnfc.in/", "GNFC leads Neem Project women's empowerment, healthcare, sanitation, and education CSR programmes.", 94,
     "https://www.gnfc.in/", "GNFC Sustainability & CSR Team", "Attention: GNFC CSR — Women's Empowerment, Health & Education (UP)",
     "GNFC's celebrated women's empowerment, hygiene, and education initiatives strongly align with our grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-194", "ESG & Sustainability Team (Petronet LNG)", "Petronet LNG Limited", "ESG & CSR Reporting Desk", "India (New Delhi, Delhi)",
     "esg@petronetlng.in", "", "https://petronetlng.in/", "Petronet LNG CSR funds nutrition, healthcare, education, and women's sanitation projects.", 93,
     "https://petronetlng.in/", "Petronet LNG ESG & CSR Team", "Attention: Petronet LNG CSR — Education, Health & Food Relief (UP)",
     "Petronet LNG's CSR priorities in education, healthcare, and nutrition closely reflect our active community programmes in Kanpur, Uttar Pradesh."),
    ("NPF-195", "Mohd Dilshad (Apollo Tyres Foundation)", "Apollo Tyres Limited", "CSR Foundation Lead", "India (Gurugram, Haryana)",
     "mohd.dilshad@apollotyres.com", "info.apollo@apollotyres.com", "https://www.apollotyres.com/", "Apollo Tyres Foundation runs public health, nutrition, menstrual hygiene, and education programmes.", 95,
     "https://www.apollotyres.com/", "Mr. Dilshad and Apollo Tyres Foundation Team", "Attention: Apollo Tyres Foundation — Women's Hygiene, Health & Education (UP)",
     "Apollo Tyres Foundation's leadership in preventive healthcare, hygiene, and community welfare strongly aligns with our drives in Kanpur, Uttar Pradesh."),
    ("NPF-196", "Corporate Affairs & CSR (Delhivery)", "Delhivery Limited", "Corporate Affairs Desk", "India (Gurugram, Haryana)",
     "corporateaffairs@delhivery.com", "", "https://www.delhivery.com/", "Logistics leader supporting education, nutrition, healthcare, and community livelihoods.", 91,
     "https://www.delhivery.com/", "Delhivery Corporate Affairs & CSR Team", "Attention: Delhivery CSR — Food Relief, Child Education & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-197", "CSR / Corporate Liaison (Ipca)", "Ipca Laboratories Limited", "Corporate Liaison Contact", "India (Mumbai, Maharashtra)",
     "havishkamath@ipca.com", "", "https://www.ipca.com/", "Ipca's Prabhat Foundation supports healthcare, child education, nutrition, and women's empowerment.", 92,
     "https://www.ipca.com/", "Ipca CSR & Prabhat Foundation Team", "Attention: Ipca CSR / Prabhat Foundation — Health, Hygiene & Education (UP)",
     "Ipca's healthcare, nutrition, and education commitments align closely with our ongoing community initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-198", "Suresh Nair (Navin Fluorine CSR)", "Navin Fluorine International Limited", "Corporate CSR Contact", "India (Mumbai, Maharashtra)",
     "suresh.nair@nfil.in", "", "https://www.nfil.in/", "Supports rural healthcare, education, sanitation, and women's empowerment initiatives.", 91,
     "https://www.nfil.in/", "Mr. Nair and Navin Fluorine CSR Team", "Grassroots CSR Introduction: Education, Health & Women's Hygiene (UP)",
     "Navin Fluorine's CSR focus on education, sanitation, and healthcare resonates strongly with our work in Kanpur, Uttar Pradesh."),
    ("NPF-199", "CSR & Helpdesk (NALCO)", "National Aluminium Company Limited (NALCO)", "Corporate Helpdesk / CSR Routing", "India (Bhubaneswar, Odisha)",
     "helpdesk@nalcoindia.co.in", "", "https://nalcoindia.com/", "NALCO Foundation supports education, healthcare, sanitation, and women's empowerment.", 89,
     "https://nalcoindia.com/", "NALCO Foundation & CSR Team", "Attention: NALCO CSR Team — Education, Health & Food Relief (UP)",
     "NALCO Foundation's focus on education, health, and community development aligns well with our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-200", "Company Secretary / CSR Foundation (NMDC)", "NMDC Limited (NMDC CSR Foundation)", "Corporate Secretarial & CSR Routing", "India (Hyderabad, Telangana)",
     "cs@nmdc.co.in", "", "https://www.nmdc.co.in/", "NMDC CSR Foundation funds education, health, nutrition, and women's welfare projects.", 90,
     "https://www.nmdc.co.in/", "NMDC CSR Foundation Team", "Attention: NMDC CSR Foundation — Child Education, Nutrition & Hygiene (UP)",
     "NMDC CSR Foundation's investments in nutrition, education, and women's welfare align closely with our field work in Kanpur, Uttar Pradesh."),
]

BATCH_11 = [
    ("NPF-201", "Corporate Services (Bank of Baroda)", "Bank of Baroda", "Official Corporate Routing Desk", "India (Vadodara / Mumbai)",
     "investorservices@bankofbaroda.bank.in", "", "https://www.bankofbaroda.in/", "Major PSU bank with strong UP presence funding education, healthcare, and women's empowerment.", 88,
     "https://www.bankofbaroda.bank.in/", "Bank of Baroda CSR Team", "Attention: Bank of Baroda CSR Team — Education, Health & Food Relief (UP)",
     "Bank of Baroda's extensive presence in Uttar Pradesh and CSR focus on education, healthcare, and women's welfare closely fit our work in Kanpur, UP."),
    ("NPF-202", "Chief Compliance Officer Desk (Union Bank)", "Union Bank of India", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "cco@unionbankofindia.bank.in", "", "https://www.unionbankofindia.co.in/", "Union Bank Social Foundation supports education, sanitation, healthcare, and women's livelihoods.", 88,
     "https://www.unionbankofindia.bank.in/", "Union Bank Social Foundation & CSR Team", "Attention: Union Bank Social Foundation — Education & Women's Hygiene (UP)",
     "Union Bank Social Foundation's commitment to education, healthcare, and women's empowerment aligns closely with our community drives in Kanpur, UP."),
    ("NPF-203", "Corporate Desk (Indian Bank)", "Indian Bank", "Official Corporate Routing Desk", "India (Chennai, Tamil Nadu)",
     "investors@indianbank.bank.in", "", "https://www.indianbank.in/", "Indian Bank Trust for Rural Development & CSR supports education, health, and women's self-help groups.", 87,
     "https://www.indianbank.bank.in/", "Indian Bank CSR Team", "Attention: Indian Bank CSR Team — Child Education, Health & Food Relief (UP)",
     "Indian Bank's community welfare initiatives in education, health, and women's empowerment align well with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-204", "Head Office Share / Corporate Desk (BOI)", "Bank of India", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "headoffice.share@bankofindia.bank.in", "", "https://bankofindia.co.in/", "Supports education, healthcare, sanitation, and women's empowerment under PSU CSR.", 87,
     "https://bankofindia.bank.in/", "Bank of India CSR Team", "Attention: Bank of India CSR Team — Education, Health & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-205", "Corporate Desk (South Indian Bank)", "South Indian Bank", "Official Corporate Routing Desk", "India (Thrissur, Kerala)",
     "sibcorporate@sib.bank.in", "", "https://www.southindianbank.com/", "CSR initiatives cover child education, healthcare, nutrition, and sanitation.", 86,
     "https://www.southindianbank.com/", "South Indian Bank CSR Team", "Attention: South Indian Bank CSR — Education, Nutrition & Hygiene (UP)",
     "South Indian Bank's CSR support for child education, nutrition, and healthcare aligns nicely with our grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-206", "Corporate Desk (Karur Vysya Bank)", "Karur Vysya Bank", "Official Corporate Routing Desk", "India (Karur, Tamil Nadu)",
     "kvb_sig@kvb.bank.in", "", "https://www.kvb.co.in/", "Supports community healthcare, child education, sanitation, and food relief.", 86,
     "https://www.kvb.co.in/", "Karur Vysya Bank CSR Team", "Attention: KVB CSR Team — Child Education, Health & Food Relief (UP)",
     "Karur Vysya Bank's commitment to community healthcare, education, and nutrition closely complements our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-207", "Customer & Corporate Desk (City Union Bank)", "City Union Bank", "Official Routing Desk", "India (Kumbakonam, Tamil Nadu)",
     "customercare@cityunionbank.in", "", "https://www.cityunionbank.com/", "CSR supports primary education, healthcare access, and community nutrition.", 85,
     "https://www.cityunionbank.com/", "City Union Bank CSR Team", "Attention: City Union Bank CSR — Education, Health & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots child education, food-relief, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-208", "Corporate Desk (Atul Ltd)", "Atul Limited", "Official Corporate Contact", "India (Atul / Valsad, Gujarat)",
     "contact@atul.co.in", "", "https://www.atul.co.in/", "Atul Foundation executes large-scale education, health, women's empowerment, and sanitation programmes.", 91,
     "https://www.atul.co.in/", "Atul Foundation & CSR Team", "Attention: Atul Foundation / CSR — Education, Hygiene & Food Relief (UP)",
     "Atul Foundation's longstanding work in education, health, and women's empowerment strongly aligns with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-209", "Corporate Secretariat (Deepak Nitrite)", "Deepak Nitrite Limited", "Official Corporate Routing Desk", "India (Vadodara, Gujarat)",
     "investor@deepaknitrite.com", "", "https://www.godeepak.com/", "Deepak Foundation runs maternal/child health, education, and women's empowerment programmes.", 90,
     "https://www.godeepak.com/", "Deepak Foundation & CSR Team", "Attention: Deepak Foundation / CSR — Maternal Health, Hygiene & Education (UP)",
     "Deepak Foundation's initiatives in maternal health, education, and women's welfare closely mirror our core work in Kanpur, Uttar Pradesh."),
    ("NPF-210", "Corporate Desk (Shree Renuka Sugars)", "Shree Renuka Sugars Limited", "Company Secretary / Corporate Routing", "India (Mumbai, Maharashtra)",
     "groupcs@renukasugars.com", "", "https://www.renukasugars.com/", "CSR initiatives span rural education, healthcare, sanitation, and women's empowerment.", 87,
     "https://www.renukasugars.com/", "Shree Renuka Sugars CSR Team", "Attention: Shree Renuka Sugars CSR — Education, Health & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots child education, nutrition, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-211", "Corporate Info (Kaveri Seed)", "Kaveri Seed Company Limited", "Official Corporate Contact", "India (Secunderabad, Telangana)",
     "info@kaveriseeds.in", "cs@kaveriseeds.in", "https://www.kaveriseeds.in/", "Supports rural education, drinking water, health camps, and women's welfare.", 86,
     "https://www.kaveriseeds.in/", "Kaveri Seed CSR Team", "Attention: Kaveri Seed CSR — Education, Health & Food Relief (UP)",
     "Kaveri Seed's commitment to rural education and community health aligns closely with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-212", "Corporate Desk (Chambal Fertilisers)", "Chambal Fertilisers and Chemicals Limited", "Investor / Corporate Routing Desk", "India (Kota, Rajasthan)",
     "isc@chambal.in", "", "https://www.chambalfertilisers.com/", "KK Birla Memorial / CFCL CSR focuses on education, preventive health, sanitation, and women's SHGs.", 89,
     "https://www.chambalfertilisers.com/", "Chambal Fertilisers CSR Team", "Attention: CFCL CSR Team — Education, Preventive Health & Hygiene (UP)",
     "Chambal Fertilisers' CSR initiatives in education, sanitation, and women's empowerment resonate strongly with our work in Kanpur, Uttar Pradesh."),
    ("NPF-213", "Corporate Info (GSFC)", "Gujarat State Fertilizers & Chemicals Ltd (GSFC)", "Official Corporate Routing Desk", "India (Vadodara, Gujarat)",
     "info@gsfcltd.com", "", "https://www.gsfclimited.com/", "CSR covers education, healthcare, nutrition, and rural women's empowerment.", 88,
     "https://www.gsfclimited.com/", "GSFC CSR Team", "Attention: GSFC CSR Team — Child Education, Health & Food Relief (UP)",
     "I am writing from NayePankh Foundation to share our grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-214", "Corporate BRSR Desk (RCF)", "Rashtriya Chemicals and Fertilizers Ltd (RCF)", "BRSR & Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "corptech@rcfltd.com", "", "https://www.rcfltd.com/", "RCF CSR focuses on nutrition, child education, sanitation, and women's healthcare.", 89,
     "https://www.rcfltd.com/", "RCF CSR Team", "Attention: RCF CSR Team — Nutrition, Education & Women's Hygiene (UP)",
     "RCF's PSU CSR focus on nutrition, education, and women's health aligns well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-215", "Company Secretary (NFL)", "National Fertilizers Limited (NFL)", "Corporate Compliance & CSR Routing", "India (Noida, Uttar Pradesh)",
     "cs@nfl.co.in", "", "https://www.nationalfertilizers.com/", "Noida-headquartered PSU actively funding education, healthcare, and sanitation in Uttar Pradesh.", 91,
     "https://www.nationalfertilizers.com/", "NFL CSR Team", "Attention: NFL CSR Team (UP) — Education, Health & Food Relief",
     "With NFL headquartered in Uttar Pradesh, its CSR focus on education, sanitation, and community health strongly complements our drives in Kanpur, UP."),
    ("NPF-216", "Corporate Desk (SJVN)", "SJVN Limited", "Official Corporate Contact", "India (Shimla, Himachal Pradesh)",
     "info@sjvn.nic.in", "", "https://sjvn.nic.in/", "SJVN Foundation invests in healthcare, nutrition, education, and women's empowerment.", 88,
     "https://sjvn.nic.in/", "SJVN Foundation & CSR Team", "Attention: SJVN Foundation / CSR — Education, Health & Women's Hygiene (UP)",
     "SJVN Foundation's investments in education, health, and women's empowerment resonate closely with our grassroots initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-217", "Corporate Routing (NHPC)", "NHPC Limited", "Official Corporate Routing Desk", "India (Faridabad, Haryana)",
     "webmaster@nhpc.in", "", "https://www.nhpcindia.com/", "Major PSU supporting education, healthcare, sanitation, and women's welfare across North India.", 88,
     "https://www.nhpcindia.com/", "NHPC CSR Team", "Attention: NHPC CSR Team — Child Education, Nutrition & Women's Health (UP)",
     "NHPC's CSR initiatives across North India in education, health, and sanitation align closely with our work in Kanpur, Uttar Pradesh."),
    ("NPF-218", "Corporate Desk (IRFC)", "Indian Railway Finance Corporation (IRFC)", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "info@irfc.co.in", "", "https://irfc.co.in/", "Major PSU funding healthcare, nutrition, education, and women's sanitation projects.", 89,
     "https://irfc.co.in/", "IRFC CSR Team", "Attention: IRFC CSR Team — Food Relief, Education & Women's Hygiene (UP)",
     "IRFC's CSR commitment to healthcare, nutrition, and education closely complements our three core drives in Kanpur, Uttar Pradesh."),
    ("NPF-219", "Investor & Corporate Desk (Mahanagar Gas)", "Mahanagar Gas Limited (MGL)", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "investorrelations@mahanagargas.com", "", "https://www.mahanagargas.com/", "MGL CSR funds education, preventive healthcare, nutrition, and women's empowerment.", 88,
     "https://www.mahanagargas.com/", "MGL CSR Team", "Attention: Mahanagar Gas CSR — Education, Health & Women's Hygiene (UP)",
     "MGL's CSR programmes supporting education, preventive healthcare, and women's empowerment align well with our work in Kanpur, Uttar Pradesh."),
    ("NPF-220", "Corporate Communications (Dabur)", "Dabur India Limited", "Corporate Communications Desk", "India (Ghaziabad, Uttar Pradesh)",
     "corpcomm@dabur.com", "", "https://www.dabur.com/", "UP-based FMCG leader running Sundesh Foundation for women's empowerment, health, nutrition, and education.", 94,
     "https://www.dabur.com/", "Dabur Corporate Communications & Sundesh CSR Team", "Attention: Dabur / Sundesh CSR (UP) — Nutrition, Education & Women's Health",
     "Dabur's UP-rooted CSR work via Sundesh in nutrition, women's empowerment, health, and education closely mirrors our active drives in Kanpur, UP."),
]

BATCH_12 = [
    ("NPF-221", "Secretarial Desk (Shriram Finance)", "Shriram Finance Limited", "Corporate Secretarial Routing", "India (Chennai / Mumbai)",
     "secretarial@shriramfinance.in", "", "https://www.shriramfinance.in/", "Shriram Foundation focuses on rural education, women's empowerment, health, and nutrition.", 90,
     "https://www.shriramfinance.in/", "Shriram Foundation & CSR Team", "Attention: Shriram Foundation / CSR — Education, Health & Food Relief (UP)",
     "Shriram Foundation's focus on education, women's welfare, and community health aligns closely with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-222", "Corporate Desk (Sundaram Finance)", "Sundaram Finance Limited", "Official Corporate Routing Desk", "India (Chennai, Tamil Nadu)",
     "investorservices@sundaramfinance.in", "", "https://www.sundaramfinance.in/", "Supports education, healthcare, sanitation, and community welfare programmes.", 87,
     "https://www.sundaramfinance.in/", "Sundaram Finance CSR Team", "Attention: Sundaram Finance CSR — Child Education, Health & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-223", "Corporate Desk (PNB Housing Finance)", "PNB Housing Finance Limited", "Official Corporate Routing Desk", "India (New Delhi, Delhi)",
     "Investor.Relations@pnbhousing.com", "", "https://www.pnbhousing.com/", "Pehel Foundation focuses on education, healthcare, women's empowerment, and sanitation.", 90,
     "https://www.pnbhousing.com/", "Pehel Foundation & PNB Housing CSR Team", "Attention: Pehel Foundation / PNB Housing CSR — Education & Hygiene (UP)",
     "Pehel Foundation's focus on healthcare, education, and women's empowerment closely complements our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-224", "Corporate Office (LIC Housing Finance)", "LIC Housing Finance Limited", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "lichousing@lichousing.com", "", "https://www.lichousing.com/", "LIC HFL CSR supports education, maternal/child healthcare, nutrition, and sanitation.", 89,
     "https://www.lichousing.com/", "LIC HFL CSR Team", "Attention: LIC HFL CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "LIC Housing Finance's CSR commitment to education, healthcare, and nutrition aligns well with our field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-225", "Corporate Desk (BEL)", "Bharat Electronics Limited (BEL)", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "info@belindia.co.in", "", "https://bel-india.in/", "Major Defence PSU investing heavily in education, health, nutrition, and women's empowerment.", 89,
     "https://bel-india.in/", "BEL CSR Team", "Attention: BEL CSR Team — Child Education, Health & Food Relief (UP)",
     "BEL's PSU CSR focus on education, healthcare, and community welfare resonates closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-226", "Corporate Directorate (SAIL)", "Steel Authority of India Limited (SAIL)", "Official Corporate Routing Desk", "India (New Delhi, Delhi)",
     "director.finance@sail.in", "", "https://www.sail.co.in/", "SAIL CSR drives education, health camps, nutrition, and women's empowerment across India.", 90,
     "https://www.sail.co.in/", "SAIL CSR Directorate", "Attention: SAIL CSR Team — Education, Nutrition & Women's Hygiene (UP)",
     "SAIL's nationwide CSR commitment to education, healthcare, and women's welfare aligns strongly with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-227", "Corporate Enquiries (Escorts Kubota)", "Escorts Kubota Limited", "Official Corporate Routing Desk", "India (Faridabad, Haryana)",
     "reach.ekl@escortskubota.com", "", "https://www.escortskubota.com/", "CSR initiatives cover education, healthcare, women's empowerment, and community nutrition.", 88,
     "https://www.escortskubota.com/", "Escorts Kubota CSR Team", "Attention: Escorts Kubota CSR — Education, Health & Food Relief (UP)",
     "Escorts Kubota's community development focus in North India closely aligns with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-228", "Corporate Desk (CEAT / RPG Foundation)", "CEAT Limited (RPG Foundation)", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "investors@ceat.com", "", "https://www.ceat.com/", "RPG Foundation drives education, women's empowerment, healthcare, and sanitation initiatives.", 89,
     "https://www.ceat.com/", "CEAT & RPG Foundation CSR Team", "Attention: CEAT / RPG Foundation CSR — Education & Women's Hygiene (UP)",
     "RPG Foundation's focus on education, women's empowerment, and community health resonates closely with our drives in Kanpur, Uttar Pradesh."),
    ("NPF-229", "Company Secretary (Exide Industries)", "Exide Industries Limited", "Corporate Secretarial Routing", "India (Kolkata, West Bengal)",
     "cosec@exide.co.in", "", "https://www.exideindustries.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 87,
     "https://www.exideindustries.com/", "Exide Industries CSR Team", "Attention: Exide Industries CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-230", "Corporate Desk (Ramco Cements)", "The Ramco Cements Limited", "Investor & Corporate Routing Desk", "India (Chennai, Tamil Nadu)",
     "investorrelations@ramcocements.co.in", "", "https://www.ramcocements.in/", "CSR focuses on healthcare, education, sanitation, and women's empowerment.", 87,
     "https://www.ramcocements.in/", "Ramco Cements CSR Team", "Attention: Ramco Cements CSR — Education, Health & Food Relief (UP)",
     "Ramco Cements' CSR initiatives in education, sanitation, and healthcare align well with our programmes in Kanpur, Uttar Pradesh."),
    ("NPF-231", "Company Secretary (Oberoi Realty)", "Oberoi Realty Limited", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "cs@oberoirealty.com", "", "https://www.oberoirealty.com/", "Supports education, healthcare, sanitation, and community nutrition programmes.", 86,
     "https://www.oberoirealty.com/", "Oberoi Realty CSR Team", "Attention: Oberoi Realty CSR — Child Education, Health & Hygiene (UP)",
     "I am writing from NayePankh Foundation to share our grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-232", "Corporate Desk (Prestige Estates)", "Prestige Estates Projects Limited", "Investor & Corporate Routing Desk", "India (Bengaluru, Karnataka)",
     "investors@prestigeconstructions.com", "", "https://www.prestigeconstructions.com/", "Prestige Foundation supports education, healthcare, nutrition, and community welfare.", 87,
     "https://www.prestigeconstructions.com/", "Prestige Foundation & CSR Team", "Attention: Prestige Foundation / CSR — Education, Nutrition & Hygiene (UP)",
     "Prestige Foundation's focus on education, nutrition, and healthcare aligns closely with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-233", "Corporate Desk (Brigade Enterprises)", "Brigade Enterprises Limited", "Investor & Corporate Routing Desk", "India (Bengaluru, Karnataka)",
     "investors@brigadegroup.com", "", "https://www.brigadegroup.com/", "Brigade Foundation invests in education, healthcare, and community development.", 87,
     "https://www.brigadegroup.com/", "Brigade Foundation & CSR Team", "Attention: Brigade Foundation / CSR — Education, Health & Food Relief (UP)",
     "Brigade Foundation's commitment to education and community health complements our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-234", "Corporate Feedback Desk (Sobha)", "Sobha Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "webfeedback@sobha.com", "", "https://www.sobha.com/", "Sri Kurumba Educational & Charitable Trust runs major women's empowerment, health, and education drives.", 88,
     "https://www.sobha.com/", "Sobha CSR & Sri Kurumba Trust Team", "Attention: Sobha CSR / Trust — Education, Women's Welfare & Hygiene (UP)",
     "Sobha's longstanding commitment to education, healthcare, and women's empowerment resonates deeply with our work in Kanpur, Uttar Pradesh."),
    ("NPF-235", "Company Secretary (Phoenix Mills)", "The Phoenix Mills Limited", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "secretarial@phoenixmills.com", "", "https://www.thephoenixmills.com/", "Supports education, healthcare, sanitation, and women's empowerment CSR projects.", 86,
     "https://www.thephoenixmills.com/", "Phoenix Mills CSR Team", "Attention: Phoenix Mills CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-236", "Company Secretary (Symphony)", "Symphony Limited", "Corporate Secretarial Routing", "India (Ahmedabad, Gujarat)",
     "companysecretary@symphonylimited.com", "", "https://www.symphonylimited.com/", "CSR initiatives include education, healthcare, sanitation, and women's welfare.", 85,
     "https://www.symphonylimited.com/", "Symphony CSR Team", "Attention: Symphony CSR Team — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots education, food-relief, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-237", "Corporate Comms (Orient Electric)", "Orient Electric Limited", "Corporate Communications Desk", "India (New Delhi, Delhi)",
     "mediacontact@orientelectric.com", "", "https://www.orientelectric.com/", "CK Birla Group company supporting education, health, sanitation, and women's welfare.", 87,
     "https://www.orientelectric.com/", "Orient Electric CSR Team", "Attention: Orient Electric CSR — Education, Health & Women's Hygiene (UP)",
     "Orient Electric's CSR focus on education, sanitation, and community health aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-238", "Company Secretary (Amber Enterprises)", "Amber Enterprises India Limited", "Corporate Secretarial Routing", "India (Gurugram, Haryana)",
     "cs_corp@ambergroupindia.com", "", "https://www.ambergroupindia.com/", "Supports education, healthcare, sanitation, and women's empowerment programmes.", 86,
     "https://www.ambergroupindia.com/", "Amber Enterprises CSR Team", "Attention: Amber Enterprises CSR — Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-239", "Corporate Desk (TTK Prestige)", "TTK Prestige Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "ttkcorp@ttkprestige.com", "", "https://ttkprestige.com/", "TTK CSR focuses on education, healthcare, sanitation, and women's empowerment.", 87,
     "https://ttkprestige.com/", "TTK Prestige CSR Team", "Attention: TTK Prestige CSR — Child Education, Health & Hygiene (UP)",
     "TTK Prestige's commitment to women's empowerment, health, and education aligns nicely with our community drives in Kanpur, Uttar Pradesh."),
    ("NPF-240", "Corporate Desk (Jyothy Labs)", "Jyothy Labs Limited", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "secretarial@jyothy.com", "", "https://www.jyothylabs.com/", "FMCG hygiene & homecare leader supporting education, sanitation, and women's hygiene.", 88,
     "https://www.jyothylabs.com/", "Jyothy Labs CSR Team", "Attention: Jyothy Labs CSR — Women's Hygiene, Education & Food Relief (UP)",
     "Jyothy Labs' focus on hygiene, sanitation, and community well-being strongly complements our menstrual hygiene, education, and food-relief drives in Kanpur, UP."),
]

def main():
    existing = list(csv.DictReader(open(MASTER_CSV, encoding="utf-8-sig")))
    existing_ids = {r["ID"] for r in existing}
    existing_emails = {r["Email"].strip().lower() for r in existing}
    existing_cos = {r["Company"].split("(")[0].strip().lower() for r in existing}

    all_new_rows = []
    sheet_ops = []

    for b_num, start_row, data_list in [(10, 182, BATCH_10), (11, 202, BATCH_11), (12, 222, BATCH_12)]:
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

            body = make_email(greeting, company, hook)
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

        # Save separate batch CSV & MD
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

    # Append to Master CSV
    with open(MASTER_CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        w.writerows(existing + all_new_rows)

    payload_path = SCRATCH_DIR / "sheet_b10_b11_b12_payload.json"
    payload_path.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"MASTER CSV TOTAL: {len(existing) + len(all_new_rows)} unique rows!")

if __name__ == "__main__":
    main()
