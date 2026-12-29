import csv
import json
from pathlib import Path

BASE_DIR = Path(r"d:\donner")
BATCH_DIR = BASE_DIR / "batches"
BATCH_DIR.mkdir(exist_ok=True)
MASTER_CSV = BASE_DIR / "nayepankh_donor_pipeline.csv"
B6_CSV = BATCH_DIR / "batch_06_prospects.csv"
B6_DRAFTS_MD = BATCH_DIR / "batch_06_email_drafts.md"
SCRATCH = Path(r"C:\Users\PC\.gemini\antigravity\brain\00d9623e-3c07-4aae-b038-587777007b8e\scratch\gmail_bodies_b6")
SCRATCH.mkdir(parents=True, exist_ok=True)
SHEET_PAYLOAD = SCRATCH / "sheet_batch06_payload.json"
MANIFEST = SCRATCH / "manifest.json"

with MASTER_CSV.open(encoding="utf-8-sig") as f:
    existing_rows = list(csv.DictReader(f))

existing_ids = {r["ID"].strip().upper() for r in existing_rows}
existing_emails = {r["Email"].strip().lower() for r in existing_rows}
existing_names = {r["Name"].strip().lower() for r in existing_rows}
headers = list(existing_rows[0].keys())

BLOCKLIST = [
    "baif", "mmtc", "engineers india", "concor", "hpcl", "indianoil", "ongc",
    "ptc india", "gail", "idfc first", "linde india", "pernod ricard", "glenmark",
    "infosys", "anil agarwal", "nand ghar", "vedanta", "mahendra foundation",
    "bangur impact", "shree cement", "urvi ashok piramal", "jindal", "bajaj",
    "godrej", "eicher", "tata trusts", "reliance foundation", "mazumdar shaw",
]

