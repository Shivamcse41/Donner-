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

# Batch 32 (NPF-615 to NPF-634): Engineering, Cement, Shipping, Media & Consumer (India INR)
BATCH_32 = [
    ("NPF-615", "Kirloskar Pneumatic CSR", "Kirloskar Pneumatic Company Limited", "Secretarial / CSR Routing", "India (Pune, Maharashtra)",
     "sec@kirloskar.com", "", "https://www.kirloskarpneumatic.com/", "Kirloskar Group engineering leader executing Schedule VII INR CSR in education and community health.", 88,
     "https://www.kirloskarpneumatic.com/investors/investor-contact", "Kirloskar Pneumatic CSR Team", "Attention: Kirloskar Pneumatic CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-616", "Kirloskar Brothers CSR", "Kirloskar Brothers Limited", "Secretarial / CSR Routing", "India (Pune, Maharashtra)",
     "secretarial@kbl.co.in", "", "https://www.kirloskarpumps.com/", "Leading fluid management & pump manufacturer running community education, water, and health CSR.", 89,
     "https://www.kirloskarpumps.com/", "Kirloskar Brothers CSR Team", "Attention: Kirloskar Brothers CSR — Education, Food Relief & Hygiene (UP)",
     "Kirloskar Brothers' longstanding commitment to community well-being closely mirrors our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-617", "Kirloskar Oil Engines CSR", "Kirloskar Oil Engines Limited", "Investor/Secretarial CSR Routing", "India (Pune, Maharashtra)",
     "investors@kirloskar.com", "", "https://www.kirloskaroilengines.com/", "Flagship Kirloskar Group manufacturer deploying structured INR CSR in education and healthcare.", 90,
     "https://www.kirloskaroilengines.com/web/oil-engines-ltd/investor-contact", "Kirloskar Oil Engines CSR Team", "Attention: Kirloskar Oil Engines CSR — Child Education, Nutrition & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Kirloskar Oil Engines' CSR committee regarding our active Kanpur, UP drives."),
    ("NPF-618", "Greaves Cotton CSR", "Greaves Cotton Limited", "Investor/Secretarial CSR Routing", "India (Mumbai, Maharashtra)",
     "investorservices@greavescotton.com", "", "https://greavescotton.com/", "Diversified engineering & clean-mobility company executing Schedule VII CSR in education and skill building.", 87,
     "https://greavescotton.com/investor-relations/", "Greaves Cotton CSR Team", "Attention: Greaves Cotton CSR — Child Education, Food Relief & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, UP."),
    ("NPF-619", "SML Isuzu CSR", "SML Isuzu Limited", "Investor/Secretarial CSR Routing", "India (Chandigarh / Punjab)",
     "investors@smlisuzu.com", "", "https://www.smlisuzu.com/", "Commercial vehicle manufacturer in North India deploying INR CSR in education and community health.", 86,
     "https://www.smlisuzu.com/", "SML Isuzu CSR Team", "Attention: SML Isuzu CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, Uttar Pradesh."),
    ("NPF-620", "Lumax Industries CSR", "Lumax Industries Limited", "Secretarial / CSR Routing", "India (Gurugram, Haryana)",
     "lumaxshare@lumaxmail.com", "", "https://www.lumaxworld.in/", "Leading automotive lighting manufacturer executing Lumax Charitable Foundation CSR in education and health.", 88,
     "https://www.lumaxworld.in/", "Lumax Industries CSR Team", "Attention: Lumax CSR Team — Child Education, Food Relief & Hygiene (UP)",
     "Inspired by Lumax's commitment to community education and healthcare, we would welcome routing this brief note to your CSR team."),
    ("NPF-621", "Olectra Greentech CSR", "Olectra Greentech Limited", "Company Secretary / CSR Routing", "India (Hyderabad, Telangana)",
     "cs@olectra.com", "", "https://www.olectra.com/", "India's leading electric bus manufacturer deploying Schedule VII INR CSR in education and welfare.", 87,
     "https://www.olectra.com/investors/investor-grievances-relations", "Olectra Greentech CSR Team", "Attention: Olectra Greentech CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-622", "Rolex Rings CSR", "Rolex Rings Limited", "Compliance / CSR Routing", "India (Rajkot, Gujarat)",
     "compliance@rolexrings.com", "", "https://www.rolexrings.com/", "Leading bearing rings manufacturer executing Schedule VII CSR in education and community health.", 84,
     "https://www.rolexrings.com/investor-contact/", "Rolex Rings CSR Team", "Attention: Rolex Rings CSR — Child Education, Food Relief & Hygiene (UP)",
     "Could you kindly share this brief introduction with Rolex Rings' CSR team regarding our active grassroots drives in Kanpur, Uttar Pradesh?"),
    ("NPF-623", "JK Cement CSR (Kanpur)", "JK Cement Limited", "Secretarial / CSR Routing", "India (Kanpur, Uttar Pradesh)",
     "shambhu.singh@jkcement.com", "", "https://www.jkcement.com/", "Kanpur-headquartered cement giant with strong Uttar Pradesh education, nutrition, and hygiene CSR.", 95,
     "https://www.jkcement.com/", "JK Cement CSR Team", "Kanpur CSR Collaboration: Child Education, Food Relief & Women's Hygiene (UP)",
     "As JK Cement is headquartered right here in Kanpur, we would be honoured to introduce our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-624", "Finolex Industries CSR", "Finolex Industries Limited", "Secretarial / CSR Routing", "India (Pune, Maharashtra)",
     "investors@finolexind.com", "", "https://www.finolexpipes.com/", "Major PVC pipes leader running Mukul Madhav Foundation CSR across health, sanitation, and education.", 91,
     "https://www.finolexpipes.com/investors/investors-relations-centre/", "Finolex Industries CSR Team", "Attention: Finolex Industries CSR — Hygiene, Nutrition & Child Education (UP)",
     "Finolex's deep commitment to healthcare, sanitation, and child welfare strongly resonates with our active grassroots programmes in Kanpur, UP."),
    ("NPF-625", "Dalmia Bharat Sugar CSR", "Dalmia Bharat Sugar and Industries Limited", "Secretarial / CSR Routing", "India (New Delhi / UP Plants)",
     "Sec.Corp@dalmiasugar.com", "", "https://www.dalmiasugar.com/", "Major sugar & biofuel producer operating multiple Uttar Pradesh mills with active UP CSR.", 91,
     "https://www.dalmiasugar.com/", "Dalmia Bharat Sugar CSR Team", "Uttar Pradesh CSR Inquiry: Child Education, Nutrition & Women's Hygiene (Kanpur)",
     "With Dalmia Bharat Sugar's strong footprint in Uttar Pradesh, we would welcome sharing our active grassroots drives in Kanpur, UP with your CSR team."),
    ("NPF-626", "TNPL CSR Team", "Tamil Nadu Newsprint and Papers Limited (TNPL)", "Secretarial / CSR Routing", "India (Chennai, Tamil Nadu)",
     "invest_grievances@tnpl.co.in", "", "https://www.tnpl.com/", "Major paper & packaging PSU deploying Schedule VII CSR in education, health, and women's welfare.", 87,
     "https://www.tnpl.com/", "TNPL CSR Team", "Attention: TNPL CSR Team — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-627", "Thomas Cook India CSR", "Thomas Cook (India) Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "sharedept@in.thomascook.com", "", "https://www.thomascook.in/", "Leading travel & financial services group executing INR CSR in education and community welfare.", 88,
     "https://www.thomascook.in/", "Thomas Cook India CSR Team", "Attention: Thomas Cook India CSR — Child Education, Food Relief & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Thomas Cook India's CSR team regarding our active community work in Kanpur, UP."),
    ("NPF-628", "Great Eastern Shipping CSR", "The Great Eastern Shipping Company Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "Secretarial@greatship.com", "", "https://greatship.com/", "India's largest private shipping company running Great Eastern CSR Foundation in education and health.", 91,
     "https://greatship.com/contact-us-main.html", "Great Eastern Shipping CSR Team", "Attention: Great Eastern CSR Foundation — Child Education, Nutrition & Hygiene (UP)",
     "Great Eastern Shipping's dedicated focus on grassroots education and healthcare closely aligns with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-629", "Jupiter Wagons CSR", "Jupiter Wagons Limited", "Company Secretary / CSR Routing", "India (Kolkata, West Bengal)",
     "cs@jupiterwagons.com", "", "https://jupiterwagons.com/", "Leading railway wagon & mobility manufacturer executing Schedule VII CSR in education and nutrition.", 87,
     "https://jupiterwagons.com/investors/", "Jupiter Wagons CSR Team", "Attention: Jupiter Wagons CSR — Child Education, Food Relief & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, UP."),
    ("NPF-630", "Texmaco Rail CSR", "Texmaco Rail & Engineering Limited", "Secretarial / CSR Routing", "India (Kolkata, West Bengal)",
     "texrail_cs@texmaco.in", "", "https://www.texmaco.in/", "Adventz Group railway engineering leader executing INR CSR in education and community welfare.", 86,
     "https://www.texmaco.in/disclosure/", "Texmaco Rail CSR Team", "Attention: Texmaco Rail CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, Uttar Pradesh."),
    ("NPF-631", "Tips Music Limited CSR", "Tips Music Limited", "Corporate Info / CSR Routing", "India (Mumbai, Maharashtra)",
     "info@tips.in", "", "https://www.tips.in/", "Listed Indian music & entertainment company deploying Schedule VII CSR in education and welfare.", 85,
     "https://www.tips.in/", "Tips Music CSR Team", "Attention: Tips Music CSR — Child Education, Food Relief & Women's Hygiene (UP)",
     "We would welcome routing this brief introduction to Tips Music's CSR team regarding our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-632", "T.V. Today Network CSR", "T.V. Today Network Limited (India Today Group)", "Secretarial / CSR Routing", "India (Noida, Uttar Pradesh)",
     "ashish.sabharwal@intoday.com", "", "https://www.aajtak.in/", "Noida (UP) headquartered media leader executing CSR in education, health, and social awareness.", 89,
     "https://www.aajtak.in/", "T.V. Today Network CSR Team", "Uttar Pradesh CSR Inquiry: Child Education, Nutrition & Hygiene (Kanpur)",
     "With T.V. Today Network's strong presence in Uttar Pradesh, we would be grateful to introduce our active grassroots drives in Kanpur, UP."),
    ("NPF-633", "D. B. Corp (Dainik Bhaskar) CSR", "D. B. Corp Limited", "Investor/Corporate CSR Routing", "India (Mumbai / Bhopal)",
     "prasoon@dbcorp.in", "", "https://dbcorpltd.com/", "India's largest print media group executing community welfare, education, and women's empowerment CSR.", 88,
     "https://dbcorpltd.com/contact-us.php", "D. B. Corp CSR Team", "Attention: D. B. Corp CSR — Child Education, Food Relief & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, UP."),
    ("NPF-634", "Jagran Prakashan CSR (Kanpur)", "Jagran Prakashan Limited", "Corporate / CSR Routing", "India (Kanpur, Uttar Pradesh)",
     "jpl@jagran.com", "", "https://jplcorp.in/", "Kanpur-headquartered media group running Pehel Foundation CSR in UP education, health, and women's hygiene.", 95,
     "https://jplcorp.in/", "Jagran Prakashan CSR Team", "Kanpur CSR Collaboration: Child Education, Food Relief & Women's Hygiene (UP)",
     "As Jagran Prakashan is headquartered in Kanpur, we would be honoured to share our active grassroots drives in Kanpur, Uttar Pradesh with your CSR team."),
]

