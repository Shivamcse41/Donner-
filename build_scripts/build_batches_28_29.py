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

# Batch 28 (NPF-535 to NPF-554): NBFCs, Wealth, Housing, Hospitals, Consumer & Tech (India INR)
BATCH_28 = [
    ("NPF-535", "Aavas Foundation / CSR", "Aavas Financiers Limited (Aavas Foundation)", "Dedicated Foundation Routing", "India (Jaipur, Rajasthan)",
     "info@aavas.in", "", "https://www.aavas.in/", "Runs dedicated Aavas Foundation funding child education, health, and women's welfare across North India.", 92,
     "https://www.aavas.in/", "Aavas Foundation & CSR Team", "Attention: Aavas Foundation — Child Education, Nutrition & Women's Hygiene (UP)",
     "Aavas Foundation's commitment to community welfare and education across North India closely mirrors our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-536", "Home First Finance CSR", "Home First Finance Company India Ltd", "Corporate Office / CSR Routing", "India (Mumbai, Maharashtra)",
     "corporate@homefirstindia.com", "", "https://homefirstindia.com/", "Listed housing finance company supporting community education, nutrition, and sanitation CSR.", 89,
     "https://homefirstindia.com/", "Home First Finance CSR Team", "Attention: CSR Team — Child Education, Food Relief & Women's Hygiene (Kanpur, UP)",
     "Home First's mission empowering aspiring families strongly resonates with our food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-537", "Aptus Value Housing CSR", "Aptus Value Housing Finance India Ltd", "Company Secretary / CSR Routing", "India (Chennai, Tamil Nadu)",
     "cs@aptusindia.com", "", "https://www.aptusindia.com/", "Listed housing financier executing board-mandated INR CSR in healthcare, education, and community welfare.", 87,
     "https://www.aptusindia.com/", "Aptus Value Housing CSR Team", "Attention: Aptus CSR Committee — Education, Nutrition & Hygiene (Kanpur, UP)",
     "Could you kindly share this brief introduction with Aptus Value Housing's CSR team? Our Kanpur, UP programmes serve children and women across nutrition, education, and hygiene."),
    ("NPF-538", "Spandana Sphoorty CSR", "Spandana Sphoorty Financial Ltd", "Investor/Secretarial CSR Routing", "India (Hyderabad, Telangana)",
     "shareholders@spandanasphoorty.com", "", "https://www.spandanasphoorty.com/", "Major microfinance NBFC focused on women's empowerment, health, and community development.", 88,
     "https://www.spandanasphoorty.com/", "Spandana Sphoorty CSR Team", "Attention: Spandana CSR — Women's Health, Hygiene & Child Education (UP)",
     "Spandana's deep commitment to empowering underserved women strongly mirrors our menstrual hygiene, nutrition, and child education drives in Kanpur, Uttar Pradesh."),
    ("NPF-539", "Anand Rathi Wealth CSR", "Anand Rathi Wealth Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "secretarial@rathi.com", "", "https://www.anandrathi.com/", "Leading Indian wealth management firm funding education, health, and social welfare under Schedule VII CSR.", 88,
     "https://www.anandrathi.com/", "Anand Rathi CSR Team", "Attention: Anand Rathi CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-540", "Nuvama Wealth CSR", "Nuvama Wealth Management Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "secretarial@nuvama.com", "", "https://www.nuvama.com/", "Major Indian wealth manager running corporate citizenship and community education/health CSR.", 88,
     "https://www.nuvama.com/", "Nuvama CSR & Secretarial Team", "Attention: Nuvama CSR Team — Education, Food Relief & Women's Hygiene (UP)",
     "Could you kindly route this introduction to Nuvama's CSR team? Our active Kanpur, UP drives support underserved children and women with meals, learning kits, and hygiene care."),
    ("NPF-541", "Angel One CSR Team", "Angel One Limited", "Compliance / CSR Routing", "India (Mumbai, Maharashtra)",
     "compliance@angelone.in", "", "https://www.angelone.in/", "High-growth fintech brokerage expanding Schedule VII INR CSR investments in education and inclusion.", 87,
     "https://www.angelone.in/", "Angel One CSR & Compliance Team", "Attention: Angel One CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "As Angel One champions inclusive growth across India, we would welcome routing this brief introduction to your CSR team regarding our active Kanpur, UP drives."),
    ("NPF-542", "FirstCry (Brainbees) CSR", "FirstCry (Brainbees Solutions Ltd)", "Company Secretary / CSR Routing", "India (Pune, Maharashtra)",
     "companysecretary@firstcry.com", "", "https://www.firstcry.com/", "India's largest children & maternity platform with natural synergy for child nutrition and education CSR.", 91,
     "https://www.firstcry.com/", "FirstCry CSR & Corporate Team", "Child Nutrition, Education & Maternal Hygiene Collaboration — Kanpur, UP",
     "Given FirstCry's mission serving children and mothers across India, our Food For All, learning-kit, and menstrual hygiene drives in Kanpur, UP offer a natural CSR alignment."),
    ("NPF-543", "Yatharth Hospital (UP/NCR)", "Yatharth Hospital & Trauma Care Services", "Investor/CSR Routing", "India (Noida, Uttar Pradesh)",
     "investors@yatharthhospitals.com", "", "https://www.yatharthhospitals.com/", "Major Uttar Pradesh hospital group with direct UP health, nutrition, and community CSR alignment.", 91,
     "https://www.yatharthhospitals.com/", "Yatharth Hospital CSR Team", "Uttar Pradesh Collaboration: Women's Health, Nutrition & Child Welfare (Kanpur)",
     "With Yatharth Hospital's strong roots in Uttar Pradesh healthcare, we would be grateful to introduce our grassroots women's hygiene, nutrition, and education drives in Kanpur, UP."),
    ("NPF-544", "Jupiter Life Line Hospitals", "Jupiter Life Line Hospitals Ltd", "Company Secretary / CSR Routing", "India (Thane / Pune / Indore)",
     "cs@jupiterhospital.com", "", "https://www.jupiterhospital.com/", "Leading multi-city hospital group executing community healthcare and welfare CSR programmes.", 87,
     "https://www.jupiterhospital.com/", "Jupiter Life Line CSR Team", "Attention: Jupiter Hospitals CSR — Women's Hygiene, Nutrition & Education (UP)",
     "Jupiter Hospital's commitment to compassionate healthcare aligns warmly with our menstrual hygiene, warm-meal, and child education drives in Kanpur, Uttar Pradesh."),
    ("NPF-545", "Artemis Hospital CSR", "Artemis Medicare Services Ltd", "Corporate Contact / CSR Routing", "India (Gurugram, Haryana)",
     "contactus@artemishospitals.com", "", "https://www.artemishospitals.com/", "Renowned NCR hospital group running preventive community health and women's wellness outreach.", 86,
     "https://www.artemishospitals.com/", "Artemis Hospital CSR Team", "Attention: Artemis CSR Team — Women's Health, Nutrition & Child Education (UP)",
     "Artemis's dedication to community health and well-being closely aligns with our menstrual hygiene awareness, food relief, and child education drives in Kanpur, UP."),
    ("NPF-546", "Shalby Hospitals CSR", "Shalby Limited", "Company Secretary / CSR Routing", "India (Ahmedabad, Gujarat)",
     "companysecretary@shalby.in", "", "https://www.shalby.org/", "Multi-city hospital chain deploying Schedule VII CSR in healthcare, nutrition, and education.", 86,
     "https://www.shalby.org/", "Shalby Hospitals CSR Team", "Attention: Shalby CSR Team — Health, Hygiene, Nutrition & Child Education (UP)",
     "We are reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's health programmes in Kanpur, Uttar Pradesh."),
    ("NPF-547", "Kovai Medical Center (KMCH)", "Kovai Medical Center & Hospital Ltd", "Secretarial / CSR Routing", "India (Coimbatore, Tamil Nadu)",
     "secretarialdept@kmchhospitals.com", "", "https://www.kmchhospitals.com/", "Major healthcare institution executing community welfare, health, and education CSR.", 85,
     "https://www.kmchhospitals.com/", "KMCH CSR & Secretarial Team", "Attention: KMCH CSR Team — Women's Health, Nutrition & Child Education (UP)",
     "I am writing to share a brief introduction to NayePankh Foundation's active grassroots drives in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-548", "Mahindra Holidays CSR", "Mahindra Holidays & Resorts India Ltd", "Investor/CSR Routing", "India (Mumbai / Chennai)",
     "investors@mahindraholidays.com", "", "https://www.clubmahindra.com/", "Listed Mahindra Group hospitality arm executing structured CSR in education and community welfare.", 88,
     "https://www.clubmahindra.com/", "Mahindra Holidays CSR Team", "Attention: CSR Team — Child Education, Food Relief & Women's Hygiene (UP)",
     "Inspired by the Mahindra Group's strong legacy of social responsibility, we would be grateful to share our active grassroots drives in Kanpur, UP with your CSR team."),
    ("NPF-549", "Barbeque Nation CSR", "Barbeque Nation Hospitality Ltd", "Corporate Office / CSR Routing", "India (Bengaluru, Karnataka)",
     "corporate@barbequenation.com", "", "https://www.barbequenation.com/", "PAN-India hospitality brand with direct thematic synergy for warm-meal Food For All relief.", 87,
     "https://www.barbequenation.com/", "Barbeque Nation CSR Team", "Food Relief & Child Education Collaboration — NayePankh Foundation (Kanpur, UP)",
     "Given Barbeque Nation's deep roots in hospitality and serving meals, our Food For All warm-meal and child education drives in Kanpur, UP align naturally with community giving."),
    ("NPF-550", "Thangamayil Jewellery CSR", "Thangamayil Jewellery Limited", "Company Secretary / CSR Routing", "India (Madurai, Tamil Nadu)",
     "companysecretary@thangamayil.com", "", "https://www.thangamayil.com/", "Leading listed jewellery retailer with consistent INR CSR allocations in education and health.", 85,
     "https://www.thangamayil.com/", "Thangamayil Jewellery CSR Team", "Attention: CSR Team — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's active grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-551", "Ethos Limited CSR", "Ethos Limited (Ethos Watches)", "Investor/Secretarial CSR Routing", "India (Chandigarh / Gurugram)",
     "investor.communication@ethoswatches.com", "", "https://www.ethoswatches.com/", "India's largest luxury watch retailer deploying Schedule VII CSR in education and community welfare.", 84,
     "https://www.ethoswatches.com/", "Ethos Limited CSR Team", "Attention: Ethos CSR Team — Child Education, Food Relief & Hygiene (Kanpur, UP)",
     "We would be grateful if this brief note could be shared with Ethos Limited's CSR team regarding our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-552", "Khadim India CSR", "Khadim India Limited", "Compliance / CSR Routing", "India (Kolkata, West Bengal)",
     "compliance@khadims.com", "", "https://www.khadims.com/", "Well-known Indian footwear retailer executing community education and welfare CSR programmes.", 83,
     "https://www.khadims.com/", "Khadim India CSR Team", "Attention: Khadim India CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-553", "Shadowfax Technologies CSR", "Shadowfax Technologies Limited", "Company Secretary / CSR Routing", "India (Bengaluru, Karnataka)",
     "cs@shadowfax.in", "", "https://www.shadowfax.in/", "India's fast-growing logistics tech platform serving gig-worker and underserved communities.", 84,
     "https://www.shadowfax.in/", "Shadowfax Corporate / CSR Team", "Attention: Shadowfax CSR — Food Relief, Child Education & Hygiene (Kanpur, UP)",
     "Shadowfax's deep reach across Indian cities inspires us to share our active grassroots drives serving underserved families in Kanpur, Uttar Pradesh."),
    ("NPF-554", "Mahindra Logistics CSR", "Mahindra Logistics Limited", "Company Secretary / CSR Routing", "India (Mumbai, Maharashtra)",
     "cs.mll@mahindralogistics.com", "", "https://mahindralogistics.com/", "Listed Mahindra logistics leader running active CSR in community health, education, and driver/family welfare.", 89,
     "https://mahindralogistics.com/", "Mahindra Logistics CSR Team", "Attention: Mahindra Logistics CSR — Education, Nutrition & Hygiene (UP)",
     "Inspired by the Mahindra Group's commitment to positive community impact, we would love to introduce our grassroots drives in Kanpur, UP to your CSR team."),
]

# Batch 29 (NPF-555 to NPF-574): Engineering, Defence, Aerospace, Chemicals, Pipes & Building Materials (India INR)
BATCH_29 = [
    ("NPF-555", "Solar Industries CSR", "Solar Industries India Limited", "Company Secretary / CSR Routing", "India (Nagpur, Maharashtra)",
     "cs@solargroup.com", "", "https://www.solargroup.com/", "Large-cap industrial/defence giant with substantial annual INR CSR spend in education, health, and nutrition.", 91,
     "https://www.solargroup.com/", "Solar Industries CSR Team", "Attention: Solar Group CSR — Child Education, Nutrition & Hygiene (Kanpur, UP)",
     "Solar Industries' significant commitment to community development motivates us to share our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-556", "CG Power CSR", "CG Power and Industrial Solutions Ltd", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "secretarial@cgglobal.com", "", "https://www.cgglobal.com/", "Murugappa Group industrial powerhouse running structured CSR in education, health, and women's welfare.", 91,
     "https://www.cgglobal.com/", "CG Power CSR & Secretarial Team", "Attention: CG Power CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "Aligned with the Murugappa Group's legacy of social stewardship, we would be grateful to introduce our grassroots drives in Kanpur, UP to your CSR team."),
    ("NPF-557", "Titagarh Rail Systems CSR", "Titagarh Rail Systems Limited", "Corporate Office / CSR Routing", "India (Kolkata, West Bengal)",
     "corp@titagarh.in", "", "https://www.titagarh.in/", "Leading Indian rolling-stock manufacturer expanding Schedule VII CSR in education and community health.", 87,
     "https://www.titagarh.in/", "Titagarh Rail Systems CSR Team", "Attention: Titagarh CSR Team — Education, Food Relief & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-558", "Clean Science CSR", "Clean Science and Technology Limited", "Corporate Office / CSR Routing", "India (Pune, Maharashtra)",
     "corporate@cleanscience.co.in", "", "https://cleanscience.co.in/", "Profitable listed specialty chemical company allocating growing INR CSR budgets to education and health.", 88,
     "https://cleanscience.co.in/", "Clean Science CSR Team", "Attention: Clean Science CSR — Child Education, Nutrition & Hygiene (UP)",
     "Clean Science's leadership in sustainable chemistry inspires us to share our active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, UP."),
    ("NPF-559", "Sula Vineyards CSR", "Sula Vineyards Limited", "Corporate Info / CSR Routing", "India (Mumbai / Nashik, Maharashtra)",
     "info@sulawines.com", "", "https://sulavineyards.com/", "Listed Indian consumer/hospitality leader running community education, health, and sustainability CSR.", 86,
     "https://sulavineyards.com/", "Sula Vineyards CSR Team", "Attention: Sula Vineyards CSR — Education, Nutrition & Women's Hygiene (UP)",
     "Sula Vineyards' strong commitment to community upliftment and sustainability motivates us to share our active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-560", "Sumitomo Chemical India CSR", "Sumitomo Chemical India Limited", "Investor/CSR Routing", "India (Mumbai, Maharashtra)",
     "investor.relations@sumichem.co.in", "", "https://www.sumichem.co.in/", "Major listed agro-chemical company funding education, sanitation, and community healthcare CSR in India.", 88,
     "https://www.sumichem.co.in/", "Sumitomo Chemical India CSR Team", "Attention: Sumitomo Chemical India CSR — Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-561", "Hindware CSR", "Hindware Home Innovation Limited", "Investor/CSR Routing", "India (Gurugram, Haryana)",
     "hsilinvestors@hindware.com", "", "https://www.hindware.com/", "Iconic Indian sanitaryware/hygiene brand with natural synergy for women's hygiene and sanitation CSR.", 88,
     "https://www.hindware.com/", "Hindware CSR & Corporate Team", "Sanitation, Menstrual Hygiene & Child Education — NayePankh Foundation (UP)",
     "Given Hindware's leadership in sanitation and hygiene, our Health & Hygiene menstrual care drives and child education programmes in Kanpur, UP align strongly with your mission."),
    ("NPF-562", "RAK Ceramics India CSR", "RAK Ceramics India Pvt Ltd", "Corporate / Compliance Contact", "India (Hyderabad / Samalkot)",
     "nataraj.nallam@rakceramics.com", "", "https://www.rakceramics.com/", "Major ceramics & bathware manufacturer executing India CSR in community sanitation and education.", 82,
     "https://www.rakceramics.com/", "Mr. Nataraj Nallam (RAK Ceramics India)", "Attention: RAK Ceramics India CSR — Hygiene, Child Education & Nutrition (UP)",
     "Could you kindly share this brief introduction with RAK Ceramics India's CSR team? Our active Kanpur, UP drives focus on nutrition, education, and women's hygiene."),
    ("NPF-563", "KSB Limited (India) CSR", "KSB Limited (India)", "Company Secretary / CSR Routing", "India (Pune, Maharashtra)",
     "compsec.india@ksb.com", "", "https://www.ksb.com/", "Listed German-origin engineering leader with consistent INR CSR programmes in education and health.", 87,
     "https://www.ksb.com/", "KSB India CSR & Secretarial Team", "Attention: KSB India CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "Could you kindly route this introduction to KSB India's CSR committee? Our grassroots drives serve underserved children and women across Kanpur, Uttar Pradesh."),
    ("NPF-564", "Sunteck Realty CSR", "Sunteck Realty Limited", "Corporate Info / CSR Routing", "India (Mumbai, Maharashtra)",
     "info@sunteckindia.com", "", "https://www.sunteckindia.com/", "Leading Mumbai luxury developer deploying Schedule VII INR CSR in education, health, and community welfare.", 87,
     "https://www.sunteckindia.com/", "Sunteck Realty CSR Team", "Attention: Sunteck Realty CSR — Education, Food Relief & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-565", "Apollo Pipes Limited CSR", "Apollo Pipes Limited (APL Apollo Group)", "Corporate Info / CSR Routing", "India (Noida / UP)",
     "info@apollopipes.com", "", "https://www.apollopipes.com/", "Fast-growing UP/NCR-headquartered piping leader supporting education, water, and sanitation CSR.", 88,
     "https://www.apollopipes.com/", "Apollo Pipes CSR Team", "Uttar Pradesh CSR Inquiry: Hygiene, Child Education & Food Relief (Kanpur)",
     "With Apollo Pipes strongly rooted in Uttar Pradesh, we would be grateful to introduce our active grassroots food-relief, education, and hygiene drives in Kanpur, UP."),
    ("NPF-566", "AIA Engineering CSR", "AIA Engineering Limited", "Corporate Info / CSR Routing", "India (Ahmedabad, Gujarat)",
     "info@aiaengineering.com", "", "https://www.aiaengineering.com/", "Large-cap engineering leader with healthy INR CSR budgets across education, health, and nutrition.", 88,
     "https://www.aiaengineering.com/", "AIA Engineering CSR Team", "Attention: AIA Engineering CSR — Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's active grassroots programmes in food relief, child education, and women's hygiene in Kanpur, Uttar Pradesh."),
    ("NPF-567", "Triveni Turbine CSR", "Triveni Turbine Limited", "Compliance / CSR Routing", "India (Noida, UP / Bengaluru)",
     "cs.compliance@triveniturbines.com", "", "https://www.triveniturbines.com/", "Listed industrial turbine giant with Noida/UP corporate presence and active CSR in education & health.", 89,
     "https://www.triveniturbines.com/", "Triveni Turbine CSR Team", "Uttar Pradesh CSR Collaboration: Child Education, Nutrition & Hygiene (Kanpur)",
     "With Triveni Turbine's strong presence in Uttar Pradesh, we would welcome routing this brief introduction to your CSR committee regarding our Kanpur, UP drives."),
    ("NPF-568", "TD Power Systems CSR", "TD Power Systems Limited", "Corporate Desk / CSR Routing", "India (Bengaluru, Karnataka)",
     "tdps@tdps.co.in", "", "https://www.tdps.co.in/", "Listed power generator manufacturer executing Schedule VII CSR in education and community health.", 84,
     "https://www.tdps.co.in/", "TD Power Systems CSR Team", "Attention: TD Power CSR Team — Child Education, Food Relief & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-569", "Data Patterns (India) CSR", "Data Patterns (India) Limited", "Investor/CSR Routing", "India (Chennai, Tamil Nadu)",
     "ir@datapatterns.co.in", "", "https://www.datapatternsindia.com/", "Fast-growing listed defence electronics leader with expanding Schedule VII CSR outlays.", 86,
     "https://www.datapatternsindia.com/", "Data Patterns CSR Team", "Attention: Data Patterns CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-570", "MTAR Technologies CSR", "MTAR Technologies Limited", "Corporate Info / CSR Routing", "India (Hyderabad, Telangana)",
     "info@mtar.in", "", "https://www.mtar.in/", "Precision engineering & aerospace firm supporting education, healthcare, and community CSR.", 85,
     "https://www.mtar.in/", "MTAR Technologies CSR Team", "Attention: MTAR CSR Team — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am reaching out to share a brief introduction to NayePankh Foundation's active grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-571", "Paras Defence CSR", "Paras Defence and Space Technologies Ltd", "Company Secretary / CSR Routing", "India (Navi Mumbai, Maharashtra)",
     "cs@parasdefence.com", "", "https://www.parasdefence.com/", "Listed defence/space engineering firm deploying Schedule VII CSR in education and welfare.", 84,
     "https://www.parasdefence.com/", "Paras Defence CSR Team", "Attention: Paras Defence CSR — Child Education, Food Relief & Hygiene (UP)",
     "We would be grateful if this note could be shared with Paras Defence's CSR team to explore supporting our active grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-572", "Zen Technologies CSR", "Zen Technologies Limited", "Company Secretary / CSR Routing", "India (Hyderabad, Telangana)",
     "cosec@zentechnologies.com", "", "https://www.zentechnologies.com/", "High-margin listed defence simulation leader with growing INR CSR commitments.", 86,
     "https://www.zentechnologies.com/", "Zen Technologies CSR Team", "Attention: Zen Technologies CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-573", "Astra Microwave Products CSR", "Astra Microwave Products Limited", "Secretarial / CSR Routing", "India (Hyderabad, Telangana)",
     "secretarial@astramwp.com", "", "https://www.astramwp.com/", "Established defence electronics firm executing active CSR in community education and health.", 84,
     "https://www.astramwp.com/", "Astra Microwave CSR Team", "Attention: Astra Microwave CSR — Education, Nutrition & Women's Hygiene (UP)",
     "Could you kindly share this brief introduction with Astra Microwave's CSR team regarding our active grassroots drives in Kanpur, Uttar Pradesh?"),
    ("NPF-574", "ideaForge Technology CSR", "ideaForge Technology Limited", "Corporate Info / CSR Routing", "India (Navi Mumbai, Maharashtra)",
     "info@ideaforge.co.in", "", "https://www.ideaforgetech.com/", "India's leading drone manufacturer expanding community impact and educational CSR initiatives.", 84,
     "https://www.ideaforgetech.com/", "ideaForge CSR Team", "Attention: ideaForge CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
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

    with open(MASTER_CSV, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writerows(out_rows)

    out_json = JSON_DIR / f"gmail_drafts_map_b{batch_num}.json"
    out_json.write_text(json.dumps(drafts_meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Built Batch {batch_num}: {len(out_rows)} unique verified rows -> {out_csv.name}")

if __name__ == "__main__":
    build_batch(28, BATCH_28)
    build_batch(29, BATCH_29)
    print("DONE! Both Batch 28 (NPF-535..554) and Batch 29 (NPF-555..574) built cleanly in d:\\donner\\batches_phase2\\")
