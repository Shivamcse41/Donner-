import csv
import json
from pathlib import Path

BASE_DIR = Path(r"d:\donner")
BATCH_DIR = BASE_DIR / "batches"
BATCH_DIR.mkdir(exist_ok=True)
MASTER_CSV = BASE_DIR / "nayepankh_donor_pipeline.csv"
B4_CSV = BATCH_DIR / "batch_04_prospects.csv"
B4_DRAFTS_MD = BATCH_DIR / "batch_04_email_drafts.md"
B4_REPORT_MD = BATCH_DIR / "batch_04_report.md"
COUNTER_JSON = BATCH_DIR / "progress_counter.json"
SCRATCH = Path(r"C:\Users\PC\.gemini\antigravity\brain\00d9623e-3c07-4aae-b038-587777007b8e\scratch\gmail_bodies_b4")
SCRATCH.mkdir(parents=True, exist_ok=True)
SHEET_PAYLOAD = SCRATCH / "sheet_batch04_payload.json"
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
    "infosys", "anil agarwal", "nand ghar", "mahendra foundation", "bangur impact",
    "shree cement", "urvi ashok piramal", "jindal", "bajaj", "godrej", "eicher",
    "tata trusts", "reliance foundation", "mazumdar shaw",
]

# (id, name, company, position, country_city, email, cc, linkedin, website, evidence, scores, sources, status, greeting, subject, hook)
PROSPECTS_B4 = [
    (
        "NPF-061", "Dr. Leena Deshpande", "Bharat Forge Ltd (Kalyani Group)", "Head - Corporate Social Responsibility",
        "India (Pune, Maharashtra)", "LDeshpande@bharatforge.com", "secretarial@bharatforge.com",
        "Not verified in search - lookup manually", "https://www.bharatforge.com/",
        "Direct named CSR Head overseeing Bharat Forge's education, women's empowerment, health & nutrition, and skill development programmes.",
        (29, 27, 19, 10, 10), "https://www.bharatforge.com/", "Draft Ready - Pending Approval",
        "Dear Dr. Deshpande,",
        "Grassroots Education, Nutrition & Women's Hygiene — NayePankh Foundation (Kanpur, UP)",
        "Bharat Forge's CSR work spanning education, women's empowerment, and health and nutrition closely reflects the three core programmes our volunteers lead in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-062", "Suman Nirmal Minda Foundation Team", "Uno Minda Group (SNMF)", "CSR Foundation (Samarth-Jyoti)",
        "India (Gurugram, Haryana)", "infocsr@unominda.com", "",
        "Not verified in search - lookup manually", "https://tsnmf.org/",
        "Runs Uno Minda's CSR foundation focused on education, skill development, women's empowerment, and preventive healthcare across India.",
        (29, 27, 18, 10, 9), "https://tsnmf.org/ | https://www.unominda.com/", "Draft Ready - Pending Approval",
        "Dear Suman Nirmal Minda Foundation Team,",
        "Alignment in Education, Women's Empowerment & Preventive Health — NayePankh Foundation",
        "Uno Minda's Suman Nirmal Minda Foundation focus on education, women's empowerment, and preventive healthcare closely mirrors our community-led work in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-063", "Max India Foundation CSR Team", "Max India Foundation (Max Group)", "Corporate CSR Foundation (Noida HQ)",
        "India (Noida, Uttar Pradesh)", "info@maxindiafoundation.org", "",
        "Not verified in search - lookup manually", "https://www.maxindiafoundation.org/",
        "Noida UP-based CSR arm of Max Group driving preventive healthcare, maternal/child health awareness, and education initiatives.",
        (29, 27, 19, 9, 9), "https://www.maxindiafoundation.org/", "Draft Ready - Pending Approval",
        "Dear Max India Foundation Team,",
        "Grassroots Maternal Health, Education & Food Relief in UP — NayePankh Foundation",
        "As a fellow Uttar Pradesh nonprofit, we admire Max India Foundation's commitment to preventive health, maternal and child wellbeing, and education across communities."
    ),
    (
        "NPF-064", "DS Group CSR / Charitable Trust Team", "Dharampal Satyapal Group (DS Group)", "Corporate CSR Trust (Noida HQ)",
        "India (Noida, Uttar Pradesh)", "ds@dsgroup.com", "",
        "Not verified in search - lookup manually", "https://www.dsgroup.com/",
        "Noida UP-headquartered group running Dharampal Satyapal Charitable Trust supporting education, gender equity, and community development.",
        (27, 26, 19, 8, 8), "https://www.dsgroup.com/ | https://csrbox.org/", "Draft Ready - Needs Routing",
        "Dear DS Group CSR and Charitable Trust Team,",
        "Attention: CSR Team — Education, Women's Hygiene & Food Relief in UP (NayePankh Foundation)",
        "DS Group's sustained work in Uttar Pradesh across education, gender equity, and community development strongly resonates with our local grassroots outreach in Kanpur."
    ),
    (
        "NPF-065", "Polycab Social Welfare Foundation", "Polycab India Limited", "Dedicated CSR & Compliance Desk",
        "India (Mumbai, Maharashtra)", "cs@polycab.com", "info@polycab.com",
        "Not verified in search - lookup manually", "https://www.polycab.com/",
        "Polycab Social Welfare Foundation supports healthcare, mobile medical units, education/STEM labs, and women's welfare.",
        (27, 25, 18, 8, 9), "https://www.polycab.com/", "Draft Ready - Needs Routing",
        "Dear Polycab Social Welfare Foundation Team,",
        "Attention: CSR Team — Education, Women's Health & Food Relief (NayePankh Foundation, UP)",
        "Polycab Social Welfare Foundation's focus on healthcare, education, and women's welfare closely aligns with our active community programmes in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-066", "KEI Industries CSR Desk", "KEI Industries Limited", "Compliance & CSR Query Desk (New Delhi)",
        "India (New Delhi, Delhi)", "cs@kei-ind.com", "info@kei-ind.com",
        "Not verified in search - lookup manually", "https://www.kei-ind.com/",
        "Supports healthcare, education (Shiksha Jyoti), and community development (Jeevan Jyoti) programmes across North India.",
        (26, 25, 18, 8, 9), "https://www.kei-ind.com/", "Draft Ready - Needs Routing",
        "Dear KEI Industries CSR Team,",
        "Attention: CSR Team — Shiksha, Health & Food Relief Alignment (NayePankh Foundation, UP)",
        "KEI Industries' community initiatives such as Shiksha Jyoti and Jeevan Jyoti closely align with our ongoing grassroots programmes supporting children and women in Kanpur."
    ),
    (
        "NPF-067", "Alkem Foundation CSR Team", "Alkem Foundation (Alkem Laboratories)", "Corporate Foundation",
        "India (Mumbai, Maharashtra)", "contact@alkem.com", "",
        "Not verified in search - lookup manually", "https://www.alkemlabs.com/",
        "Social arm of Alkem Laboratories driving healthcare, education, and socio-economic improvement for women and youth.",
        (28, 25, 19, 6, 8), "https://www.alkemlabs.com/", "Draft Ready - Needs Routing",
        "Dear Alkem Foundation CSR Team,",
        "Attention: Alkem Foundation — Community Health, Education & Women's Hygiene (UP)",
        "Alkem Foundation's focus on community healthcare, education, and uplifting women and youth closely reflects our grassroots drives in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-068", "Divi's Laboratories CSR Team", "Divi's Laboratories Limited", "Corporate Secretarial & CSR Routing",
        "India (Hyderabad, Telangana)", "cs@divislabs.com", "mail@divislabs.com",
        "Not verified in search - lookup manually", "https://www.divislabs.com/",
        "Integrates CSR covering rural education infrastructure, scholarships, healthcare camps, safe drinking water, and livelihoods.",
        (27, 24, 19, 7, 8), "https://www.divislabs.com/", "Draft Ready - Needs Routing",
        "Dear Divi's Laboratories CSR Team,",
        "Attention: CSR Committee — Child Education, Food Relief & Women's Hygiene (UP)",
        "Divi's Laboratories' commitment to rural education, healthcare camps, and safe drinking water strongly resonates with our dignified community support work in Kanpur."
    ),
    (
        "NPF-069", "Sona Comstar CSR Team", "Sona BLW Precision Forgings (Sona Comstar)", "Corporate CSR Division",
        "India (Gurugram, Haryana)", "enquiry@sonacomstar.com", "",
        "Not verified in search - lookup manually", "https://sonacomstar.com/",
        "CSR pillars (Swasth Bharat / Samridh Bharat) focus on education, women & child healthcare, and nutrition.",
        (26, 27, 18, 6, 8), "https://sonacomstar.com/", "Draft Ready - Needs Routing",
        "Dear Sona Comstar CSR Team,",
        "Attention: CSR Team — Women & Child Nutrition, Education & Hygiene (NayePankh Foundation)",
        "Sona Comstar's CSR focus on education, women and child healthcare, and nutrition directly matches all three pillars of our grassroots work in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-070", "Dr. Lal PathLabs CSR Team", "Dr. Lal PathLabs Limited", "Corporate Communications & CSR Routing",
        "India (New Delhi / Gurugram)", "lalpathlabs@lalpathlabs.com", "",
        "Not verified in search - lookup manually", "https://www.lalpathlabs.com/",
        "Supports health education, grassroots women health workers (Swasthya Sevikas), and school health curricula.",
        (25, 26, 18, 7, 8), "https://www.lalpathlabs.com/", "Draft Ready - Needs Routing",
        "Dear Dr. Lal PathLabs CSR Team,",
        "Attention: CSR Team — Women's Health, Hygiene & School Education (NayePankh Foundation)",
        "Dr. Lal PathLabs' support for health education, school health programmes, and grassroots women health workers closely complements our menstrual hygiene and education work in Kanpur."
    ),
    (
        "NPF-071", "Fortis CSR Foundation Team", "Fortis CSR Foundation (Fortis Healthcare)", "Corporate Foundation",
        "India (New Delhi, Delhi)", "secretarial@fortishealthcare.com", "",
        "Not verified in search - lookup manually", "https://www.fortishealthcare.com/",
        "Section 8 CSR foundation focused on community healthcare, underprivileged child & women welfare, and health awareness.",
        (26, 25, 18, 7, 8), "https://www.fortishealthcare.com/ | https://www.zaubacorp.com/", "Draft Ready - Needs Routing",
        "Dear Fortis CSR Foundation Team,",
        "Attention: Fortis CSR Foundation — Women & Child Welfare, Nutrition & Education (UP)",
        "Fortis CSR Foundation's focus on community healthcare and underprivileged women and child welfare aligns naturally with our ongoing grassroots programmes in Kanpur."
    ),
    (
        "NPF-072", "Emami Foundation CSR Team", "Emami Group / Emami Foundation", "Corporate Foundation",
        "India (Kolkata, West Bengal)", "contact@emamigroup.com", "",
        "Not verified in search - lookup manually", "https://www.emamiltd.in/",
        "Emami Foundation supports education, food/nutrition, healthcare, and women's empowerment initiatives across India.",
        (26, 26, 18, 6, 8), "https://www.emamiltd.in/ | https://csrbox.org/", "Draft Ready - Needs Routing",
        "Dear Emami Foundation and CSR Team,",
        "Attention: Emami Foundation — Education, Food Relief & Women's Hygiene (NayePankh Foundation)",
        "Emami Foundation's broad commitment to education, nutrition, healthcare, and women's empowerment directly mirrors our three core programmes in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-073", "Amara Raja / Rajanna Foundation Team", "Amara Raja Group (Rajanna Foundation)", "CSR Arm & Skill Centre",
        "India (Hyderabad, Telangana)", "contactus@arsdc.co.in", "",
        "Not verified in search - lookup manually", "https://www.amararaja.com/",
        "Rajanna Foundation runs education, literacy, health & nutrition, village development, and women empowerment programmes.",
        (26, 26, 18, 6, 7), "https://www.amararaja.com/ | https://arsdc.co.in/", "Draft Ready - Needs Routing",
        "Dear Amara Raja and Rajanna Foundation Team,",
        "Attention: CSR Team — Nutrition, Education & Women's Welfare (NayePankh Foundation, UP)",
        "Rajanna Foundation's focus on education, health and nutrition, and women's empowerment closely resonates with our community-led work in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-074", "Indigo Paints CSR Team", "Indigo Paints Limited", "Corporate Office & CSR Routing",
        "India (Pune, Maharashtra)", "info@indigopaints.com", "secretarial@indigopaints.com",
        "Not verified in search - lookup manually", "https://indigopaints.com/",
        "CSR policy prioritizes healthcare, sanitation, education, vocational skills, and women's empowerment.",
        (24, 25, 17, 8, 8), "https://indigopaints.com/", "Draft Ready - Needs Routing",
        "Dear Indigo Paints CSR Team,",
        "Attention: CSR Committee — Sanitation, Child Education & Food Relief (NayePankh Foundation)",
        "Indigo Paints' CSR focus on sanitation, healthcare, education, and women's empowerment aligns closely with our active field initiatives in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-075", "Aurobindo Pharma Foundation Team", "Aurobindo Pharma Foundation", "Corporate Philanthropic Arm",
        "India (Hyderabad, Telangana)", "ig@aurobindo.com", "",
        "Not verified in search - lookup manually", "https://www.aurobindo.com/",
        "Runs education, affordable healthcare, malnutrition eradication, safe water, and sanitation initiatives.",
        (26, 26, 18, 5, 7), "https://www.aurobindo.com/", "Draft Ready - Needs Routing",
        "Dear Aurobindo Pharma Foundation Team,",
        "Attention: CSR Team — Malnutrition Relief, Education & Sanitation (NayePankh Foundation)",
        "Aurobindo Pharma Foundation's work tackling malnutrition, sanitation, and education mirrors the dignified daily support we provide in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-076", "Motherson Foundation CSR Team", "Samvardhana Motherson / Motherson Foundation", "Corporate Foundation (Noida HQ)",
        "India (Noida, Uttar Pradesh)", "investorrelations@motherson.com", "",
        "Not verified in search - lookup manually", "https://www.motherson.com/",
        "Noida UP-based global auto group running education, literacy, healthcare, and women's development CSR initiatives.",
        (25, 24, 19, 5, 8), "https://www.motherson.com/ | https://thecsruniverse.com/", "Draft Ready - Needs Routing",
        "Dear Motherson Foundation and CSR Team,",
        "Attention: Motherson Foundation — Education, Women's Health & Food Relief in UP",
        "Given Motherson's strong roots in Uttar Pradesh and commitment to literacy, healthcare, and women's development, I wanted to respectfully introduce our local nonprofit work in Kanpur."
    ),
    (
        "NPF-077", "Kansai Nerolac Paints CSR Team", "Kansai Nerolac Paints Limited", "Corporate Enquiry & CSR Routing",
        "India (Mumbai, Maharashtra)", "enquiry@nerolac.com", "",
        "Not verified in search - lookup manually", "https://www.nerolac.com/",
        "CSR initiatives cover education, healthcare, and women and child welfare under Schedule VII.",
        (24, 24, 18, 6, 8), "https://www.nerolac.com/ | https://www.primeinfobase.com/", "Draft Ready - Needs Routing",
        "Dear Kansai Nerolac CSR Team,",
        "Attention: CSR Team — Child Education, Women's Welfare & Food Relief (NayePankh Foundation)",
        "Kansai Nerolac's CSR commitment to education, healthcare, and women and child welfare closely mirrors our community drives in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-078", "Berger Paints India CSR Team", "Berger Paints India Limited", "Corporate Feedback & CSR Routing",
        "India (Kolkata, West Bengal)", "consumerfeedback@bergerindia.com", "",
        "Not verified in search - lookup manually", "https://www.bergerpaints.com/",
        "CSR spans education, healthcare, sanitation, safe water, and women's empowerment.",
        (24, 24, 18, 5, 7), "https://www.bergerpaints.com/ | https://csrbox.org/", "Draft Ready - Needs Routing",
        "Dear Berger Paints CSR Team,",
        "Attention: CSR Team — Education, Sanitation & Food Relief (NayePankh Foundation, UP)",
        "Berger Paints' focus on education, sanitation, healthcare, and women's empowerment aligns closely with our active community programmes in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-079", "Bikanervala / Bikano CSR Team", "Bikanervala Foods Pvt Ltd (Bikano)", "Corporate Office (New Delhi)",
        "India (New Delhi, Delhi)", "customercare@bikano.com", "",
        "Not verified in search - lookup manually", "https://www.bikanervala.com/",
        "Major North India food brand headquartered in Delhi NCR; potential fit for food relief, nutrition, and community welfare drives.",
        (21, 25, 17, 6, 8), "https://www.bikanervala.com/ | https://www.bikano.com/", "Draft Ready - Needs Routing",
        "Dear Bikanervala / Bikano Team,",
        "Attention: CSR / Management Team — Food Relief, Child Education & Hygiene (NayePankh Foundation)",
        "As a widely respected North India food organisation, I wanted to respectfully introduce NayePankh Foundation's dignified meal-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."
    ),
    (
        "NPF-080", "Crompton Consumer Electricals CSR", "Crompton Greaves Consumer Electricals Ltd", "Corporate Support & CSR Routing",
        "India (Mumbai, Maharashtra)", "consumer.support@crompton.co.in", "",
        "Not verified in search - lookup manually", "https://www.crompton.co.in/",
        "CSR initiatives cover healthcare, sanitation, education, and skill-building across India.",
        (23, 23, 18, 5, 7), "https://www.crompton.co.in/ | https://csrbox.org/", "Draft Ready - Needs Routing",
        "Dear Crompton CSR Team,",
        "Attention: CSR Team — Sanitation, Education & Food Relief (NayePankh Foundation, UP)",
        "Crompton's CSR focus on healthcare, sanitation, and education aligns well with our ongoing grassroots programmes serving underserved families in Kanpur, Uttar Pradesh."
    ),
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

b4_rows = []
sheet_values = []
gmail_manifest = []
md_sections = [
    "# NayePankh Foundation — Batch 04 Personalised Email Drafts (India)",
    "",
    "> **Status:** DRAFT ONLY — **NOT SENT**. Review and approve before sending.",
    "> **Target:** Building toward 500 verified emails with zero duplicates & separate per-batch records.",
    "",
    "---",
]
counts = {"HOT": 0, "WARM": 0, "LOW": 0}

for idx, p in enumerate(PROSPECTS_B4, start=1):
    pid, name, company, position, country, email, cc, linkedin, website, evidence, scores, sources, status, greeting, subject, hook = p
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
    assert "https://nayepankh.com/donate?ref=shiv3879" in body

    body_file = SCRATCH / f"{pid}.md"
    body_file.write_text(body, encoding="utf-8")

    gmail_manifest.append({
        "id": pid,
        "to": email,
        "cc": cc,
        "subject": subject,
        "body_file": str(body_file),
    })

    md_sections.extend([
        "",
        f"## {idx}. {pid} — {name} ({company}) | Score: {total} | {priority}",
        f"- **To:** `{email}`" + (f" | **CC:** `{cc}`" if cc else ""),
        f"- **Subject:** {subject}",
        "",
        body.strip(),
        "",
        "---",
    ])

    row_dict = {
        "ID": pid,
        "Name": name,
        "Company": company,
        "Position": position,
        "Country": country,
        "Email": email,
        "LinkedIn": linkedin,
        "Website": website,
        "Charity Evidence": evidence,
        "Lead Score": str(total),
        "Priority": priority,
        "Research Sources": sources,
        "Email Draft": body.strip(),
        "Contact Status": status,
        "Date Contacted": "",
        "Follow-up Date": "",
        "Response": "",
        "Donation Status": "Not Contacted",
    }
    b4_rows.append(row_dict)
    sheet_values.append([row_dict[h] for h in headers])

# Save standalone Batch 04 CSV
with B4_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(b4_rows)

# Append to Master CSV
with MASTER_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(existing_rows + b4_rows)

B4_DRAFTS_MD.write_text("\n".join(md_sections), encoding="utf-8")
MANIFEST.write_text(json.dumps(gmail_manifest, indent=2, ensure_ascii=False), encoding="utf-8")

# Build standalone Batch 04 Report
report_lines = [
    "# NayePankh Foundation — Batch 04 Report & 500-Email Counter",
    "",
    "**Date:** 2026-12-21 | **Target:** 500 Emails before 2026-12-27",
    "",
    "| Batch | IDs | Researched | Drafted | Sent | Bounced | Delivered | Active Replies/Tickets |",
    "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    "| Pre-Batch (Dec 18) | Gmail Sent | 47 | 47 | 47 | — | — | 1 (Reliance auto) |",
    "| Batch 01 (Dec 19) | NPF-001 to NPF-020 | 20 | 19 | 19 | 3 | 16 | 0 |",
    "| Batch 02 (Dec 19) | NPF-021 to NPF-040 | 20 | 20 | 20 | 2 | 18 | 4 (Usha, SBI, HDFC, Nanhi Kali, Mankind = 5!) |",
    "| Batch 03 (Dec 20) | NPF-041 to NPF-060 | 20 | 20 | 20 | 1 | 19 | 4 (Nestle, Haldiram, ITC, Marico) |",
    f"| Batch 04 (Dec 21) | NPF-061 to NPF-080 | 20 | 20 | 0 (Drafts Ready) | 0 | 0 | 0 |",
    "| **PIPELINE TOTAL** | **NPF-001 to NPF-080** | **80** | **79** | **59** | **6** | **53** | **9** |",
    "| **GMAIL ALL-TIME TOTAL (incl. Dec 18)** | — | **127** | **126** | **106** | — | — | **10** |",
    "",
    "**Remaining to reach 500 Sent (incl. Dec 18):** **394** emails (5 days left: ~79/day — note: keep daily Gmail volume safe & mix in WhatsApp/LinkedIn/alumni/local Kanpur SME outreach for faster donations before Dec 27!).",
    "",
    "## Batch 04 Breakdown",
    f"- **HOT:** {counts['HOT']} | **WARM:** {counts['WARM']} | **LOW:** {counts['LOW']}",
    "- **Standalone CSV:** `d:\\donner\\batches\\batch_04_prospects.csv`",
    "- **Standalone Drafts:** `d:\\donner\\batches\\batch_04_email_drafts.md`",
]
B4_REPORT_MD.write_text("\n".join(report_lines), encoding="utf-8")

# Progress counter JSON
counter = {
    "target_emails": 500,
    "deadline": "2026-12-27",
    "pre_batch_dec18_sent": 47,
    "batches": {
        "batch_01": {"ids": "NPF-001..020", "researched": 20, "drafted": 19, "sent": 19, "bounced": 3, "delivered": 16, "file": "d:\\donner\\batch_01_report.md"},
        "batch_02": {"ids": "NPF-021..040", "researched": 20, "drafted": 20, "sent": 20, "bounced": 2, "delivered": 18, "file": "d:\\donner\\batch_02_report.md"},
        "batch_03": {"ids": "NPF-041..060", "researched": 20, "drafted": 20, "sent": 20, "bounced": 1, "delivered": 19, "file": "d:\\donner\\batch_03_report.md"},
        "batch_04": {"ids": "NPF-061..080", "researched": 20, "drafted": 20, "sent": 0, "bounced": 0, "delivered": 0, "file": "d:\\donner\\batches\\batch_04_prospects.csv"},
    },
    "pipeline_total_researched": 80,
    "pipeline_total_sent": 59,
    "all_time_sent_incl_dec18": 106,
    "remaining_to_500_sent_incl_dec18": 394,
}
COUNTER_JSON.write_text(json.dumps(counter, indent=2), encoding="utf-8")

# Google Sheet Batch payload: append DonorPipeline!A62:R81 + build live BatchCounter tab!
counter_rows = [
    ["Batch", "ID Range", "Date", "Researched", "Drafted", "Sent", "Bounced", "Delivered", "Active Replies / Tickets", "Status", "File / Location"],
    ["Pre-Batch 00 (Earlier)", "Gmail Sent", "2026-12-18", 47, 47, 47, 0, 47, 1, "Sent (Before Tracker)", "Gmail Sent Mail"],
    ["Batch 01", "NPF-001 to NPF-020", "2026-12-19", 20, 19, 19, 3, 16, 0, "Sent (1 held back)", "batch_01_email_drafts.md"],
    ["Batch 02", "NPF-021 to NPF-040", "2026-12-19", 20, 20, 20, 2, 18, 5, "Sent (Usha/SBI/HDFC/Nanhi/Mankind)", "batch_02_email_drafts.md"],
    ["Batch 03", "NPF-041 to NPF-060", "2026-12-20", 20, 20, 20, 1, 19, 4, "Sent (Nestle/Haldiram/ITC/Marico)", "batch_03_email_drafts.md"],
    ["Batch 04", "NPF-061 to NPF-080", "2026-12-21", 20, 20, 0, 0, 0, 0, "Drafts Ready - Pending Approval", "batches/batch_04_prospects.csv"],
    ["TOTAL (Tracked Pipeline)", "NPF-001+", "", "=SUM(D3:D6)", "=SUM(E3:E6)", "=SUM(F3:F6)", "=SUM(G3:G6)", "=SUM(H3:H6)", "=SUM(I3:I6)", "", ""],
    ["GRAND TOTAL (incl. Dec 18)", "ALL TIME", "", "=SUM(D2:D6)", "=SUM(E2:E6)", "=SUM(F2:F6)", "=SUM(G2:G6)", "=SUM(H2:H6)", "=SUM(I2:I6)", "", ""],
    ["", "", "", "", "", "", "", "", "", "", ""],
    ["500-EMAIL TARGET TRACKER", "Value", "", "", "", "", "", "", "", "", ""],
    ["Target Emails Before Dec 27", 500, "", "", "", "", "", "", "", "", ""],
    ["Total Sent So Far (All Time)", "=F8", "", "", "", "", "", "", "", "", ""],
    ["Remaining Emails Needed", "=B11-B12", "", "", "", "", "", "", "", "", ""],
    ["Progress %", "=B12/B11", "", "", "", "", "", "", "", "", ""],
]

sheet_ops = [
    {"op": "write", "range": "DonorPipeline!A62:R81", "data": sheet_values},
    {"op": "write", "range": "BatchCounter!A1:K14", "data": counter_rows},
]
SHEET_PAYLOAD.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"SUCCESS: Batch 04 built ({len(b4_rows)} rows), Master CSV now {len(existing_rows) + len(b4_rows)} rows")
print(f"Batch 04 breakdown: {counts}")
print("Separate files created in d:\\donner\\batches\\")
