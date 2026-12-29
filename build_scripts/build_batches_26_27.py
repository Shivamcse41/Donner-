import csv
import json
from pathlib import Path

MASTER_CSV = Path(r"d:\donner\nayepankh_donor_pipeline.csv")
PHASE2_DIR = Path(r"d:\donner\batches_phase2")
DRAFTS_DIR = PHASE2_DIR / "reports_and_drafts"
JSON_DIR = PHASE2_DIR / "json_logs"
DRAFTS_DIR.mkdir(parents=True, exist_ok=True)
JSON_DIR.mkdir(parents=True, exist_ok=True)

FIELDNAMES = [
    "ID", "Name", "Company", "Position", "Country", "Email", "LinkedIn", "Website",
    "Charity Evidence", "Lead Score", "Priority", "Research Sources", "Email Draft",
    "Contact Status", "Date Contacted", "Follow-up Date", "Response", "Donation Status",
]

DEC18_BLOCK = [
    "baif", "mmtc", "engineers india", "container corp", "hpcl", "indianoil", "ongc", "ptc india",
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

Could you kindly share your CSR grant / partnership guidelines or route this note to the concerned programme lead? We would welcome the opportunity to submit a formal concept note aligned with your priorities and share all compliance documentation upon request.

Warm regards,  
Shivam  
NayePankh Foundation Volunteer  
+91 9142841324 | https://nayepankh.com/"""

# Batch 26 (NPF-495 to NPF-514): Top Foundations, NBFCs, PSUs & Dedicated CSR Desks (India INR)
BATCH_26 = [
    ("NPF-495", "Feeding India Partnerships", "Feeding India (Zomato / Eternal Ltd)", "CSR & Hunger Relief Desk", "India (Gurugram, Haryana)",
     "contact@feedingindia.org", "", "https://www.feedingindia.org/", "India's largest hunger-relief CSR initiative addressing malnutrition and daily meal access.", 97,
     "https://www.feedingindia.org/", "Feeding India Team", "Hunger Relief & Nutrition Collaboration — NayePankh Foundation (Kanpur, UP)",
     "Feeding India's mission to eradicate hunger and malnutrition aligns directly with our active Food For All warm-meal drives in Kanpur, Uttar Pradesh."),
    ("NPF-496", "Mahindra Finance CSR Foundation", "Mahindra Finance CSR Foundation", "Dedicated CSR Foundation Desk", "India (Mumbai, Maharashtra)",
     "mmfsl.csrfoundation@mahindra.com", "", "https://www.mahindrafinance.com/", "Dedicated Section 8 CSR arm of Mahindra & Mahindra Financial Services funding education and community welfare.", 96,
     "https://www.mahindrafinance.com/", "Mahindra Finance CSR Foundation Team", "CSR Partnership Inquiry: Child Education, Nutrition & Women's Hygiene (Kanpur, UP)",
     "Mahindra Finance CSR Foundation's focus on inclusive community welfare and education strongly mirrors our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-497", "Accelerate Indian Philanthropy", "Accelerate Indian Philanthropy (AIP)", "Philanthropic Network Desk", "India (New Delhi / Mumbai)",
     "info@indianphilanthropy.org", "", "https://www.indianphilanthropy.org/", "Coalition connecting India's major philanthropists, foundations, and high-impact grassroots nonprofits.", 95,
     "https://www.indianphilanthropy.org/", "Accelerate Indian Philanthropy Team", "Grassroots Philanthropy Introduction — NayePankh Foundation (Kanpur, UP)",
     "Given AIP's vital role connecting Indian philanthropists with committed grassroots organisations, we would be grateful to introduce our Kanpur, UP programmes."),
    ("NPF-498", "NDDB Foundation for Nutrition", "NDDB Foundation for Nutrition (NFN)", "Giftmilk & Child Nutrition Desk", "India (Anand, Gujarat)",
     "giftmilk@nfn.org.in", "", "https://www.nfn.org.in/", "National Dairy Development Board's dedicated nutrition foundation fighting child malnutrition across India.", 95,
     "https://www.nfn.org.in/", "NDDB Foundation for Nutrition Team", "Child Nutrition Collaboration Inquiry — NayePankh Foundation (Kanpur, UP)",
     "NFN's pioneering Giftmilk and child nutrition work resonates deeply with our Food For All and child education efforts serving underprivileged families in Kanpur, UP."),
    ("NPF-499", "L&T Finance CSR Team", "L&T Finance Limited (LTFS)", "Dedicated CSR Mailbox", "India (Mumbai, Maharashtra)",
     "csr@ltfs.com", "", "https://www.ltfs.com/", "Major NBFC running large-scale INR CSR programmes in women's empowerment, health, and rural education.", 96,
     "https://www.ltfs.com/", "L&T Finance CSR Team", "Attention: L&T Finance CSR — Women's Hygiene, Child Education & Food Relief (UP)",
     "L&T Finance's strong CSR commitment to women's empowerment and community resilience closely mirrors our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-500", "Capri Global Capital CSR Team", "Capri Global Capital Limited", "Dedicated CSR Mailbox", "India (Mumbai, Maharashtra)",
     "csr@capriglobal.in", "", "https://www.capriloans.in/", "Listed NBFC running dedicated CSR drives in education, healthcare, and women's empowerment.", 94,
     "https://www.capriloans.in/", "Capri Global CSR Team", "Attention: Capri Global CSR — Education, Health & Women's Welfare (Kanpur, UP)",
     "Capri Global's focus on education, healthcare, and women's empowerment aligns closely with our ongoing grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-501", "IFFCO Foundation Team", "IFFCO Foundation (Indian Farmers Fertiliser Coop)", "Foundation Desk", "India (Gurugram, Haryana)",
     "iffcofoundation@iffco.in", "", "https://www.iffco.in/", "Major UP/North India-linked cooperative foundation supporting education, health, and rural welfare.", 95,
     "https://www.iffco.in/", "IFFCO Foundation Team", "UP/North India Collaboration: Food Relief, Child Education & Hygiene (Kanpur)",
     "IFFCO Foundation's deep roots in community welfare across North India and Uttar Pradesh motivate us to share our active grassroots work in Kanpur."),
    ("NPF-502", "Amar Ujala Foundation", "Amar Ujala Foundation (AUF)", "Dedicated Foundation Email", "India (Noida, Uttar Pradesh)",
     "foundation@amarujala.com", "", "https://amarujalafoundation.org/", "UP-headquartered media foundation running education scholarships, health camps, and social welfare drives.", 94,
     "https://amarujalafoundation.org/", "Amar Ujala Foundation Team", "Uttar Pradesh Collaboration: Child Education, Nutrition & Hygiene (Kanpur)",
     "With Amar Ujala Foundation's inspiring UP-wide impact in education and community health, we would love to explore collaborating on our Kanpur grassroots initiatives."),
    ("NPF-503", "Lenskart Foundation Team", "Lenskart Foundation", "Foundation Desk", "India (Gurugram / Faridabad)",
     "help@lenskartfoundation.com", "", "https://lenskartfoundation.com/", "Dedicated social impact foundation of Lenskart supporting community health and underserved youth.", 90,
     "https://lenskartfoundation.com/", "Lenskart Foundation Team", "Community Health & Child Welfare Inquiry — NayePankh Foundation (Kanpur, UP)",
     "Lenskart Foundation's mission to improve well-being and opportunity for underserved communities aligns warmly with our grassroots work in Kanpur, UP."),
    ("NPF-504", "Shri R. Murahari", "Power Finance Corporation Limited (PFC)", "GM (CSR) — Nodal Officer", "India (New Delhi, Delhi)",
     "r_murahari@pfcindia.com", "", "https://www.pfcindia.com/", "Maharatna CPSE with massive annual INR CSR outlay spanning health, nutrition, education, and sanitation.", 96,
     "https://www.pfcindia.com/", "Shri R. Murahari (GM — CSR, PFC)", "Attention: PFC CSR — Nutrition, Child Education & Women's Hygiene (Kanpur, UP)",
     "Power Finance Corporation's leadership in nation-building CSR across nutrition, education, and health strongly aligns with our grassroots programmes in Kanpur, UP."),
    ("NPF-505", "SAIL Bhilai Steel Plant CSR", "SAIL — Bhilai Steel Plant", "Dedicated CSR Cell", "India (Bhilai, Chhattisgarh)",
     "csr.bsp@gmail.com", "", "https://www.sail.co.in/", "Flagship Maharatna SAIL unit operating large-scale community education, nutrition, and healthcare CSR.", 91,
     "https://www.sail.co.in/", "SAIL Bhilai Steel Plant CSR Team", "CSR Collaboration Inquiry: Education, Nutrition & Women's Hygiene (NayePankh)",
     "SAIL's long legacy of community health, nutrition, and education inspires us to introduce NayePankh Foundation's grassroots programmes."),
    ("NPF-506", "SECL CSR Department", "South Eastern Coalfields Limited (SECL)", "Dedicated CSR Cell", "India (Bilaspur, Chhattisgarh)",
     "csr.secl@gmail.com", "", "https://www.secl-cil.in/", "Largest Coal India subsidiary executing major INR CSR budgets in education, health, and nutrition.", 91,
     "https://www.secl-cil.in/", "SECL CSR Department", "CSR Partnership Inquiry: Child Education, Nutrition & Hygiene (NayePankh)",
     "SECL's impactful CSR work in community health, education, and nutrition motivates us to share NayePankh Foundation's grassroots programmes."),
    ("NPF-507", "Afcons Infrastructure BRSR/CSR", "Afcons Infrastructure Limited (Shapoorji Pallonji)", "Sustainability & BRSR Desk", "India (Mumbai, Maharashtra)",
     "brsr@afcons.com", "", "https://www.afcons.com/", "Listed infra giant executing active Schedule VII CSR programmes across health, education, and women's welfare.", 93,
     "https://www.afcons.com/", "Afcons Sustainability & CSR Team", "CSR Collaboration: Education, Food Relief & Women's Hygiene (Kanpur, UP)",
     "Afcons Infrastructure's strong ESG and community development focus aligns with our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-508", "Aditya Birla Capital Foundation", "Aditya Birla Capital Foundation (ABCF)", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "abc.secretarial@adityabirlacapital.com", "", "https://www.adityabirlacapital.com/", "Major Aditya Birla financial services arm driving CSR via ABCF across health, education, and women's empowerment.", 94,
     "https://www.adityabirlacapital.com/", "Aditya Birla Capital CSR / Secretarial Team", "Attention: ABCF CSR Team — Child Education, Nutrition & Hygiene (Kanpur, UP)",
     "Aditya Birla Capital Foundation's dedication to education, health, and women's welfare closely matches our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-509", "Orkla India (MTR Foods) Team", "Orkla India / MTR Foods", "Corporate Relations Desk", "India (Bengaluru, Karnataka)",
     "contactus@orklaindia.com", "", "https://www.orklaindia.com/", "Major food conglomerate (MTR & Eastern brands) supporting community nutrition and education CSR.", 89,
     "https://www.orklaindia.com/", "Orkla India / MTR Foods CSR Team", "Attention: CSR Team — Food Relief, Child Education & Hygiene (Kanpur, UP)",
     "Given Orkla India / MTR Foods' leadership in nutrition and community care, we would be delighted to introduce our Food For All and child education drives in Kanpur, UP."),
    ("NPF-510", "Parle Agro CSR / PJCF", "Parle Agro Pvt Ltd (PJCF)", "Corporate Communications Desk", "India (Mumbai, Maharashtra)",
     "info@parleagro.com", "", "https://www.parleagro.com/", "Major Indian beverage/food leader running philanthropy via Prakash Jayantilal Chauhan Foundation (PJCF).", 91,
     "https://www.parleagro.com/", "Parle Agro / PJCF Team", "Attention: PJCF & CSR Team — Nutrition, Education & Women's Hygiene (UP)",
     "Parle Agro and the Prakash Jayantilal Chauhan Foundation's commitment to community impact aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-511", "Balaji Wafers CSR Team", "Balaji Wafers Private Limited", "Official Corporate Desk", "India (Rajkot, Gujarat)",
     "contact@balajiwafers.com", "", "https://www.balajiwafers.com/", "Fast-growing Indian snacks leader with substantial regional INR CSR programmes in education and health.", 87,
     "https://www.balajiwafers.com/", "Balaji Wafers Corporate / CSR Team", "CSR Inquiry: Food Relief, Child Education & Women's Hygiene (NayePankh)",
     "We admire Balaji Wafers' remarkable Indian growth story and community spirit, and would love to share our grassroots programmes serving families in Kanpur, UP."),
    ("NPF-512", "Mr. Ravindra Dhupkar", "Volvo Group India Pvt Ltd", "Head – Legal, CS & Chief Compliance Officer", "India (Bengaluru, Karnataka)",
     "ravindra.dhupkar@volvo.com", "", "https://www.volvogroup.com/", "Board-governed Volvo Group India CSR committee funding education, health, and community development.", 90,
     "https://www.volvogroup.com/", "Mr. Ravindra Dhupkar", "Attention: Volvo Group India CSR — Child Education, Nutrition & Hygiene (UP)",
     "Could you kindly route this brief introduction to the Volvo Group India CSR Committee? Our Kanpur, UP programmes align directly with education and community welfare priorities."),
    ("NPF-513", "Force Motors Compliance/CSR", "Force Motors Limited", "Compliance Officer / CSR Routing", "India (Pune, Maharashtra)",
     "compliance-officer@forcemotors.com", "", "https://www.forcemotors.com/", "Leading Indian automotive manufacturer running CSR programmes in education, health, and rural welfare.", 87,
     "https://www.forcemotors.com/", "Force Motors CSR / Compliance Team", "Attention: Force Motors CSR — Education, Nutrition & Women's Hygiene (UP)",
     "We would be grateful if this note could be shared with Force Motors' CSR team to explore supporting grassroots child education and hygiene work in Kanpur, UP."),
    ("NPF-514", "Trent Limited (Tata Group)", "Trent Limited (Westside / Zudio)", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "investor.relations@trent-tata.com", "", "https://trentlimited.com/", "Flagship Tata retail powerhouse with rapidly expanding INR CSR budgets in education and women's welfare.", 92,
     "https://trentlimited.com/", "Trent Limited CSR / Corporate Team", "Attention: Trent Limited CSR — Child Education, Food Relief & Hygiene (UP)",
     "Inspired by the Tata ethos of community stewardship, we would be grateful to connect with Trent's CSR team regarding our grassroots work in Kanpur, Uttar Pradesh."),
]

# Batch 27 (NPF-515 to NPF-534): Tech, Pharma, Renewables, Infra, Regional UP & Media (India INR)
BATCH_27 = [
    ("NPF-515", "Dhampur Sugar Mills (UP)", "Dhampur Sugar Mills Limited", "Corporate / Unit Office", "India (Dhampur, Bijnor, UP)",
     "raj.uhoffice@dhampursugar.com", "", "https://www.dhampursugar.com/", "Major Uttar Pradesh agro-industrial leader with dedicated UP community CSR programmes.", 89,
     "https://www.dhampursugar.com/", "Dhampur Sugar Mills CSR Team", "Uttar Pradesh CSR Partnership: Child Education, Nutrition & Hygiene (Kanpur)",
     "As a respected Uttar Pradesh industrial leader, Dhampur Sugar's community spirit inspires us to share our active grassroots work serving underserved communities in Kanpur, UP."),
    ("NPF-516", "PhonePe Compliance / CSR", "PhonePe Limited", "Compliance & Corporate Routing", "India (Bengaluru, Karnataka)",
     "compliance.officer@phonepe.com", "", "https://www.phonepe.com/", "India's leading fintech giant expanding CSR and community impact investments across India.", 88,
     "https://www.phonepe.com/", "PhonePe Corporate / CSR Team", "Attention: PhonePe CSR Team — Child Education, Food Relief & Hygiene (UP)",
     "As PhonePe shapes digital inclusion across India, we would welcome routing this brief introduction to your CSR team regarding our active Kanpur, UP drives."),
    ("NPF-517", "Meesho Corporate / CSR", "Meesho Limited", "Company Secretary / CSR Routing", "India (Bengaluru, Karnataka)",
     "cs@meesho.com", "", "https://www.meesho.com/", "High-growth Indian e-commerce platform serving Tier 2/3 India with strong women entrepreneur focus.", 87,
     "https://www.meesho.com/", "Meesho Corporate / CSR Team", "Attention: Meesho CSR Team — Women's Health, Child Education & Food Relief (UP)",
     "Meesho's remarkable reach into Tier 2/3 towns and women's empowerment resonates warmly with our menstrual hygiene, education, and food-relief drives in Kanpur, UP."),
    ("NPF-518", "Razorpay Corporate Desk", "Razorpay Software Pvt Ltd", "Corporate Contact Desk", "India (Bengaluru, Karnataka)",
     "contact@razorpay.com", "", "https://razorpay.com/", "Leading Indian fintech powering giving platforms and expanding corporate social impact efforts.", 86,
     "https://razorpay.com/", "Razorpay Impact / CSR Team", "Social Impact Inquiry — NayePankh Foundation (Kanpur, Uttar Pradesh)",
     "We are reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-519", "boAt (Imagine Marketing) CSR", "Imagine Marketing Limited (boAt)", "Corporate Desk", "India (Mumbai / Gurugram)",
     "info@imaginemarketingindia.com", "", "https://www.boat-lifestyle.com/", "India's leading consumer electronics brand with growing youth and community impact initiatives.", 84,
     "https://www.imaginemarketingindia.com/", "boAt / Imagine Marketing Team", "Attention: CSR Team — Youth Education, Nutrition & Hygiene (Kanpur, UP)",
     "We admire boAt's strong connection with India's youth and would love to introduce our child education, food-relief, and women's hygiene drives in Kanpur, UP."),
    ("NPF-520", "Theobroma Foods CSR", "Theobroma Foods Private Limited", "Legal / CSR Routing", "India (Mumbai, Maharashtra)",
     "legal@theobroma.in", "", "https://theobroma.in/", "PAN-India bakery & foods chain expanding rapidly across metros with mandatory Schedule VII CSR.", 83,
     "https://theobroma.in/", "Theobroma Foods CSR Team", "Attention: Theobroma CSR — Food Relief, Child Education & Hygiene (UP)",
     "Given Theobroma's deep roots in food and hospitality, we would be grateful to route this introduction about our Food For All and child education drives to your CSR team."),
    ("NPF-521", "AstraZeneca India Team", "AstraZeneca India Pvt Ltd", "Corporate Affairs Desk", "India (Chennai / Bengaluru)",
     "info.azchennai@astrazeneca.com", "", "https://www.astrazeneca.in/", "Global healthcare leader with strong India CSR focus on adolescent health, hygiene, and community care.", 90,
     "https://www.astrazeneca.in/", "AstraZeneca India CSR Team", "Attention: AstraZeneca India CSR — Women's Health, Hygiene & Nutrition (UP)",
     "AstraZeneca's leadership in preventive health and youth well-being aligns directly with our menstrual hygiene, nutrition, and education drives in Kanpur, UP."),
    ("NPF-522", "Sri Krishna Pharmaceuticals", "Sri Krishna Pharmaceuticals Ltd", "Corporate Management Desk", "India (Hyderabad, Telangana)",
     "skg@srikrishnapharma.com", "", "https://www.srikrishnapharma.com/", "Established Hyderabad pharma manufacturer executing community health and education CSR.", 83,
     "https://www.srikrishnapharma.com/", "Sri Krishna Pharmaceuticals Team", "CSR Inquiry: Community Health, Nutrition & Child Education (Kanpur, UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's health drives in Kanpur, Uttar Pradesh."),
    ("NPF-523", "Samrat Pharmachem Team", "Samrat Pharmachem Limited", "Official Corporate Desk", "India (Mumbai, Maharashtra)",
     "contact@samratpharmachem.in", "", "https://www.samratpharmachem.com/", "Listed Indian pharma-chemical company supporting community welfare and healthcare initiatives.", 81,
     "https://www.samratpharmachem.in/", "Samrat Pharmachem Team", "CSR Inquiry: Nutrition, Education & Women's Hygiene (NayePankh Foundation)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-524", "Waaree Energies (Foundation)", "Waaree Energies Limited (Waaree Foundation)", "Corporate / Foundation Routing", "India (Mumbai, Maharashtra)",
     "waaree@waaree.com", "", "https://www.waaree.com/", "India's largest solar module manufacturer driving social impact via Waaree Foundation.", 90,
     "https://www.waaree.com/", "Waaree Foundation & CSR Team", "Attention: Waaree Foundation — Child Education, Nutrition & Hygiene (UP)",
     "Waaree's inspiring sustainability leadership and community programmes through Waaree Foundation motivate us to introduce our active drives in Kanpur, UP."),
    ("NPF-525", "Mr. Seshagiri Rao (Greenko)", "Greenko Group", "CSR / Regulatory Contact", "India (Hyderabad, Telangana)",
     "seshagirirao.n@greenkogroup.com", "", "https://www.greenkogroup.com/", "India's leading renewable energy platform deploying sizeable INR CSR budgets across communities.", 88,
     "https://www.greenkogroup.com/", "Mr. Seshagiri Rao (Greenko CSR)", "Attention: Greenko CSR — Education, Nutrition & Women's Hygiene (Kanpur, UP)",
     "Could you kindly share this brief introduction with Greenko's CSR programme team? Our Kanpur, UP work serves children and women across nutrition, education, and hygiene."),
    ("NPF-526", "Prince Pipes & Fittings", "Prince Pipes and Fittings Limited", "Corporate / CSR Desk", "India (Mumbai, Maharashtra)",
     "info@princepipes.com", "", "https://www.princepipes.com/", "Leading Indian piping manufacturer executing board-approved CSR in water, sanitation, and education.", 86,
     "https://www.princepipes.com/", "Prince Pipes CSR Team", "Attention: Prince Pipes CSR — Hygiene, Child Education & Food Relief (UP)",
     "Prince Pipes' commitment to sanitation and community well-being strongly aligns with our menstrual hygiene, nutrition, and education drives in Kanpur, UP."),
    ("NPF-527", "Orient Cables CSR Desk", "Orient Cables (India) Pvt Ltd", "Corporate Contact Desk", "India (New Delhi / Rajasthan)",
     "info@orientcables.in", "", "https://www.orientcables.in/", "Indian cables & telecom manufacturer inviting aligned sustainability and CSR proposals.", 83,
     "https://www.orientcables.in/", "Orient Cables CSR Team", "CSR Collaboration Inquiry: Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-528", "PG Electroplast Limited", "PG Electroplast Limited", "Investor Relations / CSR Routing", "India (Greater Noida, UP)",
     "investors@pgel.in", "", "https://www.pgel.in/", "Fast-growing UP-headquartered electronics manufacturer with expanding CSR commitments.", 87,
     "https://www.pgel.in/", "PG Electroplast CSR Team", "Uttar Pradesh CSR Inquiry: Child Education, Food Relief & Hygiene (Kanpur)",
     "With PG Electroplast headquartered in Uttar Pradesh, we would be delighted to introduce our active grassroots drives serving families in Kanpur, UP."),
    ("NPF-529", "Ashoka Buildcon Limited", "Ashoka Buildcon Limited", "Investor Relations / CSR Routing", "India (Nashik, Maharashtra)",
     "investor@ashokabuildcon.com", "", "https://www.ashokabuildcon.com/", "Major Indian highway/infra builder with active CSR initiatives in education, health, and rural upliftment.", 85,
     "https://www.ashokabuildcon.com/", "Ashoka Buildcon CSR Team", "Attention: Ashoka Buildcon CSR — Education, Nutrition & Hygiene (Kanpur, UP)",
     "I am writing to share a brief introduction to NayePankh Foundation's active grassroots education, food-relief, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-530", "GR Infraprojects Limited", "G R Infraprojects Limited", "Secretarial / CSR Routing", "India (Udaipur / Gurugram)",
     "sec@grinfra.com", "", "https://www.grinfra.com/", "Large-cap infra company executing substantial Schedule VII CSR across North India.", 86,
     "https://www.grinfra.com/", "GR Infraprojects CSR Team", "Attention: GR Infraprojects CSR — Child Education, Nutrition & Hygiene (UP)",
     "Given GR Infraprojects' strong North India presence and CSR footprint, we would welcome routing this introduction to your CSR committee for Kanpur, UP collaboration."),
    ("NPF-531", "Dilip Buildcon Limited", "Dilip Buildcon Limited", "Corporate / CSR Routing", "India (Bhopal, Madhya Pradesh)",
     "dbm@dilipbuildcon.co.in", "", "https://www.dilipbuildcon.com/", "Major EPC infrastructure firm executing community education, health, and welfare CSR.", 84,
     "https://www.dilipbuildcon.com/", "Dilip Buildcon CSR Team", "Attention: Dilip Buildcon CSR — Food Relief, Education & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, Uttar Pradesh."),
    ("NPF-532", "Hindustan Construction Co", "Hindustan Construction Company (HCC)", "Corporate / CSR Desk", "India (Mumbai, Maharashtra)",
     "hcc@hccindia.com", "", "https://www.hccindia.com/", "Iconic Indian infra group with long-standing community health, education, and disaster-relief CSR.", 85,
     "https://www.hccindia.com/", "HCC CSR & Corporate Team", "Attention: HCC CSR Team — Education, Food Relief & Women's Hygiene (UP)",
     "HCC's historic legacy in nation-building and community welfare inspires us to introduce our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-533", "D.B. Corp Ltd (Dainik Bhaskar)", "D.B. Corp Limited (Dainik Bhaskar Group)", "Company Secretary / CSR Routing", "India (Bhopal / Mumbai)",
     "dbcs@dbcorp.in", "", "https://www.dbcorpltd.com/", "Major Hindi media powerhouse leading large-scale social and community welfare campaigns.", 88,
     "https://www.dbcorpltd.com/", "D.B. Corp CSR & Corporate Team", "Attention: Dainik Bhaskar Group CSR — Child Education, Nutrition & Hygiene (UP)",
     "Dainik Bhaskar's powerful commitment to grassroots social change inspires us to share our food-relief, child education, and women's hygiene work in Kanpur, UP."),
    ("NPF-534", "Network18 Media & Investments", "Network18 Media & Investments Limited", "Investor Relations / CSR Routing", "India (Mumbai / Noida, UP)",
     "investors.n18@nw18.com", "", "https://www.nw18.com/", "Major media network with Noida/UP operations driving public awareness and community CSR.", 85,
     "https://www.nw18.com/", "Network18 CSR / Corporate Team", "Attention: Network18 CSR Team — Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, Uttar Pradesh."),
]

def build_batch(batch_num, items):
    existing_rows = list(csv.DictReader(open(MASTER_CSV, encoding="utf-8-sig")))
    existing_emails = {r["Email"].strip().lower() for r in existing_rows}
    existing_ids = {r["ID"].strip() for r in existing_rows}
    out_rows = []
    md_lines = [f"# Batch {batch_num} Email Drafts — Phase 2 (India INR High-CSR)\n"]
    drafts_meta = []

    for item in items:
        pid, name, company, pos, country, email, linkedin, website, evidence, score, sources, greeting, subject, hook = item
        em_l = email.strip().lower()
        assert pid not in existing_ids, f"Duplicate ID: {pid}"
        assert em_l not in existing_emails, f"Duplicate email: {email}"
        assert not any(b in company.lower() for b in DEC18_BLOCK), f"Dec 18 blocked: {company}"
        existing_emails.add(em_l)
        existing_ids.add(pid)
        body = make_email(greeting, hook)
        priority = score_priority(score)
        row = {
            "ID": pid,
            "Name": name,
            "Company": company,
            "Position": pos,
            "Country": country,
            "Email": email,
            "LinkedIn": linkedin,
            "Website": website,
            "Charity Evidence": evidence,
            "Lead Score": str(score),
            "Priority": priority,
            "Research Sources": sources,
            "Email Draft": f"Subject: {subject}\n\n{body}",
            "Contact Status": "Draft Ready",
            "Date Contacted": "",
            "Follow-up Date": "2027-01-05",
            "Response": "Pending Send",
            "Donation Status": "Pending",
        }
        out_rows.append(row)
        drafts_meta.append({
            "id": pid,
            "company": company,
            "to": email,
            "subject": subject,
            "body": body,
            "priority": priority,
            "score": score,
        })
        md_lines.append(f"## {pid} — {company} ({score} | {priority})\n- **To:** `{email}`\n- **Subject:** {subject}\n\n{body}\n\n---\n")

    out_csv = PHASE2_DIR / f"batch_{batch_num}_prospects.csv"
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        w.writerows(out_rows)

    out_md = DRAFTS_DIR / f"batch_{batch_num}_email_drafts.md"
    out_md.write_text("\n".join(md_lines), encoding="utf-8")

    # Append to master CSV
    with open(MASTER_CSV, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writerows(out_rows)

    out_json = JSON_DIR / f"gmail_drafts_map_b{batch_num}.json"
    out_json.write_text(json.dumps(drafts_meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Built Batch {batch_num}: {len(out_rows)} unique verified rows -> {out_csv.name}")

if __name__ == "__main__":
    build_batch(26, BATCH_26)
    build_batch(27, BATCH_27)
    print("DONE! Both Batch 26 (NPF-495..514) and Batch 27 (NPF-515..534) built cleanly in d:\\donner\\batches_phase2\\")
