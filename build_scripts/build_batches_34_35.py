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


# Batch 34 (NPF-655 to NPF-674): Consumer, Digital, Healthcare, Logistics & IT (India INR)
BATCH_34 = [
    ("NPF-655", "Godrej Consumer Products CSR", "Godrej Consumer Products Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "investor.relations@godrejcp.com", "", "https://www.godrejcp.com/", "Leading Indian FMCG major running structured Schedule VII CSR in health, hygiene, and community welfare.", 94,
     "https://www.godrejcp.com/investors/contact", "Godrej Consumer Products CSR Team", "Attention: GCPL CSR Team — Women's Hygiene, Nutrition & Child Education (UP)",
     "Godrej Consumer Products' commitment to community health and hygiene strongly resonates with our menstrual hygiene, nutrition, and child education drives in Kanpur, UP."),
    ("NPF-656", "Adani Ports & SEZ CSR", "Adani Ports and Special Economic Zone Limited", "ESG & Investor Relations / CSR Routing", "India (Ahmedabad, Gujarat)",
     "Charanjit.singh@adani.com", "", "https://www.adaniports.com/", "India's largest private port & logistics operator deploying large-scale Schedule VII CSR in education, nutrition, and women's health.", 93,
     "https://www.adaniports.com/investors", "Adani Ports CSR Team", "Attention: Adani Ports CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-657", "One 97 Communications (Paytm) CSR", "One 97 Communications Limited", "Compliance / CSR Routing", "India (Noida, Uttar Pradesh)",
     "compliance.officer@paytm.com", "", "https://www.paytm.com/", "Noida-based fintech leader with strong Uttar Pradesh roots executing Schedule VII education and community CSR.", 91,
     "https://paytm.com/document/ir/stock-exchange-submissions/fy2026-27/oct/Results_Publication_September_2026.pdf", "Paytm CSR Team", "Attention: Paytm CSR Team — Child Education, Nutrition & Women's Hygiene (UP)",
     "Given Paytm's strong roots in Uttar Pradesh, we would welcome routing this brief introduction to your CSR team regarding our active community drives in Kanpur."),
    ("NPF-658", "Mphasis CSR", "Mphasis Limited", "Investor Relations / CSR Routing", "India (Bengaluru, Karnataka)",
     "investor.relations@mphasis.com", "", "https://www.mphasis.com/", "Leading IT services major running Mphasis F1 Foundation CSR programmes in education and inclusion.", 92,
     "https://www.mphasis.com/home/corporate/investors.html", "Mphasis CSR Team", "Attention: Mphasis CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "Mphasis's commitment to inclusive education and community upliftment aligns closely with our Education For All and Food For All drives in Kanpur, Uttar Pradesh."),
    ("NPF-659", "Tata Elxsi CSR", "Tata Elxsi Limited", "Investor Relations / CSR Routing", "India (Bengaluru, Karnataka)",
     "investors@tataelxsi.com", "", "https://www.tataelxsi.com/", "Tata Group design & technology leader executing Schedule VII CSR in education, nutrition, and community welfare.", 93,
     "https://www.tataelxsi.com/investors", "Tata Elxsi CSR Team", "Attention: Tata Elxsi CSR — Child Education, Food Relief & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-660", "Narayana Hrudayalaya CSR", "Narayana Hrudayalaya Limited", "Investor Relations / CSR Routing", "India (Bengaluru, Karnataka)",
     "investorrelations@narayanahealth.org", "", "https://www.narayanahealth.org/", "Major Indian hospital network deploying Schedule VII CSR in community health, nutrition, and women's welfare.", 92,
     "https://nsearchives.nseindia.com/corporate/Narayana_23072026235736_SEAGMNotice2026.pdf", "Narayana Health CSR Team", "Attention: Narayana Health CSR — Women's Hygiene, Nutrition & Education (UP)",
     "Narayana Health's mission to make quality healthcare accessible aligns strongly with our women's menstrual hygiene, nutrition, and child education work in Kanpur, UP."),
    ("NPF-661", "KIMS Hospitals CSR", "Krishna Institute of Medical Sciences Limited", "Company Secretary / CSR Routing", "India (Secunderabad, Telangana)",
     "cs@kimshospitals.com", "", "https://www.kimshospitals.com/", "Listed multi-specialty hospital chain executing Schedule VII CSR in healthcare, nutrition, and education.", 90,
     "https://www.kimshospitals.com/investors/", "KIMS Hospitals CSR Team", "Attention: KIMS Hospitals CSR — Healthcare, Hygiene & Child Education (UP)",
     "We would be grateful if this brief note could be shared with KIMS Hospitals' CSR team regarding our active women's hygiene, nutrition, and education drives in Kanpur, UP."),
    ("NPF-662", "Syngene International CSR", "Syngene International Limited", "Investor Relations / CSR Routing", "India (Bengaluru, Karnataka)",
     "investor@syngeneintl.com", "", "https://www.syngeneintl.com/", "Leading listed CRDMO deploying INR 12 Cr+ Schedule VII CSR in science education, community health, and women/child empowerment.", 92,
     "https://www.syngeneintl.com/investors/investor-contact/", "Syngene International CSR Team", "Attention: Syngene CSR — Child Education, Women's Hygiene & Nutrition (UP)",
     "Syngene's CSR focus on education, community healthcare, and women and children's empowerment aligns closely with our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-663", "Cohance Lifesciences CSR", "Cohance Lifesciences Limited", "Investor Services / CSR Routing", "India (Hyderabad, Telangana)",
     "investorservices@cohance.com", "", "https://www.cohance.com/", "Listed CRDMO & specialty API platform deploying Schedule VII CSR in health, education, and community welfare.", 89,
     "https://www.cohance.com/corporate-info/", "Cohance Lifesciences CSR Team", "Attention: Cohance Lifesciences CSR — Healthcare, Nutrition & Education (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-664", "Aarti Industries CSR", "Aarti Industries Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "investorrelations@aarti-industries.com", "", "https://www.aarti-industries.com/", "Major Indian specialty chemicals leader executing Schedule VII CSR in education, nutrition, and women's empowerment.", 91,
     "https://www.aarti-industries.com/investors", "Aarti Industries CSR Team", "Attention: Aarti Industries CSR — Education, Nutrition & Women's Hygiene (UP)",
     "Aarti Industries' commitment to inclusive community development aligns closely with our Food For All, child education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-665", "Welspun Living CSR", "Welspun Living Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "harsh_rungta@welspun.com", "", "https://www.welspunliving.com/", "Global home textiles leader running Welspun Foundation CSR in women's empowerment, education, and health.", 91,
     "https://www.welspun.com/investor-corner.php/get-in-touch.php", "Welspun Living CSR Team", "Attention: Welspun Living CSR — Women's Hygiene, Education & Nutrition (UP)",
     "Welspun's strong focus on women's empowerment and grassroots education strongly resonates with our menstrual hygiene and child learning drives in Kanpur, UP."),
    ("NPF-666", "Keystone Realtors (Rustomjee) CSR", "Keystone Realtors Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "cs@rustomjee.com", "", "https://www.rustomjee.com/", "Listed real estate developer deploying Schedule VII CSR in child education, nutrition, and community welfare.", 88,
     "https://nsearchives.nseindia.com/corporate/RUSTOMJEE_30082023165710_Intimation_of_AGM_through_VC.pdf", "Rustomjee CSR Team", "Attention: Keystone Realtors (Rustomjee) CSR — Education & Nutrition (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-667", "Transport Corporation of India CSR", "Transport Corporation of India Limited", "Secretarial / CSR Routing", "India (Gurugram, Haryana)",
     "secretarial@tcil.com", "", "https://tcil.com/", "India's leading multimodal logistics major executing TCI Foundation CSR in health, education, and community welfare.", 91,
     "https://tcil.com/investor-information/", "TCI CSR Team", "Attention: TCI CSR Team — Child Education, Food Relief & Hygiene (UP)",
     "TCI's longstanding community health and education initiatives closely align with our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-668", "Allcargo Logistics CSR", "Allcargo Logistics Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "investor.relations@allcargologistics.com", "", "https://www.allcargologistics.com/", "Global logistics major executing Avashya Foundation CSR in education, healthcare, and women's empowerment.", 90,
     "https://www.allcargologistics.com/investor", "Allcargo Logistics CSR Team", "Attention: Allcargo Logistics CSR — Education, Nutrition & Women's Hygiene (UP)",
     "Allcargo's community development focus through education and women's empowerment aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-669", "CMS Info Systems CSR", "CMS Info Systems Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "investors@cms.com", "", "https://www.cms.com/", "Listed business services & cash management leader executing Schedule VII CSR in education and community welfare.", 88,
     "https://www.cms.com/shareowner-services/investor-contact-and-nodal-officer", "CMS Info Systems CSR Team", "Attention: CMS Info Systems CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-670", "SIS Limited CSR", "SIS Limited", "Shareholder / CSR Routing", "India (New Delhi / Patna)",
     "shareholders@sisindia.com", "", "https://www.sisindia.com/", "Leading security & facility services major deploying Schedule VII CSR in education, health, and livelihood.", 89,
     "https://sisindia.com/wp-content/uploads/2023/06/AGM-Notice-1.pdf", "SIS Limited CSR Team", "Attention: SIS Limited CSR — Child Education, Food Relief & Hygiene (UP)",
     "Given SIS's deep presence across North India, we would welcome routing this brief introduction to your CSR team regarding our active work in Kanpur, UP."),
    ("NPF-671", "TeamLease Services CSR", "TeamLease Services Limited", "Corporate Affairs / CSR Routing", "India (Bengaluru, Karnataka)",
     "corporateaffairs@teamlease.com", "", "https://group.teamlease.com/", "India's leading staffing & skilling major executing Schedule VII CSR in education and youth empowerment.", 88,
     "https://www.bseindia.com/xml-data/corpfiling/AttachHis/4d4928ea-1b64-4152-96bb-a9ebef7ed2aa.pdf", "TeamLease Services CSR Team", "Attention: TeamLease CSR — Child Education, Nutrition & Hygiene (UP)",
     "TeamLease's commitment to education and human capital empowerment aligns closely with our Education For All and community nutrition work in Kanpur, UP."),
    ("NPF-672", "Nazara Technologies CSR", "Nazara Technologies Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "investors@nazara.com", "", "https://www.nazara.com/", "India's listed gaming & digital media leader executing Schedule VII CSR in youth education and welfare.", 86,
     "https://investors.nazara.com/content/pdfs/financials/68bc10bdc953599b2c99e1d8_nazaraannualreport.pdf", "Nazara Technologies CSR Team", "Attention: Nazara Technologies CSR — Child Education & Community Welfare (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-673", "Rupa & Company CSR", "Rupa & Company Limited", "Investor Relations / CSR Routing", "India (Kolkata, West Bengal)",
     "investors@rupa.co.in", "", "https://rupa.co.in/", "Leading Indian knitwear major deploying INR 3.7 Cr+ Schedule VII CSR in water, health, and education.", 87,
     "https://rupa.co.in/investor-relations-contact", "Rupa & Company CSR Team", "Attention: Rupa & Company CSR — Child Education, Nutrition & Hygiene (UP)",
     "Rupa & Company's active grassroots CSR in community welfare closely aligns with our Food For All, education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-674", "Cellecor Gadgets CSR", "Cellecor Gadgets Limited", "Secretarial / CSR Routing", "India (New Delhi)",
     "cs@cellecor.in", "", "https://www.cellecor.com/", "Fast-growing listed consumer electronics brand executing Schedule VII CSR in education and community welfare.", 85,
     "https://www.bseindia.com/xml-data/corpfiling/AttachHis/74ca4f70-88a0-4677-88e0-6cd018cb5b8a.pdf", "Cellecor Gadgets CSR Team", "Attention: Cellecor Gadgets CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
]

# Batch 35 (NPF-675 to NPF-694): Specialty Chemicals, Auto Ancillaries, Hospitality, Textiles & Paper (India INR)
BATCH_35 = [
    ("NPF-675", "CarTrade Tech CSR", "CarTrade Tech Limited", "Investor Relations / CSR Routing", "India (Navi Mumbai, Maharashtra)",
     "investor@cartrade.com", "", "https://www.cartradetech.com/", "Listed automotive marketplace platform executing Schedule VII CSR in education and community welfare.", 86,
     "https://www.cartradetech.com/for-investors.html", "CarTrade Tech CSR Team", "Attention: CarTrade Tech CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-676", "Wonderla Holidays CSR", "Wonderla Holidays Limited", "Investor Relations / CSR Routing", "India (Bengaluru, Karnataka)",
     "investors@wonderla.com", "", "https://www.wonderla.com/", "Leading listed amusement & hospitality operator running Schedule VII CSR in child education and community health.", 87,
     "https://nsearchives.nseindia.in/content/equities/PD_WONDERLA_061224.pdf", "Wonderla Holidays CSR Team", "Attention: Wonderla Holidays CSR — Child Education & Nutrition (UP)",
     "Wonderla's focus on uplifting children and local communities aligns closely with our Education For All and Food For All drives in Kanpur, Uttar Pradesh."),
    ("NPF-677", "Imagicaaworld CSR", "Imagicaaworld Entertainment Limited", "Compliance / CSR Routing", "India (Mumbai, Maharashtra)",
     "compliance@imagicaaworld.com", "", "https://www.imagicaaworld.com/", "Listed theme park & hospitality operator executing Schedule VII CSR in child welfare and education.", 84,
     "https://booking-backend.imagicaaworld.com/wp-content/uploads/2023/10/Imagicaa_Annual-Report_2020-21.pdf", "Imagicaaworld CSR Team", "Attention: Imagicaaworld CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-678", "Royal Orchid Hotels CSR", "Royal Orchid Hotels Limited", "Investor Relations / CSR Routing", "India (Bengaluru, Karnataka)",
     "investors@royalorchidhotels.com", "", "https://www.royalorchidhotels.com/", "Listed hospitality chain (Regenta & Royal Orchid) executing Schedule VII CSR in nutrition and education.", 85,
     "https://www.royalorchidhotels.com/Images/factsheet/ROHL-Annual-Report-2024-25.pdf", "Royal Orchid Hotels CSR Team", "Attention: Royal Orchid Hotels CSR — Food Relief, Education & Hygiene (UP)",
     "Royal Orchid's hospitality heritage strongly resonates with our Food For All warm-meal and community nutrition drives in Kanpur, Uttar Pradesh."),
    ("NPF-679", "V.S.T. Tillers Tractors CSR", "V.S.T. Tillers Tractors Limited", "Investor Relations / CSR Routing", "India (Bengaluru, Karnataka)",
     "investors@vsttractors.com", "", "https://www.vsttractors.com/", "Leading farm mechanization manufacturer deploying Schedule VII CSR in rural education and community welfare.", 87,
     "https://www.bseindia.com/bseplus/AnnualReport/531266/69346531266.pdf", "V.S.T. Tillers Tractors CSR Team", "Attention: VST Tillers CSR — Child Education, Nutrition & Hygiene (UP)",
     "VST Tillers' commitment to rural empowerment aligns closely with our grassroots education, nutrition, and women's hygiene work in Kanpur, UP."),
    ("NPF-680", "Rane Holdings CSR", "Rane Holdings Limited", "Investor Services / CSR Routing", "India (Chennai, Tamil Nadu)",
     "investorservices@ranegroup.com", "", "https://ranegroup.com/", "Flagship Rane Group auto-components holding company running Rane Foundation CSR in education and healthcare.", 89,
     "https://ranegroup.com/wp-content/uploads/2026/07/RHL_AGM-Notice_2026.pdf", "Rane Holdings CSR Team", "Attention: Rane Group CSR — Child Education, Food Relief & Hygiene (UP)",
     "Rane Group's longstanding CSR commitment to education and healthcare aligns closely with our active community programmes in Kanpur, Uttar Pradesh."),
    ("NPF-681", "M M Forgings CSR", "M M Forgings Limited", "Corporate / CSR Routing", "India (Chennai, Tamil Nadu)",
     "mmforge@mmforgings.com", "", "https://www.mmforgings.com/", "Listed precision forgings exporter executing Schedule VII CSR in education, health, and community welfare.", 86,
     "https://www.bseindia.com/bseplus/AnnualReport/522241/73188522241.pdf", "M M Forgings CSR Team", "Attention: M M Forgings CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-682", "Privi Speciality Chemicals CSR", "Privi Speciality Chemicals Limited", "Corporate / CSR Routing", "India (Navi Mumbai, Maharashtra)",
     "enquiry@privi.co.in", "", "https://www.privi.com/", "Global aroma chemicals leader deploying Schedule VII CSR in education, healthcare, and women's welfare.", 87,
     "https://nsearchives.nseindia.com/corporate/FAIRCHEMDP_05072025161305_LettertoBSEandNSEARandAGMNoticeSigned.pdf", "Privi Speciality Chemicals CSR Team", "Attention: Privi Speciality CSR — Education, Nutrition & Women's Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Privi Speciality Chemicals' CSR team regarding our active community work in Kanpur, UP."),
    ("NPF-683", "Neogen Chemicals CSR", "Neogen Chemicals Limited", "Investor Relations / CSR Routing", "India (Thane, Maharashtra)",
     "investor@neogenchem.com", "", "https://neogenchem.com/", "Listed bromine & lithium specialty chemicals leader executing Schedule VII CSR in education and healthcare.", 87,
     "https://neogenchem.com/investor-contacts/", "Neogen Chemicals CSR Team", "Attention: Neogen Chemicals CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-684", "Camlin Fine Sciences CSR", "Camlin Fine Sciences Limited", "Secretarial / CSR Routing", "India (Mumbai, Maharashtra)",
     "secretarial@camlinfs.com", "", "https://www.camlinfs.com/", "Listed global specialty chemicals & shelf-life solutions firm executing Schedule VII CSR in education and nutrition.", 87,
     "https://www.bseindia.com/xml-data/corpfiling/Attachhis/f052a0eb-b827-4089-80e3-e35b111d5889.pdf", "Camlin Fine Sciences CSR Team", "Attention: Camlin Fine Sciences CSR — Nutrition, Education & Hygiene (UP)",
     "Camlin Fine Sciences' focus on food science and community well-being strongly resonates with our Food For All and child education drives in Kanpur, UP."),
    ("NPF-685", "S H Kelkar (Keva) CSR", "S H Kelkar and Company Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "investors@keva.co.in", "", "https://keva.co.in/", "India's largest Indian-origin fragrance & flavour company executing Schedule VII CSR in education and hygiene.", 87,
     "https://keva.co.in/investor-updates/", "S H Kelkar (Keva) CSR Team", "Attention: S H Kelkar (Keva) CSR — Women's Hygiene, Nutrition & Education (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-686", "Vishnu Chemicals CSR", "Vishnu Chemicals Limited", "Investor Relations / CSR Routing", "India (Hyderabad, Telangana)",
     "investors@vishnuchemicals.com", "", "https://vishnuchemicals.com/", "Listed specialty chemicals manufacturer deploying Schedule VII CSR in education, health, and community welfare.", 86,
     "https://vishnuchemicals.com/wp-content/uploads/2025/07/Vishnu-Chemicals_Notice_2024-25_22072025-Hyperlinked.pdf", "Vishnu Chemicals CSR Team", "Attention: Vishnu Chemicals CSR — Child Education, Food Relief & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Vishnu Chemicals' CSR team regarding our active community work in Kanpur, UP."),
    ("NPF-687", "Oriental Aromatics CSR", "Oriental Aromatics Limited", "Investor Relations / CSR Routing", "India (Mumbai, Maharashtra)",
     "investors@orientalaromatics.com", "", "https://www.orientalaromatics.com/", "Listed aroma & specialty chemicals manufacturer executing Schedule VII CSR in education and women's health.", 85,
     "https://nsearchives.nseindia.com/corporate/OAL_19112026164227_Intimation.pdf", "Oriental Aromatics CSR Team", "Attention: Oriental Aromatics CSR — Education, Hygiene & Nutrition (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-688", "Bodal Chemicals CSR", "Bodal Chemicals Limited", "Secretarial / CSR Routing", "India (Ahmedabad, Gujarat)",
     "secretarial@bodal.com", "", "https://www.bodal.com/", "Leading integrated dyestuffs & specialty chemicals manufacturer executing Schedule VII CSR in education and health.", 85,
     "https://www.bodal.com/investors-contact.php", "Bodal Chemicals CSR Team", "Attention: Bodal Chemicals CSR — Child Education, Nutrition & Hygiene (UP)",
     "We would be grateful if this brief note could be shared with Bodal Chemicals' CSR team regarding our active community drives in Kanpur, UP."),
    ("NPF-689", "Goa Carbon CSR", "Goa Carbon Limited", "Corporate / CSR Routing", "India (Panaji, Goa)",
     "goacarbon@gmail.com", "", "https://www.goacarbon.com/", "Dempo Group listed industrial company executing Schedule VII CSR in education, health, and community welfare.", 84,
     "https://www.bseindia.com/xml-data/corpfiling/AttachHis/b8373794-3bd3-4d74-9fce-0e00221ab974.pdf", "Goa Carbon CSR Team", "Attention: Goa Carbon CSR — Child Education, Food Relief & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-690", "Andhra Paper CSR", "Andhra Paper Limited", "Investor Relations / CSR Routing", "India (Rajahmundry, Andhra Pradesh)",
     "aplinvestorrelations@andhrapaper.com", "", "https://andhrapaper.com/", "Leading integrated paper & pulp manufacturer running Andhra Paper Foundation CSR in education and community health.", 87,
     "https://andhrapaper.com/investor-contacts/", "Andhra Paper CSR Team", "Attention: Andhra Paper CSR — Child Education, Nutrition & Hygiene (UP)",
     "Andhra Paper's commitment to community development and education aligns closely with our Education For All notebook & learning-kit drives in Kanpur, UP."),
    ("NPF-691", "Orient Bell CSR", "Orient Bell Limited", "Investor Relations / CSR Routing", "India (New Delhi)",
     "investor@orientbell.com", "", "https://www.orientbell.com/", "Leading Indian tile brand (Orientbell Tiles) executing Schedule VII CSR in education, sanitation, and welfare.", 86,
     "https://www.orientbell.com/investor", "Orient Bell CSR Team", "Attention: Orient Bell CSR — Child Education, Hygiene & Food Relief (UP)",
     "Given Orient Bell's strong presence across North India, we would welcome routing this brief introduction to your CSR team regarding our work in Kanpur, UP."),
    ("NPF-692", "Indo Count Industries CSR", "Indo Count Industries Limited", "Investor Relations / CSR Routing", "India (Mumbai / Kolhapur, Maharashtra)",
     "icilinvestors@indocount.com", "", "https://www.indocount.com/", "Global home textiles leader running Indo Count Foundation CSR in education, healthcare, and women's empowerment.", 88,
     "https://www.indocount.com/images/investor/37th-AGM-Notice-2025-26.pdf", "Indo Count CSR Team", "Attention: Indo Count CSR — Women's Hygiene, Education & Nutrition (UP)",
     "Indo Count Foundation's active work in healthcare, education, and women's empowerment aligns closely with our grassroots programmes in Kanpur, UP."),
    ("NPF-693", "Himatsingka Seide CSR", "Himatsingka Seide Limited", "Investor Relations / CSR Routing", "India (Bengaluru, Karnataka)",
     "investors@himatsingka.com", "", "https://www.himatsingka.com/", "Vertically integrated global textile major executing Schedule VII CSR in education, health, and community welfare.", 86,
     "https://www.himatsingka.com/investors", "Himatsingka Seide CSR Team", "Attention: Himatsingka CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-694", "S.P. Apparels CSR", "S.P. Apparels Limited", "Corporate / CSR Routing", "India (Tirupur, Tamil Nadu)",
     "spindia@s-p-apparels.com", "", "https://www.s-p-apparels.com/", "Leading listed apparel exporter with large women workforce deploying Schedule VII CSR in women's health and education.", 86,
     "https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/05092024/f75a72ab-19bb-4797-9eb0-b380cb7c02a4.pdf", "S.P. Apparels CSR Team", "Attention: S.P. Apparels CSR — Women's Hygiene, Education & Nutrition (UP)",
     "S.P. Apparels' commitment to women's welfare strongly resonates with our menstrual hygiene, nutrition, and child education drives in Kanpur, Uttar Pradesh."),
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
            "Follow-up Date": "2027-01-08",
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
    build_batch(34, BATCH_34)
    build_batch(35, BATCH_35)
    print("DONE! Both Batch 34 (NPF-655..674) and Batch 35 (NPF-675..694) built cleanly.")
