import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MASTER_CSV = BASE_DIR / "nayepankh_donor_pipeline.csv"
PHASE2_DIR = BASE_DIR / "batches_phase2"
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

# Batch 30 (NPF-575 to NPF-594): Specialty Chemicals, Building Materials, Pharma & Engineering (India INR)
BATCH_30 = [
    ("NPF-575", "RR Kabel CSR Team", "RR Kabel Limited", "Company Secretary / CSR Routing", "India (Mumbai / Vadodara)",
     "investorrelations.rrkl@rrglobal.com", "", "https://www.rrkabel.com/", "Leading listed wires & cables manufacturer deploying Schedule VII INR CSR in education and community welfare.", 88,
     "https://www.rrkabel.com/", "RR Kabel CSR Team", "Attention: RR Kabel CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-576", "Dollar Industries CSR", "Dollar Industries Limited", "Company Secretary / CSR Routing", "India (Kolkata, West Bengal)",
     "investors@dollarglobal.in", "", "https://dollarglobal.in/", "Established listed apparel brand executing INR CSR in education, health, and community development.", 86,
     "https://dollarglobal.in/", "Dollar Industries CSR Team", "Attention: Dollar Industries CSR — Child Education, Nutrition & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Dollar Industries' CSR team regarding our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-577", "Atul Ltd CSR Team", "Atul Ltd", "Secretarial / CSR Routing", "India (Valsad / Ahmedabad, Gujarat)",
     "sec@atul.co.in", "", "https://www.atul.co.in/", "Major Indian chemical conglomerate running structured CSR in education, health, and women's empowerment.", 90,
     "https://www.atul.co.in/", "Atul Ltd CSR Team", "Attention: Atul Ltd CSR Team — Education, Food Relief & Women's Hygiene (UP)",
     "Atul Ltd's longstanding commitment to community upliftment and education closely mirrors our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-578", "SRF Foundation / CSR", "SRF Limited", "Company Secretary / CSR Routing", "India (Gurugram, Haryana)",
     "cs@srf.com", "", "https://www.srf.com/", "Large-cap diversified chemicals leader operating SRF Foundation focused on school education and community welfare.", 92,
     "https://www.srf.com/", "SRF CSR & Foundation Team", "Attention: SRF CSR Team — Child Education, Nutrition & Women's Hygiene (UP)",
     "SRF's deep commitment to transforming education and community well-being strongly resonates with our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-579", "Galaxy Surfactants CSR", "Galaxy Surfactants Limited", "Investor Services / CSR Routing", "India (Navi Mumbai, Maharashtra)",
     "investorservices@galaxysurfactants.com", "", "https://galaxysurfactants.com/", "Leading specialty care chemicals firm investing Schedule VII CSR in education, nutrition, and women's health.", 88,
     "https://galaxysurfactants.com/", "Galaxy Surfactants CSR Team", "Attention: Galaxy Surfactants CSR — Education, Food Relief & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-580", "Rossari Biotech CSR", "Rossari Biotech Limited", "Compliance Officer / CSR Routing", "India (Mumbai, Maharashtra)",
     "cs@rossari.com", "", "https://www.rossari.com/", "Listed specialty chemicals leader funding community healthcare, education, and hygiene initiatives.", 86,
     "https://www.rossari.com/", "Rossari Biotech CSR Team", "Attention: Rossari Biotech CSR — Women's Hygiene, Nutrition & Education (UP)",
     "Could you kindly share this brief introduction with Rossari Biotech's CSR committee regarding our active grassroots drives in Kanpur, Uttar Pradesh?"),
    ("NPF-581", "Aether Industries CSR", "Aether Industries Limited", "Company Secretary / CSR Routing", "India (Surat, Gujarat)",
     "compliance@aether.co.in", "", "https://aether.co.in/", "Fast-growing listed specialty chemical manufacturer deploying INR CSR in education and healthcare.", 86,
     "https://aether.co.in/", "Aether Industries CSR Team", "Attention: Aether Industries CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, Uttar Pradesh."),
    ("NPF-582", "Anupam Rasayan CSR", "Anupam Rasayan India Limited", "Corporate Office / CSR Routing", "India (Surat, Gujarat)",
     "office@anupamrasayan.com", "", "https://www.anupamrasayan.com/", "Major custom synthesis & specialty chemical company executing Schedule VII CSR programmes.", 86,
     "https://www.anupamrasayan.com/", "Anupam Rasayan CSR Team", "Attention: Anupam Rasayan CSR — Child Education, Food Relief & Hygiene (UP)",
     "We would welcome routing this brief introduction to Anupam Rasayan's CSR team regarding our active community drives in Kanpur, Uttar Pradesh."),
    ("NPF-583", "Tatva Chintan CSR", "Tatva Chintan Pharma Chem Limited", "Company Secretary / CSR Routing", "India (Vadodara, Gujarat)",
     "cs@tatvachintan.com", "", "https://www.tatvachintan.com/", "Listed specialty chemical firm supporting community education, nutrition, and healthcare CSR.", 85,
     "https://www.tatvachintan.com/", "Tatva Chintan CSR Team", "Attention: Tatva Chintan CSR — Education, Nutrition & Women's Hygiene (UP)",
     "I am reaching out to share NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-584", "Laxmi Organic CSR", "Laxmi Organic Industries Limited", "Investor/Secretarial CSR Routing", "India (Mumbai, Maharashtra)",
     "investors@laxmi.com", "", "https://www.laxmi.com/", "Leading acetyl & specialty intermediates manufacturer executing structured INR CSR in education and health.", 87,
     "https://www.laxmi.com/", "Laxmi Organic CSR Team", "Attention: Laxmi Organic CSR — Child Education, Food Relief & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-585", "Archean Chemical CSR", "Archean Chemical Industries Limited", "Secretarial / CSR Routing", "India (Chennai, Tamil Nadu)",
     "secretarial@archeanchemicals.com", "", "https://www.archeanchemicals.com/", "Leading marine chemical exporter deploying Schedule VII CSR in community education and welfare.", 86,
     "https://www.archeanchemicals.com/", "Archean Chemical CSR Team", "Attention: Archean Chemical CSR — Child Education, Nutrition & Hygiene (UP)",
     "Could you kindly share this brief introduction with Archean Chemical's CSR team regarding our active grassroots drives in Kanpur, Uttar Pradesh?"),
    ("NPF-586", "Maharashtra Seamless CSR", "Maharashtra Seamless Limited", "Secretarial / CSR Routing", "India (Gurugram, Haryana)",
     "secretarial@mahaseam.com", "", "https://www.jindal.com/", "Leading seamless pipe manufacturer in NCR executing INR CSR in education, health, and nutrition.", 87,
     "https://www.jindal.com/msl/investor-support.html", "Maharashtra Seamless CSR Team", "Attention: Maharashtra Seamless CSR — Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-587", "Kalyani Steels CSR", "Kalyani Steels Limited", "Secretarial / CSR Routing", "India (Pune, Maharashtra)",
     "investor@kalyanisteels.com", "", "https://www.kalyanisteels.com/", "Kalyani Group alloy steel leader with consistent Schedule VII CSR in education and community health.", 87,
     "https://www.kalyanisteels.com/", "Kalyani Steels CSR Team", "Attention: Kalyani Steels CSR — Child Education, Food Relief & Hygiene (UP)",
     "Inspired by Kalyani Group's strong community focus, we would be grateful to share our active grassroots drives in Kanpur, UP with your CSR team."),
    ("NPF-588", "Techno Electric CSR", "Techno Electric & Engineering Company Ltd", "Investor Desk / CSR Routing", "India (Kolkata, West Bengal)",
     "desk.investors@techno.co.in", "", "https://www.techno.co.in/", "Leading power infrastructure & data centre EPC firm executing INR CSR in education and healthcare.", 88,
     "https://www.techno.co.in/", "Techno Electric CSR Team", "Attention: Techno Electric CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-589", "Elin Electronics CSR", "Elin Electronics Limited", "Company Secretary / CSR Routing", "India (New Delhi / Ghaziabad, UP)",
     "cs@elinindia.com", "", "https://www.elinindia.com/", "EMS manufacturer with Ghaziabad (Uttar Pradesh) operations supporting local education and welfare CSR.", 88,
     "https://www.elinindia.com/", "Elin Electronics CSR Team", "Uttar Pradesh CSR Inquiry: Child Education, Nutrition & Hygiene (Kanpur)",
     "With Elin Electronics operating manufacturing facilities in Uttar Pradesh, we would welcome routing this brief introduction to your CSR team."),
    ("NPF-590", "Cello World CSR", "Cello World Limited", "Compliance / CSR Routing", "India (Mumbai, Maharashtra)",
     "grievance@celloworld.com", "", "https://corporate.celloworld.com/", "Leading Indian consumerware & stationery brand with natural synergy for child education and nutrition CSR.", 89,
     "https://corporate.celloworld.com/", "Cello World CSR Team", "Attention: Cello World CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "Given Cello's iconic presence in student stationery and households across India, our learning-kit, warm-meal, and hygiene drives in Kanpur, UP offer a natural alignment."),
    ("NPF-591", "Borosil Limited CSR", "Borosil Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "bl.secretarial@borosil.com", "", "https://www.borosil.com/", "Renowned consumer & scientific glassware brand deploying Schedule VII CSR in education and community health.", 88,
     "https://www.borosil.com/", "Borosil CSR Team", "Attention: Borosil CSR Team — Child Education, Food Relief & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-592", "Carysil Limited CSR", "Carysil Limited", "Investor/Secretarial CSR Routing", "India (Bhavnagar, Gujarat)",
     "investors@carysil.com", "", "https://carysil.com/", "Leading kitchen sink & appliance manufacturer executing INR CSR in education, sanitation, and health.", 85,
     "https://carysil.com/", "Carysil CSR Team", "Attention: Carysil CSR Team — Hygiene, Child Education & Food Relief (UP)",
     "Could you kindly share this brief introduction with Carysil's CSR committee regarding our active grassroots drives in Kanpur, Uttar Pradesh?"),
    ("NPF-593", "Greenlam Industries CSR", "Greenlam Industries Limited", "Investor/Secretarial CSR Routing", "India (New Delhi, NCR)",
     "investor.relations@greenlam.com", "", "https://www.greenlamindustries.com/", "Global surfacing leader executing Schedule VII CSR in child education, skill building, and community health.", 87,
     "https://www.greenlamindustries.com/", "Greenlam Industries CSR Team", "Attention: Greenlam CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-594", "Stylam Industries CSR", "Stylam Industries Limited", "Company Secretary / CSR Routing", "India (Chandigarh / Panchkula)",
     "cs@stylam.com", "", "https://stylam.com/", "Listed laminate manufacturer deploying INR CSR in community education, nutrition, and healthcare.", 85,
     "https://stylam.com/", "Stylam Industries CSR Team", "Attention: Stylam CSR Team — Child Education, Food Relief & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Stylam Industries' CSR team regarding our active community work in Kanpur, Uttar Pradesh."),
]

# Batch 31 (NPF-595 to NPF-614): Agrochemicals, Pharma, Consumer Foods & Auto/Industrial (India INR)
BATCH_31 = [
    ("NPF-595", "Elecon Engineering CSR", "Elecon Engineering Company Limited", "Investor/Secretarial CSR Routing", "India (Vallabh Vidyanagar, Gujarat)",
     "investor.relations@elecon.com", "", "https://www.elecon.com/", "Industrial gear & material handling leader running community education and health CSR programmes.", 87,
     "https://www.elecon.com/", "Elecon Engineering CSR Team", "Attention: Elecon CSR Team — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-596", "FDC Limited CSR", "FDC Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "investors@fdcindia.com", "", "https://www.fdcindia.com/", "Established Indian pharma company (Electral/Enerzal) with strong health, nutrition, and community CSR.", 88,
     "https://www.fdcindia.com/", "FDC Limited CSR Team", "Attention: FDC CSR Team — Nutrition, Women's Health & Child Education (UP)",
     "Given FDC's leadership in public health and nutrition, our Food For All, menstrual hygiene, and child education drives in Kanpur, UP align warmly."),
    ("NPF-597", "Marksans Pharma CSR", "Marksans Pharma Limited", "Company Secretary / CSR Routing", "India (Mumbai, Maharashtra)",
     "companysecretary@marksanspharma.com", "", "https://www.marksanspharma.com/", "Global pharmaceutical formulation manufacturer executing Schedule VII CSR in healthcare and education.", 86,
     "https://www.marksanspharma.com/", "Marksans Pharma CSR Team", "Attention: Marksans Pharma CSR — Women's Health, Nutrition & Education (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-598", "Rallis India CSR", "Rallis India Limited (Tata Enterprise)", "Investor/Secretarial CSR Routing", "India (Mumbai, Maharashtra)",
     "investor_relations@rallis.com", "", "https://www.rallis.com/", "Tata Group agri-inputs leader executing structured rural education, nutrition, and women's welfare CSR.", 91,
     "https://www.rallis.com/", "Rallis India CSR Team", "Attention: Rallis India CSR — Child Education, Nutrition & Hygiene (Kanpur, UP)",
     "Inspired by the Tata Group's legacy of grassroots community upliftment, we would welcome sharing our active Kanpur, UP drives with your CSR team."),
    ("NPF-599", "Bayer CropScience CSR", "Bayer CropScience Limited", "Investor/Secretarial CSR Routing", "India (Thane, Maharashtra)",
     "ir_bcsl@bayer.com", "", "https://www.bayer.in/", "Leading agri-science MNC executing 'Health for All, Hunger for None' aligned CSR in India.", 91,
     "https://www.bayer.in/", "Bayer CropScience CSR Team", "Hunger Relief, Child Education & Women's Health Collaboration — Kanpur, UP",
     "Bayer's mission of 'Health for All, Hunger for None' deeply resonates with our Food For All, women's hygiene, and child education drives in Kanpur, UP."),
    ("NPF-600", "Coromandel International CSR", "Coromandel International Limited (Murugappa Group)", "Secretarial / CSR Routing", "India (Secunderabad, Telangana)",
     "Investorsgrievance@coromandel.murugappa.com", "", "https://www.coromandel.biz/", "Murugappa Group agri-solutions giant running extensive education, health, and community CSR.", 90,
     "https://www.coromandel.biz/", "Coromandel International CSR Team", "Attention: Coromandel CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "Coromandel's strong commitment to rural and community development closely aligns with our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-601", "Cupid Limited CSR", "Cupid Limited", "Corporate Info / CSR Routing", "India (Nashik, Maharashtra)",
     "info@cupidlimited.com", "", "https://www.cupidlimited.com/", "Leading healthcare & women's hygiene manufacturer (menstrual cups, wellness) with active CSR Committee.", 90,
     "https://www.cupidlimited.com/", "Cupid Limited CSR Committee", "Attention: Cupid Limited CSR — Women's Hygiene, Nutrition & Child Education (UP)",
     "Given Cupid Limited's leadership in women's health and personal hygiene, our menstrual hygiene awareness, warm-meal, and child education drives in Kanpur, UP offer a natural alignment."),
    ("NPF-602", "Just Dial Limited CSR", "Just Dial Limited", "Investor/Secretarial CSR Routing", "India (Mumbai, Maharashtra)",
     "investors@justdial.com", "", "https://www.justdial.com/", "Listed Indian local search & digital platform executing Schedule VII CSR in education and welfare.", 87,
     "https://www.justdial.com/", "Just Dial CSR Team", "Attention: Just Dial CSR — Child Education, Food Relief & Women's Hygiene (UP)",
     "Could you kindly share this brief introduction with Just Dial's CSR committee regarding our active grassroots drives in Kanpur, Uttar Pradesh?"),
    ("NPF-603", "Banco Products CSR", "Banco Products (India) Limited", "Secretarial / CSR Routing", "India (Vadodara, Gujarat)",
     "investor@bancoindia.com", "", "https://bancoindia.com/", "Leading automotive cooling & sealing manufacturer executing INR CSR in education and healthcare.", 85,
     "https://bancoindia.com/", "Banco Products CSR Team", "Attention: Banco Products CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-604", "Subros Limited CSR", "Subros Limited", "Company Secretary / CSR Routing", "India (New Delhi / Noida, UP)",
     "rakesh.arora@subros.com", "", "https://www.subros.com/", "India's leading auto thermal systems manufacturer with Noida (UP) operations and active UP CSR.", 89,
     "https://www.subros.com/", "Subros Limited CSR Team", "Uttar Pradesh CSR Inquiry: Child Education, Nutrition & Hygiene (Kanpur)",
     "With Subros's strong manufacturing footprint in Uttar Pradesh, we would be grateful to introduce our active grassroots drives in Kanpur, UP."),
    ("NPF-605", "Sandhar Technologies CSR", "Sandhar Technologies Limited", "Corporate / CSR Routing", "India (Gurugram, Haryana)",
     "enquiries@sandhar.in", "", "https://sandhargroup.com/", "Listed auto components leader running skill development, education, and community welfare CSR.", 86,
     "https://sandhargroup.com/", "Sandhar Technologies CSR Team", "Attention: Sandhar CSR Team — Child Education, Food Relief & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-606", "Sirca Paints India CSR", "Sirca Paints India Limited", "Company Secretary / CSR Routing", "India (New Delhi, NCR)",
     "cs@sircapaints.com", "", "https://www.sircapaints.com/", "Listed wood coatings & paints company executing Schedule VII CSR in education and community health.", 84,
     "https://www.sircapaints.com/", "Sirca Paints CSR Team", "Attention: Sirca Paints CSR — Child Education, Nutrition & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Sirca Paints' CSR team regarding our active community work in Kanpur, Uttar Pradesh."),
    ("NPF-607", "Himadri Speciality Chemical CSR", "Himadri Speciality Chemical Ltd", "Corporate Info / CSR Routing", "India (Kolkata, West Bengal)",
     "info@himadri.com", "", "https://www.himadri.com/", "Large-cap specialty chemical & battery materials leader with active INR CSR in education and health.", 89,
     "https://www.himadri.com/", "Himadri Speciality CSR Team", "Attention: Himadri CSR Team — Child Education, Food Relief & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-608", "PCBL Chemical CSR", "PCBL Chemical Limited (RP-Sanjiv Goenka Group)", "Company Secretary / CSR Routing", "India (Kolkata, West Bengal)",
     "pcbl.investor@rpsg.in", "", "https://www.pcblltd.com/", "RPSG Group carbon black & specialty chemicals leader deploying INR CSR in education and healthcare.", 89,
     "https://www.pcblltd.com/", "PCBL Chemical CSR Team", "Attention: PCBL Chemical CSR — Child Education, Nutrition & Hygiene (UP)",
     "Inspired by the RPSG Group's commitment to community development, we would welcome routing this brief note to PCBL's CSR team."),
    ("NPF-609", "Trident Limited CSR", "Trident Limited", "Investor/Secretarial CSR Routing", "India (Barnala / Ludhiana, Punjab)",
     "investor@tridentindia.com", "", "https://www.tridentindia.com/", "Major home textiles & paper manufacturer running extensive women's empowerment, health, and education CSR.", 90,
     "https://www.tridentindia.com/", "Trident Limited CSR Team", "Attention: Trident CSR Team — Women's Hygiene, Child Education & Nutrition (UP)",
     "Trident's strong commitment to women's welfare and education in North India closely mirrors our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-610", "Rain Industries CSR", "Rain Industries Limited", "Secretarial / CSR Routing", "India (Hyderabad, Telangana)",
     "secretarial@rain-industries.com", "", "https://www.rain-industries.com/", "Global industrial materials company executing Schedule VII INR CSR in healthcare, nutrition, and education.", 86,
     "https://www.rain-industries.com/", "Rain Industries CSR Team", "Attention: Rain Industries CSR — Child Education, Food Relief & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-611", "Restaurant Brands Asia CSR", "Restaurant Brands Asia Limited", "Investor/Secretarial CSR Routing", "India (Mumbai, Maharashtra)",
     "investor@burgerking.in", "", "https://www.rbrandsasia.com/", "Major QSR operator in India with direct thematic alignment for Food For All warm-meal relief.", 87,
     "https://www.rbrandsasia.com/", "Restaurant Brands Asia CSR Team", "Food Relief & Child Education Collaboration — NayePankh Foundation (Kanpur, UP)",
     "Given Restaurant Brands Asia's scale in food service across India, our Food For All warm-meal and child education drives in Kanpur, UP offer a natural alignment."),
    ("NPF-612", "Vadilal Industries CSR", "Vadilal Industries Limited", "Secretarial / CSR Routing", "India (Ahmedabad, Gujarat)",
     "shareslogs@vadilalgroup.com", "", "https://vadilalgroup.com/", "Iconic Indian dairy & food brand deploying Schedule VII CSR in child nutrition, education, and health.", 86,
     "https://vadilalgroup.com/", "Vadilal Industries CSR Team", "Attention: Vadilal CSR Team — Child Nutrition, Education & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-613", "Prataap Snacks CSR", "Prataap Snacks Limited (Yellow Diamond)", "Compliance Officer / CSR Routing", "India (Indore, Madhya Pradesh)",
     "complianceofficer@yellowdiamond.in", "", "https://www.yellowdiamond.in/", "Leading Indian packaged snacks company supporting child nutrition and education CSR initiatives.", 86,
     "https://www.yellowdiamond.in/", "Prataap Snacks CSR Team", "Attention: Prataap Snacks CSR — Child Nutrition, Education & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Prataap Snacks' CSR team regarding our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-614", "Apex Frozen Foods CSR", "Apex Frozen Foods Limited", "Secretarial / CSR Routing", "India (Kakinada, Andhra Pradesh)",
     "choudary@apexfrozenfoods.com", "", "https://apexfrozenfoods.in/", "Listed food & aquaculture exporter executing Schedule VII CSR in nutrition, education, and community welfare.", 84,
     "https://apexfrozenfoods.in/", "Apex Frozen Foods CSR Team", "Attention: Apex Frozen Foods CSR — Food Relief, Education & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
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
            "Follow-up Date": "2027-01-06",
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

    with open(MASTER_CSV, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writerows(out_rows)

    out_json = JSON_DIR / f"gmail_drafts_map_b{batch_num}.json"
    out_json.write_text(json.dumps(drafts_meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Built Batch {batch_num}: {len(out_rows)} unique verified rows -> {out_csv.name}")

if __name__ == "__main__":
    build_batch(30, BATCH_30)
    build_batch(31, BATCH_31)
    print("DONE! Both Batch 30 (NPF-575..594) and Batch 31 (NPF-595..614) built cleanly.")