PROSPECTS_B6 = [
    ("NPF-101", "Flipkart Foundation Team", "Flipkart Foundation", "Corporate CSR Foundation", "India (Bengaluru, Karnataka)", "flipkartfoundation@flipkart.com", "", "Not verified in search - lookup manually", "https://www.flipkartfoundation.org/", "Focuses on education, skilling, rural women's empowerment, menstrual hygiene, and community welfare.", (30, 29, 20, 9, 8), "https://www.flipkartfoundation.org/", "Dear Flipkart Foundation Team,", "Alignment in Menstrual Hygiene, Women's Welfare & Education — NayePankh Foundation (UP)", "Flipkart Foundation's focus on menstrual hygiene, rural women's empowerment, and education directly aligns with all three pillars of our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-102", "Paytm Foundation Team", "Paytm Foundation (One97 Communications)", "Corporate CSR Foundation (Noida HQ)", "India (Noida, Uttar Pradesh)", "contact@paytmfoundation.org", "", "Not verified in search - lookup manually", "https://paytmfoundation.org/", "Noida UP-based CSR arm supporting quality education, health, women's empowerment, and skilling.", (29, 28, 19, 10, 9), "https://paytmfoundation.org/ | https://paytm.com/", "Dear Paytm Foundation Team,", "Grassroots Education, Women's Health & Food Relief in UP — NayePankh Foundation", "As a fellow Uttar Pradesh nonprofit, we admire Paytm Foundation's commitment to quality education, health, and women's empowerment across communities."),
    ("NPF-103", "IndiGoReach CSR Team", "IndiGo (InterGlobe Aviation Ltd)", "CSR Programme (IndiGoReach)", "India (Gurugram, Haryana)", "IndiGoReach@goIndiGo.in", "", "Not verified in search - lookup manually", "https://www.goindigo.in/", "Flagship CSR initiative investing in children's education, women's empowerment, and health across India.", (29, 27, 20, 10, 9), "https://www.goindigo.in/", "Dear IndiGoReach CSR Team,", "Supporting Children's Education, Women's Hygiene & Food Relief — NayePankh Foundation (UP)", "IndiGoReach's focus on children's education, women's empowerment, and community health resonates closely with our ongoing grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-104", "Schneider Electric India Foundation", "Schneider Electric India Foundation (SEIF)", "Dedicated CSR Proposal Desk", "India (Bengaluru / Gurugram)", "SchneiderCSR.SEIF@se.com", "", "Not verified in search - lookup manually", "https://seifoundation.se.com/", "Dedicated CSR collaboration email for education, youth skilling, and community relief initiatives.", (29, 26, 20, 10, 9), "https://seifoundation.se.com/ | https://www.se.com/ | https://csrbox.org/", "Dear Schneider Electric India Foundation Team,", "Collaboration Inquiry — Education, Women's Health & Food Relief (NayePankh Foundation, UP)", "Schneider Electric India Foundation's commitment to education and inclusive community development closely mirrors our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-105", "GMR Varalakshmi Foundation", "GMR Varalakshmi Foundation (GMRVF)", "Corporate CSR Foundation (New Delhi)", "India (New Delhi, Delhi)", "GMRVF.communication@gmrgroup.in", "info@gmrgroup.in", "Not verified in search - lookup manually", "https://www.gmrgroup.com/", "Runs education, health, hygiene & sanitation, empowerment, and livelihood initiatives across India.", (29, 28, 19, 9, 9), "https://www.gmrgroup.com/ | https://csrbox.org/", "Dear GMR Varalakshmi Foundation Team,", "Grassroots Education, Hygiene & Nutrition Outreach — NayePankh Foundation (Kanpur, UP)", "GMR Varalakshmi Foundation's pillars of education, health, hygiene, and sanitation directly align with our community-led drives in Kanpur, Uttar Pradesh."),
    ("NPF-106", "Essar Foundation Team", "Essar Foundation", "Corporate CSR Foundation", "India (Mumbai, Maharashtra)", "info@foundation.essar.org", "info@essar.org", "Not verified in search - lookup manually", "https://essar.org/", "Supports education, healthcare & sanitation, women's empowerment, and community livelihoods.", (29, 27, 19, 9, 9), "https://essar.org/ | https://www.essar.com/", "Dear Essar Foundation Team,", "Community Education, Sanitation & Food Relief — NayePankh Foundation (Kanpur, UP)", "Essar Foundation's focus on education, healthcare and sanitation, and women's empowerment closely matches our grassroots initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-107", "Swiggy Sustainability Team", "Swiggy Limited", "Sustainability & ESG Desk", "India (Bengaluru, Karnataka)", "sustainability@swiggy.in", "secretarial@swiggy.in", "Not verified in search - lookup manually", "https://www.swiggy.com/", "Focuses on hunger/food-distribution relief networks and women's empowerment (She The Change).", (27, 29, 19, 9, 8), "https://www.swiggy.com/", "Dear Swiggy Sustainability and Impact Team,", "Food Relief, Women's Empowerment & Child Education — NayePankh Foundation (Kanpur, UP)", "Swiggy's initiatives supporting hunger relief and women's empowerment (She The Change) resonate deeply with our dignified Food For All, education, and menstrual hygiene drives in Kanpur."),
    ("NPF-108", "Nykaa CSR & Secretarial Desk", "Nykaa (FSN E-Commerce Ventures Ltd)", "Corporate Secretarial & CSR Routing", "India (Mumbai, Maharashtra)", "nykaacompanysecretary@nykaa.com", "", "Not verified in search - lookup manually", "https://www.nykaa.com/", "CSR initiatives cover women's empowerment, education, skilling, and healthcare access.", (26, 27, 19, 8, 8), "https://www.nykaa.com/", "Dear Nykaa CSR Team,", "Attention: CSR Team — Women's Health, Education & Food Relief (NayePankh Foundation, UP)", "Nykaa's commitment to women's empowerment, education, and healthcare access strongly reflects our menstrual hygiene, child education, and food-relief programmes in Kanpur."),
    ("NPF-109", "Alembic CSR Foundation Team", "Alembic Group / Alembic CSR Foundation", "Corporate CSR Arm", "India (Vadodara, Gujarat)", "infoal@alembic.co.in", "alembic@alembic.co.in", "Not verified in search - lookup manually", "https://www.alembiclimited.com/", "Drives health (Vikas Arogya Kendra), education, and women's livelihood (Pink Auto) programmes.", (28, 27, 18, 9, 9), "https://www.alembiclimited.com/ | https://www.alembicpharmaceuticals.com/ | https://csrbox.org/", "Dear Alembic CSR Foundation Team,", "Grassroots Health, Women's Welfare & Education — NayePankh Foundation (Kanpur, UP)", "Alembic CSR Foundation's initiatives in community healthcare, education, and women's empowerment closely align with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-110", "Kalpataru Foundation Team", "Kalpataru Group / Kalpataru Foundation", "Corporate CSR Foundation", "India (Mumbai, Maharashtra)", "kalpatarufoundation20@gmail.com", "info@kalpataruprojects.com", "Not verified in search - lookup manually", "https://www.kalpataru.com/", "Explicitly runs menstrual hygiene management, school sanitation blocks, and education enhancement.", (28, 29, 18, 8, 8), "https://www.kalpataru.com/ | https://kalpatarufoundation.co.in/", "Dear Kalpataru Foundation Team,", "Menstrual Hygiene, School Education & Food Relief — NayePankh Foundation (Kanpur, UP)", "Kalpataru's CSR work in menstrual hygiene management, school sanitation, and education enhancement closely mirrors our grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-111", "Harendra Godambe / Kirloskar CSR", "S. L. Kirloskar CSR Foundation / Kirloskar Group", "Foundation Administration", "India (Pune, Maharashtra)", "harendra.godambe@kirloskar.com", "info@kirloskar.com", "Not verified in search - lookup manually", "https://www.kirloskarlimitless.com/", "Supports education, health & hygiene, women's empowerment, and vocational skills.", (27, 26, 19, 8, 9), "https://www.kirloskarlimitless.com/ | https://www.zaubacorp.com/", "Dear Mr. Godambe and Kirloskar CSR Team,", "Attention: S. L. Kirloskar CSR Foundation — Education, Hygiene & Food Relief (UP)", "Kirloskar's focus on education, health and hygiene, and women's empowerment resonates strongly with our community initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-112", "Dhenuka Srinivasan / ABB India Fdn", "ABB India Foundation", "Sustainability & CSR Contact", "India (Bengaluru, Karnataka)", "dhenuka.srinivasan@in.abb.com", "vimal.ss@in.abb.com", "Not verified in search - lookup manually", "https://new.abb.com/india", "Prioritizes primary/secondary education, healthcare infrastructure, and women/youth skilling.", (28, 25, 20, 9, 9), "https://new.abb.com/india", "Dear Dhenuka and ABB India Foundation Team,", "Education, Women's Health & Food Relief Alignment — NayePankh Foundation (Kanpur, UP)", "ABB India Foundation's commitment to education, community healthcare, and uplifting women and youth closely matches our ongoing field work in Kanpur, Uttar Pradesh."),
    ("NPF-113", "Honeywell Hometown Solutions India Fdn", "Honeywell Hometown Solutions India Foundation", "Corporate Secretarial / CSR Routing", "India (New Delhi, Delhi)", "indiacorporatesecretarial@honeywell.com", "", "Not verified in search - lookup manually", "https://www.honeywell.com/", "Focuses on STEM education, digital learning, upskilling women/youth, and community healthcare.", (28, 25, 19, 8, 8), "https://www.honeywell.com/ | https://www.zaubacorp.com/", "Dear Honeywell Hometown Solutions India Foundation Team,", "Attention: HHSIF CSR Team — Education, Health & Women's Hygiene (NayePankh Foundation)", "HHSIF's commitment to education, women and youth development, and community healthcare strongly resonates with our local programmes in Kanpur, Uttar Pradesh."),
    ("NPF-114", "InterGlobe Foundation Team", "InterGlobe Foundation", "Corporate Philanthropic Arm", "India (Gurugram, Haryana)", "contact@interglobe.com", "", "Not verified in search - lookup manually", "https://www.interglobe.com/", "Philanthropic arm of InterGlobe Enterprises supporting broader social, livelihood, and heritage programmes.", (28, 24, 19, 8, 8), "https://www.interglobe.com/", "Dear InterGlobe Foundation Team,", "Attention: InterGlobe Foundation — Education, Food Relief & Women's Hygiene (UP)", "InterGlobe Foundation's commitment to social development across India inspires me to introduce NayePankh Foundation's dignified meal, education, and hygiene drives in Kanpur."),
    ("NPF-115", "AM/NS India CSR Team", "ArcelorMittal Nippon Steel India", "Corporate Communications & CSR Routing", "India (Hazira / Mumbai)", "contact@amns.in", "", "Not verified in search - lookup manually", "https://www.amns.in/", "Drives community development, education, and child health initiatives across India.", (27, 25, 19, 7, 8), "https://www.amns.in/", "Dear AM/NS India CSR Team,", "Attention: CSR Team — Child Education, Health & Food Relief (NayePankh Foundation, UP)", "AM/NS India's community development focus on education and health aligns well with our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-116", "Shapoorji Pallonji CSR Team", "Shapoorji Pallonji Group", "Corporate Reception & CSR Routing", "India (Mumbai, Maharashtra)", "recep.spogl@shapoorji.com", "", "Not verified in search - lookup manually", "https://www.shapoorjipallonji.com/", "Focuses on education, healthy living (healthcare, nutrition, sanitation/hygiene), and inclusion.", (28, 26, 19, 6, 7), "https://www.shapoorjipallonji.com/ | https://www.shapoorji.in/", "Dear Shapoorji Pallonji CSR Team,", "Attention: CSR Team — Education, Nutrition & Sanitation (NayePankh Foundation, UP)", "Shapoorji Pallonji's focus on healthy living, nutrition, sanitation, and education mirrors all three pillars of our community work in Kanpur, Uttar Pradesh."),
    ("NPF-117", "Swastika Mukherjee / Thermax Fdn", "Thermax Foundation (Thermax Ltd)", "Corporate Communications (CSR Routing)", "India (Pune, Maharashtra)", "swastika.mukherjee@thermaxglobal.com", "cservice@thermaxglobal.com", "Not verified in search - lookup manually", "https://www.thermaxglobal.com/csr/", "Chaired by Anu Aga; heavily invests in primary/secondary education for underprivileged children and community welfare.", (29, 25, 18, 7, 7), "https://www.thermaxglobal.com/ | https://idronline.org/", "Dear Ms. Mukherjee and Thermax Foundation Team,", "Attention: Thermax Foundation — Underprivileged Education, Nutrition & Hygiene (UP)", "Thermax Foundation's dedicated leadership in educating underprivileged children closely resonates with our grassroots initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-118", "Torrent Pharmaceuticals CSR Team", "Torrent Pharmaceuticals Limited", "Legal / CS & CSR Routing", "India (Ahmedabad, Gujarat)", "maheshagrawal@torrentpharma.com", "", "Not verified in search - lookup manually", "https://www.torrentpharma.com/", "Supports community healthcare, education enhancement, and social care initiatives.", (26, 25, 18, 7, 8), "https://www.torrentpharma.com/", "Dear Mr. Agrawal and Torrent Pharma CSR Team,", "Attention: CSR Committee — Community Health, Education & Food Relief (UP)", "Torrent Pharmaceuticals' commitment to community healthcare and education aligns closely with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-119", "MRF Limited CSR Team", "MRF Limited", "Investor / Corporate Desk Routing", "India (Chennai, Tamil Nadu)", "mrfshare@mrfmail.com", "", "Not verified in search - lookup manually", "https://www.mrftyres.com/", "CSR covers education, healthcare, sanitation & hygiene, and livelihood enhancement.", (25, 25, 19, 6, 8), "https://www.mrftyres.com/ | https://www.nseindia.com/", "Dear MRF Limited CSR Team,", "Attention: CSR Team — Education, Hygiene & Food Relief (NayePankh Foundation, UP)", "MRF's CSR initiatives in education, healthcare, and sanitation closely complement our community drives serving families in Kanpur, Uttar Pradesh."),
    ("NPF-120", "SpiceJet CSR Team", "SpiceJet Limited", "Corporate / Investor Relations Routing", "India (Gurugram, Haryana)", "investors@spicejet.com", "", "Not verified in search - lookup manually", "https://www.spicejet.com/", "Delhi NCR airline with community relief and outreach footprint.", (21, 22, 16, 7, 8), "https://www.spicejet.com/", "Dear SpiceJet CSR and Communications Team,", "Attention: CSR Team — Community Food Relief, Education & Women's Hygiene (UP)", "I wanted to respectfully introduce NayePankh Foundation's grassroots food-relief, child education, and menstrual hygiene drives in Kanpur, Uttar Pradesh, for any potential community support."),
]

