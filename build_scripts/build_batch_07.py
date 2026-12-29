import csv
import json
from pathlib import Path

BASE_DIR = Path(r"d:\donner")
BATCH_DIR = BASE_DIR / "batches"
BATCH_DIR.mkdir(exist_ok=True)
MASTER_CSV = BASE_DIR / "nayepankh_donor_pipeline.csv"
B7_CSV = BATCH_DIR / "batch_07_prospects.csv"
B7_DRAFTS_MD = BATCH_DIR / "batch_07_email_drafts.md"
SCRATCH = Path(r"C:\Users\PC\.gemini\antigravity\brain\00d9623e-3c07-4aae-b038-587777007b8e\scratch\gmail_bodies_b7")
SCRATCH.mkdir(parents=True, exist_ok=True)
SHEET_PAYLOAD = SCRATCH / "sheet_batch07_payload.json"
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

PROSPECTS_B7 = [
    ("NPF-121", "Vaishali Iyer", "Novartis India Limited", "Country Head - Communications, Patient Advocacy & CSR", "India (Mumbai, Maharashtra)", "vaishali.iyer@novartis.com", "", "Not verified in search - lookup manually", "https://www.novartis.com/in-en", "Direct named CSR head overseeing community health, primary healthcare, sanitation, and livelihood initiatives.", (29, 27, 20, 10, 10), "https://www.novartis.com/", "Dear Ms. Iyer,", "Grassroots Women's Health, Hygiene & Child Education — NayePankh Foundation (Kanpur, UP)", "Novartis India's focus on community health, sanitation, and sustainable wellbeing closely mirrors the three programmes our team drives in Kanpur, Uttar Pradesh."),
    ("NPF-122", "Wockhardt Foundation Team", "Wockhardt Foundation", "CSR & Community Programmes", "India (Mumbai, Maharashtra)", "support@wockhardtfoundation.org", "tjalal@wockhardtfoundation.org", "Not verified in search - lookup manually", "https://www.wockhardtfoundation.org/", "Runs Mobile 1000 clinics, Pronto Toilets sanitation, e-learning, and community welfare programmes.", (30, 27, 19, 10, 9), "https://www.wockhardtfoundation.org/ | https://wf-elearning.org/", "Dear Wockhardt Foundation Team,", "Collaboration Inquiry — Healthcare, Sanitation & Child Education (NayePankh Foundation)", "Wockhardt Foundation's commitment to community healthcare, sanitation, and e-learning resonates deeply with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-123", "SRF Foundation Team", "SRF Foundation (SRF Limited)", "Corporate CSR Foundation (Gurugram)", "India (Gurugram, Haryana)", "foundationsrf@gmail.com", "", "Not verified in search - lookup manually", "https://www.srf-foundation.org/", "Runs education, vocational skilling, and preventive healthcare programmes across North India.", (29, 27, 19, 10, 9), "https://www.srf-foundation.org/", "Dear SRF Foundation Team,", "Grassroots Education, Nutrition & Women's Hygiene — NayePankh Foundation (Kanpur, UP)", "SRF Foundation's strong focus on education, skilling, and preventive healthcare in North India aligns closely with our active community programmes in Kanpur."),
    ("NPF-124", "Gunjan Tripathi (HMIF)", "Hyundai Motor India Foundation (HMIF)", "Foundation Contact", "India (Gurugram / Chennai)", "gunjantripathi@hmil.net", "", "Not verified in search - lookup manually", "https://www.hyundai.com/in/en/hyundai-story/corporate-social-responsibility", "Drives healthcare, education, women's empowerment, and social welfare programmes across India.", (29, 26, 20, 9, 9), "https://www.hyundai.com/ | https://www.festivalsfromindia.com/", "Dear Gunjan and Hyundai Motor India Foundation Team,", "Grassroots Education, Women's Health & Food Relief — NayePankh Foundation (UP)", "Hyundai Motor India Foundation's commitment to education, healthcare, and women's empowerment strongly matches our community drives in Kanpur, Uttar Pradesh."),
    ("NPF-125", "Swathi Rajagopal (Toyota CSR)", "Toyota Kirloskar Motor (TKM)", "Corporate Communications / CSR Contact", "India (Bengaluru, Karnataka)", "swathi_rajagopal@toyota-kirloskar.co.in", "", "Not verified in search - lookup manually", "https://www.toyotabharat.com/environment-csr/", "CSR spans education, health & hygiene, women entrepreneurship/SHGs, and community development.", (28, 27, 19, 9, 9), "https://www.toyotabharat.com/", "Dear Ms. Rajagopal and Toyota Kirloskar CSR Team,", "Attention: CSR Team — Education, Hygiene & Women's Welfare (NayePankh Foundation, UP)", "Toyota Kirloskar's focus on education, health and hygiene, and women's empowerment closely mirrors our three grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-126", "MakeMyTrip Foundation Team", "MakeMyTrip Foundation", "Sustainability & CSR Desk", "India (Gurugram, Haryana)", "sustainability@makemytrip.com", "", "Not verified in search - lookup manually", "https://www.makemytrip.com/", "Dedicated sustainability/foundation email for Gurugram NCR-based social impact programmes.", (27, 25, 19, 9, 8), "https://www.makemytrip.com/", "Dear MakeMyTrip Foundation Team,", "Community Education, Food Relief & Women's Hygiene — NayePankh Foundation (UP)", "I am reaching out from Kanpur, Uttar Pradesh, to respectfully introduce NayePankh Foundation's grassroots food-relief, education, and women's hygiene work for any alignment with your foundation's focus."),
    ("NPF-127", "Nandini Goswami (Abbott India)", "Abbott India Limited", "Director & Head - Public Affairs India", "India (Mumbai, Maharashtra)", "Nandini.goswami@abbott.com", "", "Not verified in search - lookup manually", "https://www.abbott.in/", "Public Affairs lead; Abbott India CSR supports healthcare access, science/health education, and community outreach.", (27, 26, 20, 9, 9), "https://www.abbott.co.in/ | https://www.abbott.in/", "Dear Ms. Goswami,", "Attention: CSR / Public Affairs — Health, Hygiene & Child Education (NayePankh Foundation)", "Abbott India's focus on healthcare access and community health education closely aligns with our menstrual hygiene, nutrition, and child education drives in Kanpur."),
    ("NPF-128", "Maruti Suzuki CSR Team", "Maruti Suzuki India Limited", "Corporate Communications & CSR Routing", "India (New Delhi / Gurugram)", "corp.comm@maruti.co.in", "", "Not verified in search - lookup manually", "https://www.marutisuzuki.com/corporate/about-us/csr", "Major CSR portfolio spanning education, health & sanitation, safe water, and community development.", (29, 26, 20, 7, 8), "https://www.marutisuzuki.com/", "Dear Maruti Suzuki CSR Team,", "Attention: CSR Team — Education, Sanitation & Food Relief (NayePankh Foundation, UP)", "Maruti Suzuki's extensive CSR commitment to education, health, and sanitation mirrors our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-129", "DCM Shriram Foundation Team", "DCM Shriram Foundation", "Sustainability & CSR Routing (New Delhi)", "India (New Delhi, Delhi)", "kksharma@dcmshriram.com", "", "Not verified in search - lookup manually", "https://www.dcmshriramfoundation.org/", "Runs Khushali Shiksha (education), Khushali Sehat (health), and Khushali Rozgaar (women livelihoods) heavily in UP.", (29, 28, 19, 8, 8), "https://www.dcmshriram.com/ | https://www.bseindia.com/", "Dear DCM Shriram Foundation Team,", "Attention: DCM Shriram Foundation — Education, Health & Women's Welfare in UP", "DCM Shriram Foundation's impactful work in Uttar Pradesh—Khushali Shiksha, Khushali Sehat, and Khushali Rozgaar—closely reflects our grassroots programmes in Kanpur."),
    ("NPF-130", "Pfizer India CSR Team", "Pfizer Limited (India)", "Corporate Inquiry & CSR Routing", "India (Mumbai, Maharashtra)", "contactus.india@pfizer.com", "", "Not verified in search - lookup manually", "https://www.pfizer.co.in/", "CSR covers health access, cancer care support, hygiene/sanitation, and education.", (27, 26, 19, 8, 8), "https://www.pfizer.co.in/ | https://www.pfizerltd.co.in/", "Dear Pfizer India CSR Team,", "Attention: CSR Team — Women's Health, Hygiene & Child Education (NayePankh Foundation)", "Pfizer India's commitment to healthcare access, hygiene, and community education closely complements our grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-131", "GSK India CSR Team", "GlaxoSmithKline Pharmaceuticals (GSK India)", "Corporate Inquiry & CSR Routing", "India (Mumbai, Maharashtra)", "askus@gsk.com", "", "Not verified in search - lookup manually", "https://india-pharma.gsk.com/", "Runs GSK Scholars Programme, child nutrition, and community healthcare initiatives.", (27, 27, 19, 7, 7), "https://www.gsk.com/", "Dear GSK India CSR Team,", "Attention: CSR Team — Child Nutrition, Education & Hygiene (NayePankh Foundation, UP)", "GSK India's focus on child nutrition, education, and community healthcare strongly resonates with our dignified Food For All, education, and menstrual hygiene drives in Kanpur."),
    ("NPF-132", "Sanofi India CSR Team", "Sanofi India Limited", "Communications & CSR Routing", "India (Mumbai, Maharashtra)", "Communications.India@sanofi.com", "", "Not verified in search - lookup manually", "https://www.sanofi.com/en/india", "Supports education/skilling (Digital Academy for women), community healthcare, and mobile medical units.", (27, 26, 19, 8, 7), "https://www.sanofi.com/", "Dear Sanofi India CSR Team,", "Attention: CSR Team — Women's Health, Education & Food Relief (NayePankh Foundation)", "Sanofi India's commitment to women's participation, healthcare, and education closely mirrors our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-133", "Ajanta Pharma CSR Team", "Ajanta Pharma Limited", "Corporate Office & CSR Routing", "India (Mumbai, Maharashtra)", "info@ajantapharma.com", "legal.info@ajantapharma.com", "Not verified in search - lookup manually", "https://www.ajantapharma.com/", "Supports maternal/infant healthcare, education, and women's vocational empowerment.", (27, 27, 18, 7, 7), "https://www.ajantapharma.com/", "Dear Ajanta Pharma CSR Team,", "Attention: CSR Team — Maternal/Women's Health, Education & Food Relief (UP)", "Ajanta Pharma's focus on maternal and infant care, education, and women's empowerment directly aligns with our community initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-134", "JK Paper Ltd CSR Team", "JK Paper Limited", "Corporate & Sustainability Routing (New Delhi)", "India (New Delhi, Delhi)", "asmehta@jkmail.com", "sharesjkpaper@jkmail.com", "Not verified in search - lookup manually", "https://www.jkpaper.com/", "Drives women empowerment (SHGs), community healthcare, and holistic education.", (27, 26, 18, 8, 7), "https://www.jkpaper.com/", "Dear Mr. Mehta and JK Paper CSR Team,", "Attention: JK Paper CSR — Women's Empowerment, Education & Health (NayePankh Foundation)", "JK Paper's commitment to women's self-help groups, holistic education, and community healthcare resonates strongly with our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-135", "CRISIL Foundation Team", "CRISIL Foundation (CRISIL Ltd)", "Communications & CSR Routing", "India (Mumbai, Maharashtra)", "crisil.communications1@crisil.com", "", "Not verified in search - lookup manually", "https://www.crisil.com/", "Runs flagship Mein Pragati and GramShakti programmes for women's economic empowerment & inclusion.", (29, 25, 19, 8, 8), "https://www.crisil.com/ | https://give.do/", "Dear CRISIL Foundation Team,", "Attention: CRISIL Foundation — Women's Empowerment, Education & Food Relief (UP)", "CRISIL Foundation's dedication to empowering women through Mein Pragati and GramShakti strongly inspires our grassroots work serving women and children in Kanpur."),
    ("NPF-136", "NSE Foundation Team", "NSE Foundation", "Section 8 CSR Arm (Secretarial Routing)", "India (Mumbai, Maharashtra)", "secretarialdept@nse.co.in", "", "Not verified in search - lookup manually", "https://www.nseindia.com/", "National Stock Exchange CSR arm funding primary education, safe water, health & nutrition, and women/skill development.", (29, 27, 20, 7, 8), "https://www.nseindia.in/ | https://csrbox.org/ | https://www.zaubacorp.com/", "Dear NSE Foundation Team,", "Attention: NSE Foundation — Primary Education, Nutrition & Women's Hygiene (UP)", "NSE Foundation's focus on primary education, health and nutrition, and women's development closely mirrors our three core programmes in Kanpur, Uttar Pradesh."),
    ("NPF-137", "CARE Ratings CSR Team", "CARE Ratings Ltd (CareEdge Group)", "Stakeholder & CSR Routing", "India (Mumbai, Maharashtra)", "mradul.mishra@careedge.in", "", "Not verified in search - lookup manually", "https://www.careratings.com/", "Active CSR covering education support, youth vocational training, healthcare, and women's empowerment.", (25, 25, 18, 8, 8), "https://www.careratings.com/", "Dear Mr. Mishra and CareEdge CSR Team,", "Attention: CareEdge CSR Team — Child Education, Women's Health & Food Relief (UP)", "CareEdge's CSR focus on education, healthcare, and women's empowerment aligns closely with our active field initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-138", "Bata India CSR Team", "Bata India Limited", "Corporate Relations & CSR Routing (Gurugram)", "India (Gurugram, Haryana)", "corporate.relations@bata.com", "", "Not verified in search - lookup manually", "https://www.bata.in/", "Drives education, school sanitation, and skill training for underserved youth and women.", (26, 26, 18, 8, 8), "https://www.bata.com/ | https://www.nseindia.com/", "Dear Bata India CSR Team,", "Attention: CSR Team — School Sanitation, Child Education & Women's Hygiene (UP)", "Bata India's commitment to education, school sanitation, and supporting underserved youth and women aligns well with our community work in Kanpur, Uttar Pradesh."),
    ("NPF-139", "Coforge Limited CSR Team", "Coforge Limited", "Corporate / Investor Desk Routing (Noida/Greater Noida)", "India (Noida, Uttar Pradesh)", "investors@coforge.com", "", "Not verified in search - lookup manually", "https://www.coforge.com/", "UP-based IT company supporting education and community welfare initiatives.", (24, 23, 18, 6, 8), "https://www.coforge.com/", "Dear Coforge CSR Team,", "Attention: CSR Team — Education, Food Relief & Women's Hygiene in UP", "Given Coforge's strong base in Uttar Pradesh and commitment to education and community welfare, I wanted to respectfully introduce our local nonprofit work in Kanpur."),
    ("NPF-140", "SBI Card CSR Team (Vishal Garg)", "SBI Cards and Payment Services Ltd", "Customer / Corporate Routing (Gurugram)", "India (Gurugram, Haryana)", "customercare@sbicard.com", "", "Not verified in search - lookup manually", "https://www.sbicard.com/", "CSR portfolio spans healthcare, education, and support for underprivileged women and children.", (25, 25, 19, 5, 7), "https://www.sbicard.com/", "Dear SBI Card CSR Team,", "Attention: Mr. Vishal Garg (CSR Head) — Education, Health & Food Relief (UP)", "SBI Card's focus on healthcare, education, and supporting underprivileged women and children closely aligns with our grassroots programmes in Kanpur, Uttar Pradesh."),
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

b7_rows, sheet_values, gmail_manifest = [], [], []
md_sections = ["# NayePankh Foundation — Batch 07 Personalised Email Drafts (India)", "", "---"]
counts = {"HOT": 0, "WARM": 0, "LOW": 0}

for idx, p in enumerate(PROSPECTS_B7, start=1):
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
    b7_rows.append(row_dict)
    sheet_values.append([row_dict[h] for h in headers])

# Also update Dec 22 replies in local CSV
for r in existing_rows:
    if r["ID"] == "NPF-040":
        r["Contact Status"] = "Call Received (2026-12-22) - Awaiting Callback"
        r["Response"] = "Usha called on 2026-12-22 (not attended / expecting callback)"
    elif r["ID"] == "NPF-095":
        r["Contact Status"] = "Forwarded Internally by Pidilite"
        r["Response"] = "Replied (2026-12-22, Rehan Shaikh): Forwarded to relevant team; will contact you"
    elif r["ID"] == "NPF-078":
        r["Contact Status"] = "Declined - Do Not Follow Up"
        r["Response"] = "Polite decline (2026-12-22): CSR resources fully allocated"
    elif r["ID"] == "NPF-117":
        r["Contact Status"] = "Bounced - Direct Blocked (CC cservice OK)"
        r["Response"] = "Blocked external sender on swastika.mukherjee@thermaxglobal.com (550 5.4.1)"

with B7_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(b7_rows)

with MASTER_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(existing_rows + b7_rows)

B7_DRAFTS_MD.write_text("\n".join(md_sections), encoding="utf-8")
MANIFEST.write_text(json.dumps(gmail_manifest, indent=2, ensure_ascii=False), encoding="utf-8")

sheet_ops = [
    {"op": "write", "range": "DonorPipeline!N96", "data": [["Forwarded Internally by Pidilite"]]},
    {"op": "write", "range": "DonorPipeline!Q96", "data": [["Replied (2026-12-22, Rehan Shaikh): Forwarded to relevant team; will contact you"]]},
    {"op": "write", "range": "DonorPipeline!N79", "data": [["Declined - Do Not Follow Up"]]},
    {"op": "write", "range": "DonorPipeline!Q79", "data": [["Polite decline (2026-12-22): CSR resources fully allocated"]]},
    {"op": "write", "range": "DonorPipeline!N118", "data": [["Bounced - Direct Blocked (CC cservice OK)"]]},
    {"op": "write", "range": "DonorPipeline!Q118", "data": [["Blocked external sender on swastika.mukherjee@thermaxglobal.com (550 5.4.1)"]]},
    {"op": "write", "range": "DonorPipeline!A122:R141", "data": sheet_values},
]
SHEET_PAYLOAD.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"SUCCESS: Batch 07 built ({len(b7_rows)} rows), Master CSV now {len(existing_rows) + len(b7_rows)} rows")
print(f"Batch 07 breakdown: {counts}")
