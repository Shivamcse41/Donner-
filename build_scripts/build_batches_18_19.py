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

BATCH_18 = [
    ("NPF-341", "Suzlon Foundation / CSR Team", "Suzlon Energy Limited", "Dedicated CSR Foundation Email", "India (Pune, Maharashtra)",
     "csr@suzlon.com", "", "https://www.suzlon.com/", "Suzlon Foundation drives education, healthcare, sanitation, and women's empowerment.", 96,
     "https://suzlonfoundation.org/", "Suzlon Foundation & CSR Team", "Attention: Suzlon Foundation — Education, Health & Women's Hygiene (UP)",
     "Suzlon Foundation's deep commitment to education, healthcare, and women's empowerment aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-342", "Sustainability & CSR (Siemens India)", "Siemens Limited", "Sustainability Reporting Contact", "India (Mumbai, Maharashtra)",
     "as.subramaniyan@siemens.com", "", "https://www.siemens.com/in/en.html", "Siemens India CSR focuses on education, healthcare, sanitation, and community welfare.", 94,
     "https://www.siemens.com/", "Siemens India Sustainability & CSR Team", "Attention: Siemens India CSR — Child Education, Health & Hygiene (UP)",
     "Siemens' CSR investments in education, healthcare, and inclusive communities closely complement our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-343", "CSR & Secretarial (GIC Re)", "General Insurance Corporation of India (GIC Re)", "Corporate Secretarial & CSR Routing", "India (Mumbai, Maharashtra)",
     "cs.gic@gicre.in", "info@gicre.in", "https://www.gicre.in/", "Major PSU reinsurer funding healthcare, nutrition, child education, and women's welfare.", 92,
     "https://www.gicre.in/", "GIC Re CSR Team", "Attention: GIC Re CSR Team — Food Relief, Child Education & Hygiene (UP)",
     "GIC Re's PSU CSR commitment to healthcare, nutrition, and education resonates closely with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-344", "Corporate Comms / STF (Sterlite Tech)", "Sterlite Technologies Limited (STL)", "Corporate Comms / Foundation Routing", "India (Pune, Maharashtra)",
     "stl.communications@stl.tech", "", "https://www.stl.tech/", "Sterlite Technologies Foundation leads women's empowerment, health, and education initiatives.", 93,
     "https://www.stl.tech/", "Sterlite Technologies Foundation & CSR Team", "Attention: STL Foundation — Women's Empowerment, Health & Education (UP)",
     "Sterlite Technologies Foundation's focus on women's empowerment, health, and education strongly mirrors our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-345", "Investor & Corporate Desk (Hitachi Energy)", "Hitachi Energy India Limited", "Official Corporate Routing", "India (Bengaluru, Karnataka)",
     "investors@hitachienergy.com", "", "https://www.hitachienergy.com/in/en", "Supports STEM/child education, healthcare, sanitation, and women's welfare.", 90,
     "https://www.hitachienergy.com/", "Hitachi Energy India CSR Team", "Attention: Hitachi Energy India CSR — Education, Health & Hygiene (UP)",
     "Hitachi Energy's commitment to community education and sustainable well-being aligns well with our work in Kanpur, Uttar Pradesh."),
    ("NPF-346", "Secretarial & Compliance (GE Vernova T&D)", "GE Vernova T&D India Limited", "Corporate Secretarial Routing", "India (Noida, Uttar Pradesh)",
     "secretarial.compliance@gevernova.com", "", "https://www.gevernova.com/", "Noida, UP-based energy leader supporting education, healthcare, and women's welfare.", 92,
     "https://www.gevernova.com/", "GE Vernova T&D India CSR Team", "UP CSR Collaboration: Child Education, Nutrition & Hygiene (Kanpur)",
     "With GE Vernova T&D's presence in Uttar Pradesh, your CSR commitment to education and community welfare complements our work in Kanpur, UP."),
    ("NPF-347", "Compliance & Secretarial (Apar Industries)", "Apar Industries Limited", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "com.sec@apar.com", "", "https://apar.com/", "Supports education, nutrition, preventive health, and women's empowerment.", 88,
     "https://apar.com/", "Apar Industries CSR Team", "Attention: Apar Industries CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-348", "Corporate Desk (KEC International)", "KEC International Limited (RPG)", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "kecindia@kecrpg.com", "", "https://www.kecrpg.com/", "Supports education, health, women's empowerment, and community hygiene.", 89,
     "https://www.kecrpg.com/", "KEC International CSR Team", "Attention: KEC International CSR — Education, Health & Women's Hygiene (UP)",
     "KEC's CSR commitment to education and community well-being resonates closely with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-349", "Investor & Corporate Desk (Inox Wind)", "Inox Wind Limited (INOXGFL)", "Official Corporate Routing", "India (Noida, Uttar Pradesh)",
     "investors.iwl@inoxwind.com", "", "https://www.inoxwind.com/", "Noida, UP-based renewable energy leader supporting education, healthcare, and rural welfare.", 91,
     "https://www.inoxwind.com/", "Inox Wind / INOXGFL CSR Team", "UP CSR Collaboration: Education, Health & Food Relief (Kanpur)",
     "As a Noida, Uttar Pradesh-based leader, Inox Wind's CSR focus on education and healthcare aligns closely with our active drives in Kanpur, UP."),
    ("NPF-350", "Company Secretary (BEML)", "BEML Limited", "Corporate Secretarial Routing", "India (Bengaluru, Karnataka)",
     "cs@beml.co.in", "", "https://www.bemlindia.in/", "Defence PSU supporting child education, healthcare, sanitation, and nutrition.", 89,
     "https://www.bemlindia.in/", "BEML CSR Team", "Attention: BEML CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "BEML's PSU CSR investments in education, healthcare, and nutrition closely complement our ongoing programmes in Kanpur, Uttar Pradesh."),
    ("NPF-351", "Company Secretary (ACE Cranes)", "Action Construction Equipment Ltd (ACE)", "Corporate Secretarial Routing", "India (Faridabad, Haryana)",
     "cs@ace-cranes.com", "", "https://www.ace-cranes.com/", "North India engineering leader funding education, healthcare, and women's welfare.", 88,
     "https://www.ace-cranes.com/", "ACE Limited CSR Team", "Attention: ACE CSR Team — Child Education, Health & Food Relief (UP)",
     "ACE's focus on community welfare and education across North India aligns nicely with our active work in Kanpur, Uttar Pradesh."),
    ("NPF-352", "Corporate Desk (Elgi Equipments)", "Elgi Equipments Limited", "Official Corporate Contact", "India (Coimbatore, Tamil Nadu)",
     "enquiry@elgi.com", "", "https://www.elgi.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 87,
     "https://www.elgi.com/", "Elgi Equipments CSR Team", "Attention: Elgi CSR Team — Education, Health & Women's Hygiene (UP)",
     "Elgi's CSR dedication to education and community well-being resonates well with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-353", "Corporate Desk (Carborundum Universal)", "Carborundum Universal Limited (CUMI)", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "cumigeneral@cumi.murugappa.com", "", "https://www.cumi-murugappa.com/", "Supports education, healthcare, nutrition, and community welfare.", 88,
     "https://www.cumi-murugappa.com/", "CUMI CSR Team", "Attention: CUMI CSR Team — Child Education, Health & Food Relief (UP)",
     "CUMI's commitment to education and community welfare aligns closely with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-354", "Corporate Comms (Timken India)", "Timken India Limited", "Corporate Communications Desk", "India (Bengaluru, Karnataka)",
     "timkenindia@timken.com", "", "https://www.timken.com/en-in/", "Supports education, community health, sanitation, and women's empowerment.", 88,
     "https://www.timken.com/", "Timken India CSR Team", "Attention: Timken India CSR — Child Education, Hygiene & Food Relief (UP)",
     "Timken India's focus on community education and health aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-355", "Secretarial Desk (Grindwell Norton)", "Grindwell Norton Ltd (Saint-Gobain)", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "sharecmpt.gno@saint-gobain.com", "", "https://www.grindwellnorton.co.in/", "Saint-Gobain India Foundation supports child education, nutrition, and hygiene.", 89,
     "https://www.grindwellnorton.co.in/", "Grindwell Norton & Saint-Gobain CSR Team", "Attention: Saint-Gobain / Grindwell CSR — Education & Hygiene (UP)",
     "Saint-Gobain's focus on underprivileged children's education and well-being closely mirrors our ongoing work in Kanpur, Uttar Pradesh."),
    ("NPF-356", "Registered Office (Graphite India)", "Graphite India Limited", "Official Corporate Contact", "India (Kolkata, West Bengal)",
     "gilro@graphiteindia.com", "", "https://www.graphiteindia.com/", "Supports education, healthcare, nutrition, and women's welfare.", 87,
     "https://www.graphiteindia.com/", "Graphite India CSR Team", "Attention: Graphite India CSR — Child Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-357", "Compliance Contact (HEG Limited)", "HEG Limited (LNJ Bhilwara Group)", "Company Secretary / Compliance", "India (Noida, Uttar Pradesh)",
     "narender.jain@lnjbhilwara.com", "", "https://hegltd.com/", "Noida, UP-based group funding education, healthcare, sanitation, and women's welfare.", 91,
     "https://hegltd.com/", "Mr. Jain and HEG / LNJ Bhilwara CSR Team", "UP CSR Collaboration: Child Education, Health & Food Relief (Kanpur)",
     "With HEG's corporate base in Uttar Pradesh, your group's CSR focus on education and health aligns closely with our active drives in Kanpur, UP."),
    ("NPF-358", "Corporate Desk (Lakshmi Machine Works)", "Lakshmi Machine Works Limited (LMW)", "Official Corporate Contact", "India (Coimbatore, Tamil Nadu)",
     "info@lmw.co.in", "", "https://www.lmwglobal.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 87,
     "https://www.lmwglobal.com/", "LMW CSR Team", "Attention: LMW CSR Team — Child Education, Health & Women's Hygiene (UP)",
     "I am writing from NayePankh Foundation to share our grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-359", "Corporate Desk (Gujarat Fluorochemicals)", "Gujarat Fluorochemicals Limited (GFL)", "Official Corporate Contact", "India (Noida, Uttar Pradesh)",
     "contact@gfl.co.in", "", "https://www.gfl.co.in/", "Noida, UP corporate office funding education, healthcare, and women's empowerment.", 91,
     "https://www.gfl.co.in/", "GFL CSR Team", "UP CSR Collaboration: Education, Health & Women's Hygiene (Kanpur)",
     "With GFL's corporate headquarters in Uttar Pradesh, your CSR commitment to education and healthcare aligns well with our work in Kanpur, UP."),
    ("NPF-360", "Corporate Desk (Vinati Organics)", "Vinati Organics Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "vinati@vinatiorganics.com", "", "https://vinatiorganics.com/", "Supports education, healthcare, sanitation, and women's welfare.", 88,
     "https://vinatiorganics.com/", "Vinati Organics CSR Team", "Attention: Vinati Organics CSR — Child Education, Health & Hygiene (UP)",
     "Vinati Organics' CSR commitment to education, sanitation, and healthcare resonates well with our active programmes in Kanpur, Uttar Pradesh."),
]

BATCH_19 = [
    ("NPF-361", "Corporate Desk (Star Health Insurance)", "Star Health and Allied Insurance Co Ltd", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "info@starhealth.in", "", "https://www.starhealth.in/", "Health insurer funding preventive healthcare, hygiene, nutrition, and education.", 89,
     "https://www.starhealth.in/", "Star Health CSR Team", "Attention: Star Health CSR — Women's Hygiene, Health & Education (UP)",
     "Star Health's mission in healthcare access strongly complements our menstrual hygiene, nutrition, and child education drives in Kanpur, Uttar Pradesh."),
    ("NPF-362", "Support & Routing (Niva Bupa)", "Niva Bupa Health Insurance Co Ltd", "Official Corporate Routing Desk", "India (New Delhi, Delhi)",
     "support@nivabupa.com", "", "https://www.nivabupa.com/", "Health insurer supporting preventive health, hygiene, and community welfare.", 87,
     "https://www.nivabupa.com/", "Niva Bupa CSR Team", "Attention: Niva Bupa CSR — Preventive Health, Hygiene & Education (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots women's health, child education, and food-relief drives in Kanpur, Uttar Pradesh."),
    ("NPF-363", "Corporate Routing (Go Digit Insurance)", "Go Digit General Insurance Limited", "Official Corporate Contact", "India (Pune / Bengaluru)",
     "hello@godigit.com", "", "https://www.godigit.com/", "Supports education, healthcare, nutrition, and community welfare.", 87,
     "https://www.godigit.com/", "Go Digit CSR Team", "Attention: Go Digit CSR Team — Child Education, Health & Food Relief (UP)",
     "I am reaching out to share NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-364", "Corporate Support (UTI AMC)", "UTI Asset Management Company Ltd", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "service@uti.co.in", "", "https://www.utimf.com/", "Supports education, healthcare, nutrition, and women's empowerment.", 87,
     "https://www.utimf.com/", "UTI AMC CSR Team", "Attention: UTI AMC CSR Team — Child Education, Health & Hygiene (UP)",
     "UTI AMC's CSR focus on education and community well-being aligns well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-365", "Compliance Desk (CAMS)", "Computer Age Management Services Ltd (CAMS)", "Corporate Compliance Routing", "India (Chennai, Tamil Nadu)",
     "sec@camsonline.com", "", "https://www.camsonline.com/", "Supports education, healthcare, sanitation, and women's welfare.", 87,
     "https://www.camsonline.com/", "CAMS CSR Team", "Attention: CAMS CSR Team — Child Education, Health & Food Relief (UP)",
     "CAMS's commitment to education and inclusive community development aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-366", "Corporate Desk (Sun TV Network)", "Sun TV Network Limited", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "tvinfo@sunnetwork.in", "", "https://www.suntv.in/", "Major media network supporting education, healthcare, and food relief.", 86,
     "https://www.suntv.in/", "Sun TV Network CSR Team", "Attention: Sun TV CSR Team — Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-367", "Brand & Corp Desk (Saregama India)", "Saregama India Limited (RPSG)", "Corporate Feedback & Routing", "India (Kolkata, West Bengal)",
     "feedback@saregama.com", "", "https://www.saregama.com/", "Supports education, community welfare, and youth empowerment.", 85,
     "https://www.saregama.com/", "Saregama CSR Team", "Attention: Saregama CSR Team — Child Education, Health & Hygiene (UP)",
     "I am reaching out to share NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-368", "Investor & Corp Desk (Zee Entertainment)", "Zee Entertainment Enterprises Ltd", "Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "zeel.investorrelations@zee.com", "", "https://www.zee.com/", "Supports education, healthcare, nutrition, and women's empowerment.", 87,
     "https://www.zee.com/", "Zee Entertainment CSR Team", "Attention: Zee CSR Team — Child Education, Health & Women's Hygiene (UP)",
     "Zee's commitment to education and women's empowerment resonates well with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-369", "Company Secretary (Shoppers Stop)", "Shoppers Stop Limited", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "company.secretary@shoppersstop.com", "", "https://www.shoppersstop.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 87,
     "https://www.shoppersstop.com/", "Shoppers Stop CSR Team", "Attention: Shoppers Stop CSR — Education, Health & Women's Hygiene (UP)",
     "Shoppers Stop's community focus on women's welfare and education aligns closely with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-370", "Corporate Desk (Campus Activewear)", "Campus Activewear Limited", "Investor & Corporate Routing", "India (New Delhi, Delhi)",
     "investors@campusshoes.com", "", "https://www.campusactivewear.com/", "North India consumer brand supporting education, health, and women's welfare.", 87,
     "https://www.campusactivewear.com/", "Campus Activewear CSR Team", "Attention: Campus Activewear CSR — Education, Health & Food Relief (UP)",
     "Campus's North India presence and CSR focus on community welfare align nicely with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-371", "Legal & Secretarial (VIP Industries)", "VIP Industries Limited", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "legal-sec@vipbags.com", "", "https://www.vipindustries.co.in/", "Supports education, healthcare, sanitation, and women's empowerment.", 86,
     "https://www.vipindustries.co.in/", "VIP Industries CSR Team", "Attention: VIP Industries CSR — Child Education, Health & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-372", "Corporate Desk (Safari Industries)", "Safari Industries (India) Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "corporate@safari.in", "", "https://safaribags.com/", "Supports education, healthcare, and community nutrition.", 86,
     "https://safaribags.com/", "Safari Industries CSR Team", "Attention: Safari Industries CSR — Child Education & Food Relief (UP)",
     "I am reaching out to share NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-373", "Corporate Helpdesk (Redington)", "Redington Limited", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "helpdesk@redingtongroup.com", "", "https://redingtongroup.com/", "Foundation for CSR at Redington supports education, health, and women's livelihoods.", 89,
     "https://redingtongroup.com/", "Redington Foundation & CSR Team", "Attention: Redington Foundation — Child Education, Health & Hygiene (UP)",
     "Redington Foundation's dedication to education and community welfare closely complements our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-374", "Corporate Secretarial (Quess Corp)", "Quess Corp Limited", "Corporate Secretarial Routing", "India (Bengaluru, Karnataka)",
     "corporatesecretarial@quessgroup.com", "", "https://www.quesscorp.com/", "CareWorks Foundation drives school education, health, and women's hygiene.", 91,
     "https://www.quesscorp.com/", "CareWorks Foundation & Quess CSR Team", "Attention: CareWorks Foundation / Quess CSR — Education & Hygiene (UP)",
     "CareWorks Foundation's work in education, health, and hygiene strongly mirrors our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-375", "Corporate Desk (Fine Organic)", "Fine Organic Industries Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "info@fineorganics.com", "", "https://www.fineorganics.com/", "Supports education, healthcare, nutrition, and sanitation.", 87,
     "https://www.fineorganics.com/", "Fine Organic CSR Team", "Attention: Fine Organic CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-376", "Corporate Desk (Alkyl Amines)", "Alkyl Amines Chemicals Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "alkyl@alkylamines.com", "", "https://alkylamines.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 87,
     "https://alkylamines.com/", "Alkyl Amines CSR Team", "Attention: Alkyl Amines CSR — Education, Health & Women's Hygiene (UP)",
     "Alkyl Amines' CSR focus on education, sanitation, and healthcare resonates well with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-377", "Compliance Desk (Balaji Amines)", "Balaji Amines Limited", "Corporate Secretarial Routing", "India (Solapur, Maharashtra)",
     "cs@balajiamines.com", "", "https://www.balajiamines.com/", "Supports education, healthcare, sanitation, and community nutrition.", 87,
     "https://www.balajiamines.com/", "Balaji Amines CSR Team", "Attention: Balaji Amines CSR — Child Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-378", "Compliance Contact (Sudarshan Chemical)", "Sudarshan Chemical Industries Limited", "Company Secretary / Compliance", "India (Pune, Maharashtra)",
     "mmvelankar@sudarshan.com", "", "https://www.sudarshan.com/", "SUDHA CSR programme drives women's empowerment, health, hygiene, and education.", 91,
     "https://www.sudarshan.com/", "Mr. Velankar and SUDHA CSR Team", "Attention: SUDHA CSR / Sudarshan — Women's Hygiene & Education (UP)",
     "Sudarshan's SUDHA CSR focus on women's empowerment, hygiene, and education closely mirrors our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-379", "Corporate Desk (Kaynes Technology)", "Kaynes Technology India Limited", "Official Corporate Contact", "India (Mysuru, Karnataka)",
     "info@kaynestechnology.net", "", "https://www.kaynestechnology.co.in/", "Supports education, healthcare, sanitation, and women's welfare.", 87,
     "https://www.kaynestechnology.co.in/", "Kaynes Technology CSR Team", "Attention: Kaynes Technology CSR — Education, Health & Food Relief (UP)",
     "I am writing from NayePankh Foundation to share our grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-380", "Corporate Desk (Syrma SGS)", "Syrma SGS Technology Limited", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "info@syrmasgs.com", "", "https://www.syrmasgs.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 87,
     "https://www.syrmasgs.com/", "Syrma SGS CSR Team", "Attention: Syrma SGS CSR — Child Education, Health & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
]

def main():
    existing = list(csv.DictReader(open(MASTER_CSV, encoding="utf-8-sig")))
    existing_ids = {r["ID"] for r in existing}
    existing_emails = {r["Email"].strip().lower() for r in existing}
    existing_cos = {r["Company"].split("(")[0].strip().lower() for r in existing}

    all_new_rows = []
    sheet_ops = []

    for b_num, start_row, data_list in [(18, 342, BATCH_18), (19, 362, BATCH_19)]:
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
                "ID": pid, "Name": name, "Company": company, "Position": position,
                "Country": country, "Email": email, "LinkedIn": "Not verified in search - lookup manually",
                "Website": website, "Charity Evidence": evidence, "Lead Score": str(score),
                "Priority": prio, "Research Sources": sources, "Email Draft": body,
                "Contact Status": "Draft Ready - Auto-Send Authorized", "Date Contacted": "",
                "Follow-up Date": "", "Response": "", "Donation Status": "Not Contacted",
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

    payload_path = SCRATCH_DIR / "sheet_b18_b19_payload.json"
    payload_path.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"MASTER CSV TOTAL: {len(existing) + len(all_new_rows)} unique rows!")

if __name__ == "__main__":
    main()