def build_body(greeting, hook):
    return f"""{greeting}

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
+91 9142841324 | https://nayepankh.com/
"""

b6_rows, sheet_values, gmail_manifest = [], [], []
md_sections = ["# NayePankh Foundation — Batch 06 Personalised Email Drafts (India)", "", "---"]
counts = {"HOT": 0, "WARM": 0, "LOW": 0}

for idx, p in enumerate(PROSPECTS_B6, start=1):
    pid, name, company, position, country, email, cc, linkedin, website, evidence, scores, sources, greeting, subject, hook = p
    combined = f"{name} {company}".lower()
    for blk in BLOCKLIST:
        assert blk not in combined, f"BLOCKLIST HIT ({blk}) in {pid}: {company}"
    assert pid.upper() not in existing_ids, f"Duplicate ID: {pid}"
    assert email.lower() not in existing_emails, f"Duplicate email: {email}"
    assert name.lower() not in existing_names, f"Duplicate name: {name}"

    existing_ids.add(pid.upper())
    existing_emails.add(email.lower())
    existing_names.add(name.lower())

    total = sum(scores)
    priority = "HOT" if total >= 80 else ("WARM" if total >= 60 else "LOW")
    counts[priority] += 1

    body = build_body(greeting, hook)
    body_file = SCRATCH / f"{pid}.md"
    body_file.write_text(body, encoding="utf-8")

    gmail_manifest.append({"id": pid, "to": email, "cc": cc, "subject": subject, "body_file": str(body_file)})
    md_sections.extend(["", f"## {idx}. {pid} — {name} ({company}) | Score: {total} | {priority}", f"- **To:** `{email}`" + (f" | **CC:** `{cc}`" if cc else ""), f"- **Subject:** {subject}", "", body.strip(), "", "---"])

    row_dict = {
        "ID": pid, "Name": name, "Company": company, "Position": position, "Country": country,
        "Email": email, "LinkedIn": linkedin, "Website": website, "Charity Evidence": evidence,
        "Lead Score": str(total), "Priority": priority, "Research Sources": sources, "Email Draft": body.strip(),
        "Contact Status": "Draft Ready - Auto-Send Authorized", "Date Contacted": "", "Follow-up Date": "",
        "Response": "", "Donation Status": "Not Contacted",
    }
    b6_rows.append(row_dict)
    sheet_values.append([row_dict[h] for h in headers])

with B6_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(b6_rows)

with MASTER_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(existing_rows + b6_rows)

B6_DRAFTS_MD.write_text("\n".join(md_sections), encoding="utf-8")
MANIFEST.write_text(json.dumps(gmail_manifest, indent=2, ensure_ascii=False), encoding="utf-8")

SHEET_PAYLOAD.write_text(json.dumps([{"op": "write", "range": "DonorPipeline!A102:R121", "data": sheet_values}], indent=2, ensure_ascii=False), encoding="utf-8")
print(f"SUCCESS: Batch 06 built ({len(b6_rows)} rows), Master CSV now {len(existing_rows) + len(b6_rows)} rows")
print(f"Batch 06 breakdown: {counts}")