# Batch 33 (NPF-635 to NPF-654): Healthcare, Pharma, Real Estate, Chemicals & Consumer (India INR)
BATCH_33 = [
    ("NPF-635", "HT Media Limited CSR", "HT Media Limited", "Secretarial / CSR Routing", "India (New Delhi, NCR)",
     "secretarial@hindustantimes.com", "", "https://www.htmedia.in/", "Leading media conglomerate executing Schedule VII CSR in education, literacy, and community health.", 88,
     "https://www.htmedia.in/investor-relations", "HT Media CSR Team", "Attention: HT Media CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-636", "IFB Industries CSR", "IFB Industries Limited", "Investor/Secretarial CSR Routing", "India (Kolkata, West Bengal)",
     "investors@ifbglobal.com", "", "https://www.ifbindustries.com/", "Leading home appliances & engineering firm deploying INR CSR in education and community health.", 87,
     "https://www.ifbindustries.com/", "IFB Industries CSR Team", "Attention: IFB Industries CSR — Child Education, Food Relief & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with IFB Industries' CSR team regarding our active community work in Kanpur, UP."),
    ("NPF-637", "Fineotex Chemical CSR", "Fineotex Chemical Limited", "Investor/Secretarial CSR Routing", "India (Mumbai, Maharashtra)",
     "investor.relations@fineotex.com", "", "https://fineotex.com/", "Listed specialty textile chemicals leader executing Schedule VII CSR in education and healthcare.", 86,
     "https://fineotex.com/investor-details/", "Fineotex Chemical CSR Team", "Attention: Fineotex Chemical CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-638", "Yasho Industries CSR", "Yasho Industries Limited", "Corporate / CSR Routing", "India (Mumbai, Maharashtra)",
     "yayesh@yashoindustries.com", "", "https://www.yashoindustries.com/", "Listed specialty & fine chemicals exporter deploying INR CSR in education and community welfare.", 84,
     "https://www.yashoindustries.com/", "Yasho Industries CSR Team", "Attention: Yasho Industries CSR — Child Education, Food Relief & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-639", "Thirumalai Chemicals CSR", "Thirumalai Chemicals Limited", "Investor/Secretarial CSR Routing", "India (Mumbai / Ranipet)",
     "investorinfo@thirumalaichemicals.com", "", "https://thirumalaichemicals.com/", "Established chemical manufacturer running Thirumalai Charity Trust & schools CSR in health and education.", 89,
     "https://thirumalaichemicals.com/contact-us/", "Thirumalai Chemicals CSR Team", "Attention: Thirumalai Chemicals CSR — Women's Health, Education & Nutrition (UP)",
     "Inspired by Thirumalai Chemicals' deep legacy in community healthcare and education, we would welcome sharing our active Kanpur, UP drives."),
    ("NPF-640", "NOCIL Limited CSR", "NOCIL Limited (Arvind Mafatlal Group)", "Investor/Secretarial CSR Routing", "India (Mumbai, Maharashtra)",
     "investorcare@nocil.com", "", "https://www.nocil.com/", "Arvind Mafatlal Group rubber chemicals leader executing structured INR CSR in education and health.", 88,
     "https://www.nocil.com/", "NOCIL Limited CSR Team", "Attention: NOCIL CSR Team — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-641", "Metropolis Healthcare CSR", "Metropolis Healthcare Limited", "Investor/Secretarial CSR Routing", "India (Mumbai, Maharashtra)",
     "investor.relations@metropolisindia.com", "", "https://www.metropolisindia.com/", "Leading diagnostic chain running TooShyToAsk women's menstrual hygiene & health CSR across India.", 92,
     "https://www.metropolisindia.com/investors", "Metropolis Healthcare CSR Team", "Women's Menstrual Hygiene, Nutrition & Child Education Collaboration — Kanpur, UP",
     "Metropolis Healthcare's leadership in women's health and menstrual hygiene awareness closely mirrors our active grassroots drives in Kanpur, UP."),
    ("NPF-642", "Max Healthcare CSR", "Max Healthcare Institute Limited", "Secretarial / CSR Routing", "India (Gurugram / Delhi NCR)",
     "investors@maxhealthcare.com", "", "https://www.maxhealthcare.in/", "Premier North India hospital network executing healthcare, nutrition, and community welfare CSR.", 91,
     "https://www.maxhealthcare.in/", "Max Healthcare CSR Team", "Attention: Max Healthcare CSR — Women's Health, Nutrition & Child Education (UP)",
     "Max Healthcare's commitment to preventive community health and nutrition aligns warmly with our active grassroots programmes in Kanpur, UP."),
    ("NPF-643", "BLS International CSR", "BLS International Services Limited", "Compliance / CSR Routing", "India (New Delhi, NCR)",
     "compliance@blsinternational.net", "", "https://www.blsinternational.com/", "Global citizen-services leader deploying Schedule VII INR CSR in child education and women's welfare.", 87,
     "https://www.blsinternational.com/investor-contact", "BLS International CSR Team", "Attention: BLS International CSR — Child Education, Food Relief & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-644", "Puravankara Limited CSR", "Puravankara Limited", "Investor/Secretarial CSR Routing", "India (Bengaluru, Karnataka)",
     "investors@puravankara.com", "", "https://www.puravankara.com/", "Leading real estate developer executing Schedule VII CSR in child education, nutrition, and health.", 87,
     "https://www.puravankara.com/investors", "Puravankara CSR Team", "Attention: Puravankara CSR — Child Education, Food Relief & Women's Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Puravankara's CSR team regarding our active community work in Kanpur, Uttar Pradesh."),
    ("NPF-645", "Kolte-Patil Developers CSR", "Kolte-Patil Developers Limited", "Investor/Secretarial CSR Routing", "India (Pune, Maharashtra)",
     "investorrelation@koltepatil.com", "", "https://www.koltepatil.com/", "Major Pune developer deploying INR CSR in education, sanitation, and community healthcare.", 86,
     "https://www.koltepatil.com/investor/investor-services", "Kolte-Patil CSR Team", "Attention: Kolte-Patil CSR — Child Education, Hygiene & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-646", "Signatureglobal India CSR", "Signatureglobal (India) Limited", "Investor/Secretarial CSR Routing", "India (Gurugram, Haryana)",
     "investors@signatureglobal.in", "", "https://www.signatureglobal.in/", "Leading NCR affordable housing developer executing education, nutrition, and worker-family CSR.", 88,
     "https://www.signatureglobal.in/disclosures", "Signatureglobal CSR Team", "Attention: Signatureglobal CSR — Child Education, Nutrition & Hygiene (UP)",
     "Signatureglobal's focus on empowering underserved families closely aligns with our Food For All, education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-647", "Aarti Pharmalabs CSR", "Aarti Pharmalabs Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "info@aartipharmalabs.com", "", "https://www.aartipharmalabs.com/", "Listed specialty API and CDMO pharma manufacturer deploying Schedule VII CSR in healthcare, nutrition, and education.", 86,
     "https://www.aartipharmalabs.com/investors-relations/", "Aarti Pharmalabs CSR Team", "Attention: Aarti Pharmalabs CSR — Healthcare, Nutrition & Education (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-648", "Gufic Biosciences CSR", "Gufic Biosciences Limited", "Corporate / CSR Routing", "India (Mumbai, Maharashtra)",
     "corporaterelations@guficbio.com", "", "https://www.gufic.com/", "Listed pharma & critical care leader executing Schedule VII CSR in healthcare and education.", 86,
     "https://www.gufic.com/", "Gufic Biosciences CSR Team", "Attention: Gufic Biosciences CSR — Women's Health, Nutrition & Education (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-649", "Orchid Pharma CSR", "Orchid Pharma Limited", "Corporate / CSR Routing", "India (Chennai, Tamil Nadu)",
     "corporate@orchidpharma.com", "", "https://www.orchidpharma.com/", "Listed API & pharma manufacturer deploying INR CSR in healthcare, nutrition, and education.", 85,
     "https://www.orchidpharma.com/investors", "Orchid Pharma CSR Team", "Attention: Orchid Pharma CSR — Women's Health, Nutrition & Child Education (UP)",
     "Could you kindly share this brief introduction with Orchid Pharma's CSR team regarding our active grassroots drives in Kanpur, Uttar Pradesh?"),
    ("NPF-650", "Morepen Laboratories CSR", "Morepen Laboratories Limited", "Corporate / CSR Routing", "India (New Delhi / Baddi)",
     "plants@morepen.com", "", "https://morepen.com/", "Established Indian pharma & diagnostics brand executing community health and education CSR.", 86,
     "https://morepen.com/investors/governance", "Morepen Laboratories CSR Team", "Attention: Morepen Laboratories CSR — Health, Hygiene & Child Education (UP)",
     "Given Morepen's focus on accessible healthcare in India, our women's hygiene, warm-meal, and child education drives in Kanpur, UP offer a natural alignment."),
    ("NPF-651", "Hester Biosciences CSR", "Hester Biosciences Limited", "Company Secretary / CSR Routing", "India (Ahmedabad, Gujarat)",
     "cs@hester.in", "", "https://www.hester.in/", "Listed animal & human healthcare firm deploying Schedule VII CSR in rural education and welfare.", 85,
     "https://www.hester.in/investor-relations", "Hester Biosciences CSR Team", "Attention: Hester Biosciences CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-652", "SeQuent Scientific CSR", "SeQuent Scientific Limited", "Investor/Secretarial CSR Routing", "India (Thane, Maharashtra)",
     "investorrelations@sequent.in", "", "https://www.sequent.in/", "Listed global animal health company executing Schedule VII INR CSR in education and community health.", 85,
     "https://www.sequent.in/", "SeQuent Scientific CSR Team", "Attention: SeQuent Scientific CSR — Child Education, Food Relief & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with SeQuent Scientific's CSR team regarding our active community work in Kanpur, UP."),
    ("NPF-653", "Piramal Pharma CSR", "Piramal Pharma Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "corporate.secretarial@piramal.com", "", "https://www.piramalpharma.com/", "Major pharma leader backed by Piramal Foundation's extensive UP education, health, and nutrition work.", 93,
     "https://www.piramalpharma.com/investors/disclosure-regulation-46-of-sebi-lodr", "Piramal Pharma CSR Team", "Attention: Piramal Pharma CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "Inspired by Piramal's transformative grassroots work across Uttar Pradesh, we would welcome routing this brief note to your CSR team."),
    ("NPF-654", "Emcure Pharmaceuticals CSR", "Emcure Pharmaceuticals Limited", "Secretarial / CSR Routing", "India (Pune, Maharashtra)",
     "secretarial@emcure.com", "", "https://www.emcure.com/", "Leading Indian pharma company with strong women's healthcare leadership and Schedule VII CSR.", 92,
     "https://www.emcure.com/", "Emcure Pharmaceuticals CSR Team", "Attention: Emcure CSR Team — Women's Hygiene, Nutrition & Child Education (UP)",
     "Emcure's leadership in women's healthcare in India strongly resonates with our menstrual hygiene, warm-meal, and child education drives in Kanpur, UP."),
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
            "Follow-up Date": "2027-01-07",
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
    build_batch(32, BATCH_32)
    build_batch(33, BATCH_33)
    print("DONE! Both Batch 32 (NPF-615..634) and Batch 33 (NPF-635..654) built cleanly.")
