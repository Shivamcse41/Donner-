import csv
import json
from pathlib import Path

BASE_DIR = Path(r"d:\donner")
BATCH_DIR = BASE_DIR / "batches"
BATCH_DIR.mkdir(exist_ok=True)
MASTER_CSV = BASE_DIR / "nayepankh_donor_pipeline.csv"
B5_CSV = BATCH_DIR / "batch_05_prospects.csv"
B5_DRAFTS_MD = BATCH_DIR / "batch_05_email_drafts.md"
B5_REPORT_MD = BATCH_DIR / "batch_05_report.md"
SCRATCH = Path(r"C:\Users\PC\.gemini\antigravity\brain\00d9623e-3c07-4aae-b038-587777007b8e\scratch\gmail_bodies_b5")
SCRATCH.mkdir(parents=True, exist_ok=True)
SHEET_PAYLOAD = SCRATCH / "sheet_batch05_payload.json"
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

PROSPECTS_B5 = [
    ("NPF-081", "Mr. Sanjeev Ranjan", "Welspun Foundation for Health & Knowledge", "Head - CSR (Welspun Group)", "India (Mumbai, Maharashtra)", "Sanjeev_Ranjan@welspun.com", "contact@welspun.com", "Not verified in search - lookup manually", "https://www.welspunfoundation.com/", "Direct named CSR Head overseeing WelShiksha (education), WelSwasthya (health), and WelNetrutva (women empowerment).", (29, 27, 20, 10, 10), "https://www.welspunfoundation.com/ | https://www.welspun.com/ | https://skoch.in/", "Dear Mr. Ranjan,", "Grassroots Education, Women's Health & Food Relief — NayePankh Foundation (Kanpur, UP)", "Welspun Foundation's initiatives—WelShiksha, WelSwasthya, and WelNetrutva—closely reflect the three core programmes our team drives in Kanpur, Uttar Pradesh."),
    ("NPF-082", "Muthoot M. George Foundation CSR", "Muthoot Finance / The Muthoot Group", "Corporate CSR Foundation", "India (New Delhi / Kochi)", "csr@muthoot.com", "", "Not verified in search - lookup manually", "https://www.muthootfoundation.org/", "Dedicated CSR email for Muthoot Group programmes across healthcare, education, livelihoods, and women's empowerment.", (29, 26, 20, 10, 9), "https://www.muthootfoundation.org/ | https://www.muthootcsr.com/", "Dear Muthoot Foundation CSR Team,", "Community Education, Nutrition & Women's Hygiene — NayePankh Foundation (Kanpur, UP)", "Muthoot Group's CSR focus across education, healthcare, and women's empowerment aligns strongly with our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-083", "Manappuram Foundation CSR Head", "Manappuram Foundation (Manappuram Finance)", "CSR Foundation Leadership", "India (Thrissur, Kerala)", "crmhead@manappuramfoundation.org", "crm@manappuramfoundation.org", "Not verified in search - lookup manually", "https://www.manappuramfoundation.org/", "Manappuram Finance's CSR arm supporting quality education, healthcare, skilling, and women's empowerment.", (29, 26, 19, 10, 10), "https://www.manappuramfoundation.org/", "Dear Manappuram Foundation CSR Team,", "Grassroots Education, Women's Health & Food Relief — NayePankh Foundation (UP)", "Manappuram Foundation's work across quality education, healthcare, and women's empowerment mirrors the dignified community drives we lead in Kanpur, Uttar Pradesh."),
    ("NPF-084", "Manipal Foundation Team", "Manipal Foundation (MEMG)", "Corporate Philanthropic Arm", "India (Bengaluru, Karnataka)", "info.manipalfoundation@manipalgroup.com", "", "Not verified in search - lookup manually", "https://www.manipalfoundation.in/", "Drives healthcare, education, vocational skills, and women's empowerment across India.", (29, 26, 19, 10, 9), "https://www.manipalfoundation.in/", "Dear Manipal Foundation Team,", "Alignment in Health, Education & Women's Hygiene — NayePankh Foundation (Kanpur, UP)", "Manipal Foundation's focus on healthcare, education, and women's empowerment strongly resonates with our local grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-085", "Bandhan-Konnagar CSR Team", "Bandhan Bank / Bandhan-Konnagar", "Social Impact & CSR Arm", "India (Kolkata, West Bengal)", "info@bandhan.org", "", "Not verified in search - lookup manually", "https://www.bandhan.org/", "Runs education, health, women's empowerment, and financial inclusion programmes for underserved communities.", (29, 26, 19, 9, 9), "https://www.bandhan.org/ | https://www.bandhan.bank.in/", "Dear Bandhan-Konnagar CSR Team,", "Grassroots Women's Empowerment, Education & Food Relief — NayePankh Foundation", "Bandhan's dedication to empowering women and supporting underserved families in education and health closely matches our community initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-086", "LTIMindtree Foundation Team", "LTIMindtree / Mindtree Foundation", "Corporate CSR Foundation", "India (Bengaluru, Karnataka)", "foundation@mindtree.com", "", "Not verified in search - lookup manually", "https://www.ltimindtree.com/", "Historically Mindtree Foundation supporting education, healthcare & nutrition, women's empowerment, and inclusion.", (29, 27, 19, 9, 8), "https://www.ltm.com/ | https://csrbox.org/ | https://give.do/", "Dear LTIMindtree Foundation Team,", "Education, Nutrition & Women's Hygiene Alignment — NayePankh Foundation (Kanpur, UP)", "LTIMindtree's focus on education, healthcare and nutrition, and women's empowerment closely mirrors our three active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-087", "JSW Foundation CSR Team", "JSW Foundation (JSW Group)", "Corporate Foundation", "India (Mumbai, Maharashtra)", "contact@jsw.in", "", "Not verified in search - lookup manually", "https://www.jswfoundation.in/", "Focuses on health & nutrition, education, skilling, sanitation, and women's empowerment across India.", (29, 27, 20, 6, 8), "https://www.jswfoundation.in/ | https://www.jsw.in/", "Dear JSW Foundation Team,", "Attention: JSW Foundation — Health, Nutrition, Education & Hygiene (NayePankh Foundation)", "JSW Foundation's pillars of health and nutrition, education, and women's empowerment closely reflect our grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-088", "Arvind Foundation Team", "Arvind Foundation (Lalbhai Group)", "Corporate Foundation", "India (Ahmedabad, Gujarat)", "secretary@arvindfoundationgroup.com", "", "Not verified in search - lookup manually", "https://www.arvindfoundation.org.in/", "Supports education, scholarships, healthcare, and women's empowerment across India.", (28, 26, 19, 9, 8), "https://www.arvindfoundation.org.in/ | https://www.arvindfoundationgroup.com/", "Dear Arvind Foundation Team,", "Grassroots Education, Health & Women's Hygiene — NayePankh Foundation (Kanpur, UP)", "Arvind Foundation's focus on education, healthcare, and women's empowerment resonates deeply with our ongoing community drives in Kanpur, Uttar Pradesh."),
    ("NPF-089", "Tanushree Mahanty (Birlasoft)", "Birlasoft Limited (Birlasoft for Community)", "PR / Communications (CSR Routing)", "India (Noida / Pune)", "tanushree.mahanty@birlasoft.com", "", "Not verified in search - lookup manually", "https://www.birlasoft.com/", "Birlasoft for Community focuses on women & child health, education, and community upliftment.", (27, 26, 18, 8, 9), "https://www.birlasoft.com/", "Dear Ms. Mahanty and Birlasoft Community Team,", "Attention: Birlasoft for Community — Women & Child Health, Education & Food Relief (UP)", "Birlasoft's community focus on women and child health and education closely aligns with our grassroots outreach in Kanpur, Uttar Pradesh."),
    ("NPF-090", "UltraTech Cement CSR Team", "UltraTech Cement (Aditya Birla Group)", "Corporate Communications / CSR Routing", "India (Mumbai, Maharashtra)", "ultratech.communication@adityabirla.com", "", "Not verified in search - lookup manually", "https://www.ultratechcement.com/", "Runs CSR across education, healthcare, women's empowerment, water & sanitation across India.", (28, 26, 20, 6, 8), "https://www.ultratechcement.com/", "Dear UltraTech Cement CSR Team,", "Attention: CSR Team — Education, Sanitation & Food Relief (NayePankh Foundation, UP)", "UltraTech Cement's commitment to education, healthcare, sanitation, and women's empowerment mirrors the core work our team carries out in Kanpur, Uttar Pradesh."),
    ("NPF-091", "RBL Bank CSR Team", "RBL Bank Limited", "Secretarial & CSR Routing (H.E.L.O.)", "India (Mumbai, Maharashtra)", "secretarial@rblbank.com", "", "Not verified in search - lookup manually", "https://www.rblbank.com/", "H.E.L.O. CSR framework covers Health, Education, and Livelihood Opportunities plus women's empowerment.", (27, 26, 18, 7, 8), "https://www.rbl.bank.in/", "Dear RBL Bank CSR Team,", "Attention: CSR Committee (H.E.L.O.) — Health, Education & Food Relief (UP)", "RBL Bank's H.E.L.O. framework—focusing on health, education, and women's empowerment—closely aligns with our grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-092", "Cholamandalam CSR Team", "Cholamandalam Investment & Finance (Chola)", "Corporate Communications / CSR Routing", "India (Chennai, Tamil Nadu)", "corporatecommunications@chola.murugappa.com", "", "Not verified in search - lookup manually", "https://www.cholamandalam.com/", "Chola's CSR spans education, healthcare, water & sanitation, and women's empowerment across India.", (27, 26, 18, 7, 8), "https://www.cholamandalam.com/ | https://www.cholainsurance.com/", "Dear Cholamandalam CSR Team,", "Attention: CSR Team — Education, Hygiene & Food Relief (NayePankh Foundation, UP)", "Cholamandalam's commitment to education, healthcare, sanitation, and women's empowerment resonates closely with our community initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-093", "Raymond Ltd CSR Team", "Raymond Limited", "Secretarial & CSR Routing", "India (Thane, Maharashtra)", "corp.secretarial@raymond.in", "", "Not verified in search - lookup manually", "https://www.raymond.in/", "Supports education, healthcare, and women's livelihood/skill development initiatives.", (26, 25, 19, 7, 8), "https://www.raymond.in/ | https://www.nseindia.com/", "Dear Raymond CSR Team,", "Attention: CSR Committee — Child Education, Women's Health & Food Relief (UP)", "Raymond's commitment to education, healthcare, and community empowerment closely matches our grassroots drives serving underserved families in Kanpur."),
    ("NPF-094", "Trident Humanity Foundation", "Trident Group", "Corporate Foundation / CSR Arm", "India (Sanghera / Ludhiana, Punjab)", "corp@tridentindia.com", "contact@tridentindia.com", "Not verified in search - lookup manually", "https://www.tridentindia.com/", "Runs education, charitable healthcare/mobile dispensaries, and women's empowerment programmes in North India.", (27, 25, 18, 7, 8), "https://www.tridentindia.com/ | https://csrbox.org/", "Dear Trident Humanity Foundation Team,", "Attention: Trident Humanity Foundation — Education, Health & Food Relief (UP)", "Trident Humanity Foundation's focus on education, healthcare, and women's empowerment in North India closely aligns with our work in Kanpur, Uttar Pradesh."),
    ("NPF-095", "Pidilite Industries CSR Team", "Pidilite Industries Limited", "Corporate Office & CSR Routing", "India (Mumbai, Maharashtra)", "csc@pidilite.com", "", "Not verified in search - lookup manually", "https://www.pidilite.com/", "Invests in education, healthcare, sanitation, and women's empowerment initiatives.", (27, 25, 19, 5, 7), "https://www.pidilite.com/", "Dear Pidilite CSR Team,", "Attention: CSR Team — Education, Sanitation & Food Relief (NayePankh Foundation, UP)", "Pidilite's community investments in education, healthcare, sanitation, and women's empowerment align closely with our active field programmes in Kanpur."),
    ("NPF-096", "Aster Volunteers / Aster DM CSR", "Aster DM Healthcare (Aster Volunteers)", "Corporate CSR Routing", "India (Kochi / Hyderabad)", "cs@asterdmhealthcare.in", "", "Not verified in search - lookup manually", "https://www.asterqualitycare.com/", "Runs pediatric care, medical camps, education, and community welfare initiatives via Aster Volunteers.", (27, 24, 18, 6, 8), "https://www.asterqualitycare.com/ | https://www.asterhospitals.in/", "Dear Aster DM Healthcare CSR Team,", "Attention: Aster Volunteers / CSR — Child Health, Hygiene & Food Relief (UP)", "Aster's focus on child healthcare, medical outreach, and community wellbeing closely complements our grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-097", "Narayana Health CSR Team", "Narayana Health", "Corporate Outreach & CSR Routing", "India (Bengaluru, Karnataka)", "info.msmc@narayanahealth.org", "", "Not verified in search - lookup manually", "https://www.narayanahealth.org/", "Supports preventive healthcare (Program H.O.P.E), cancer screening, and rural nutrition/education.", (26, 25, 18, 6, 7), "https://www.narayanahealth.org/", "Dear Narayana Health CSR Team,", "Attention: CSR Team — Preventive Health, Nutrition & Education (NayePankh Foundation)", "Narayana Health's focus on preventive healthcare, rural nutrition, and education resonates deeply with our dignified community programmes in Kanpur."),
    ("NPF-098", "Amul (GCMMF) CSR Team", "Gujarat Co-op Milk Marketing Federation (Amul)", "Cooperative HQ / CSR Routing", "India (Anand, Gujarat)", "gcmmf@amul.coop", "", "Not verified in search - lookup manually", "https://amul.com/", "Iconic Indian nutrition cooperative supporting dairy nutrition, education, and allied health foundations.", (25, 25, 19, 6, 7), "https://amul.com/ | https://www.amuldairy.com/", "Dear Amul (GCMMF) Team,", "Attention: CSR / Community Team — Nutrition, Child Education & Women's Hygiene (UP)", "Given Amul's long legacy in nutrition and community upliftment, I wanted to respectfully introduce NayePankh Foundation's dignified food-relief, education, and hygiene drives in Kanpur."),
    ("NPF-099", "Patanjali Foods CSR Team", "Patanjali Foods Limited", "Corporate Office & CSR Routing", "India (Haridwar / Indore)", "corporate@patanjalifoods.co.in", "", "Not verified in search - lookup manually", "https://www.patanjalifoods.com/", "North India food & wellness group with community health and rural welfare reach.", (22, 24, 18, 7, 8), "https://www.patanjalifoods.com/ | https://www.patanjaliayurved.org/", "Dear Patanjali Foods CSR Team,", "Attention: CSR Team — Food Relief, Women's Health & Child Education (UP)", "Given Patanjali's focus on wellness and food in North India, I wanted to introduce NayePankh Foundation's meal-relief, education, and menstrual hygiene initiatives in Kanpur."),
    ("NPF-100", "Parle Products CSR Team", "Parle Products Pvt Ltd", "Corporate & Consumer Cell Routing", "India (Mumbai, Maharashtra)", "cs@parle.biz", "", "Not verified in search - lookup manually", "https://www.parleproducts.com/", "Iconic Indian food company supporting child welfare, nutrition, and education initiatives.", (22, 25, 18, 5, 8), "https://www.parleproducts.com/", "Dear Parle Products CSR Team,", "Attention: CSR Team — Child Nutrition, Education & Hygiene (NayePankh Foundation, UP)", "Parle's long connection with families and children across India inspires me to introduce NayePankh Foundation's grassroots food-relief, education, and women's hygiene work in Kanpur."),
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

b5_rows = []
sheet_values = []
gmail_manifest = []
md_sections = [
    "# NayePankh Foundation — Batch 05 Personalised Email Drafts (India)",
    "",
    "> **Milestone:** Reaches **100 unique tracked prospects (`NPF-001` – `NPF-100`)**!",
    "",
    "---",
]
counts = {"HOT": 0, "WARM": 0, "LOW": 0}

for idx, p in enumerate(PROSPECTS_B5, start=1):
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
    b5_rows.append(row_dict)
    sheet_values.append([row_dict[h] for h in headers])

with B5_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(b5_rows)

with MASTER_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(existing_rows + b5_rows)

B5_DRAFTS_MD.write_text("\n".join(md_sections), encoding="utf-8")
MANIFEST.write_text(json.dumps(gmail_manifest, indent=2, ensure_ascii=False), encoding="utf-8")

sheet_ops = [{"op": "write", "range": "DonorPipeline!A82:R101", "data": sheet_values}]
SHEET_PAYLOAD.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"SUCCESS: Batch 05 built ({len(b5_rows)} rows), Master CSV now {len(existing_rows) + len(b5_rows)} rows")
print(f"Batch 05 breakdown: {counts}")
