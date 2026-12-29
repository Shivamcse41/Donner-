import csv
import json
import re
from pathlib import Path

CSV_PATH = Path(r"d:\donner\nayepankh_donor_pipeline.csv")
DRAFTS_MD = Path(r"d:\donner\batch_03_email_drafts.md")
SCRATCH = Path(r"C:\Users\PC\.gemini\antigravity\brain\00d9623e-3c07-4aae-b038-587777007b8e\scratch\gmail_bodies_b3")
SCRATCH.mkdir(parents=True, exist_ok=True)
SHEET_PAYLOAD = SCRATCH / "sheet_batch03_payload.json"
MANIFEST = SCRATCH / "manifest.json"

with CSV_PATH.open(encoding="utf-8-sig") as f:
    existing_rows = list(csv.DictReader(f))

existing_ids = {r["ID"].strip().upper() for r in existing_rows}
existing_emails = {r["Email"].strip().lower() for r in existing_rows}
existing_names = {r["Name"].strip().lower() for r in existing_rows}
headers = list(existing_rows[0].keys())

# Blocklist from Dec 18 Sent Mail audit (prevent repeats of pre-Batch-01 outreach!)
DEC18_BLOCKLIST = [
    "baif", "mmtc", "engineers india", "concor", "hpcl", "indianoil", "ongc",
    "ptc india", "gail", "idfc first", "linde india", "pernod ricard", "glenmark",
    "infosys", "anil agarwal", "nand ghar", "mahendra foundation", "bangur impact",
    "shree cement", "urvi ashok piramal", "jindal foundation", "jamnalal bajaj",
    "tata trusts", "reliance foundation", "godrej foundation", "mazumdar shaw medical",
]

text = DRAFTS_MD.read_text(encoding="utf-8")
sections = re.split(r"\n---\n", text)
drafts_by_id = {}
gmail_manifest = []

for sec in sections:
    hdr = re.search(r"##\s+\d+\.\s+(NPF-\d{3})\s+—\s+([^\n|]+)\|\s+Score:\s+(\d+)\s+\|\s+(HOT|WARM)", sec)
    if not hdr:
        continue
    npf_id, label, score, priority = hdr.group(1), hdr.group(2).strip(), int(hdr.group(3)), hdr.group(4)
    to_m = re.search(r"-\s+\*\*To:\*\*\s+`([^`]+)`", sec)
    cc_m = re.search(r"-\s+\*\*CC:\*\*\s+`([^`]+)`", sec)
    subj_m = re.search(r"-\s+\*\*Subject:\*\*\s+([^\n]+)", sec)
    assert to_m and subj_m, f"Missing To/Subject for {npf_id}"

    body_idx = sec.find("\nDear ")
    assert body_idx != -1, f"Missing greeting for {npf_id}"
    body = sec[body_idx + 1:].strip()
    assert "https://nayepankh.com/donate?ref=shiv3879" in body, f"Missing donate URL in {npf_id}"

    body_file = SCRATCH / f"{npf_id}.md"
    body_file.write_text(body + "\n", encoding="utf-8")

    drafts_by_id[npf_id] = body
    gmail_manifest.append({
        "id": npf_id,
        "label": label,
        "score": score,
        "priority": priority,
        "to": to_m.group(1).strip(),
        "cc": cc_m.group(1).strip() if cc_m else "",
        "subject": subj_m.group(1).strip(),
        "body_file": str(body_file),
    })

assert len(gmail_manifest) == 20, f"Expected 20 drafts, got {len(gmail_manifest)}"

PROSPECTS_B3 = [
    ("NPF-041", "Dalmia Bharat Foundation CSR Team", "Dalmia Bharat Foundation (DBF)", "Corporate Foundation (Noida HQ)", "India (Noida, Uttar Pradesh)", "csr@dalmiabharat.com", "Not verified in search - lookup manually", "https://www.dalmiabharatfoundation.org/", "UP-based foundation running social infrastructure (education, health, sanitation), skilling (DIKSHa), and livelihoods. Alt: corpcomm@dalmiabharat.com.", (28, 27, 19, 10, 9), "https://www.dalmiabharatfoundation.org/ | https://www.dalmiabharat.com/ | https://www.dalmiacement.com/", "Draft Ready - Pending Approval"),
    ("NPF-042", "Adani Foundation CSR Team", "Adani Foundation", "Corporate Foundation", "India (Ahmedabad, Gujarat)", "adaniact@adanifoundation.com", "Not verified in search - lookup manually", "https://www.adanifoundation.org/", "Implements nationwide CSR across education, health & nutrition, sustainable livelihoods, and women's empowerment.", (30, 27, 20, 9, 8), "https://www.adanifoundation.org/ | https://www.adani.com/", "Draft Ready - Pending Approval"),
    ("NPF-043", "TPCDT CSR Team", "Tata Power Community Development Trust (TPCDT)", "Corporate Foundation (Tata Power CSR)", "India (Mumbai, Maharashtra)", "tpcdt-trust@tatapower.com", "Not verified in search - lookup manually", "https://www.tatapower.com/", "Tata Power's CSR trust focused on education, employability, women & marginalized empowerment. Distinct from Tata Trusts (Dec 18).", (29, 26, 19, 9, 9), "https://www.tatapower.com/", "Draft Ready - Pending Approval"),
    ("NPF-044", "L&T Public Charitable Trust (LTPCT)", "Larsen & Toubro Limited", "Philanthropic Trust & Sustainability Desk", "India (Mumbai, Maharashtra)", "infoltpct@larsentoubro.com", "Not verified in search - lookup manually", "https://www.lnttrust.org/", "L&T's charitable trust supporting education, community health, skilling, and women's empowerment. Alt: sustainability@larsentoubro.com.", (29, 26, 19, 9, 9), "https://www.lnttrust.org/ | https://www.lntsustainability.com/ | https://www.larsentoubro.com/", "Draft Ready - Pending Approval"),
    ("NPF-045", "Cognizant Foundation India Team", "Cognizant Foundation India", "Corporate Foundation (CSR Arm)", "India (Chennai, Tamil Nadu)", "cognizantfoundation@cognizant.com", "Not verified in search - lookup manually", "https://www.cognizantfoundation.org/", "Runs Future4All (education & inclusion) and Health4All (child development, women's health, preventive care).", (29, 27, 19, 9, 9), "https://www.cognizantfoundation.org/ | https://csrbox.org/", "Draft Ready - Pending Approval"),
    ("NPF-046", "Persistent Foundation CSR Team", "Persistent Foundation (Persistent Systems)", "Corporate Foundation (CSR Arm)", "India (Pune, Maharashtra)", "core_foundation@persistent.com", "Not verified in search - lookup manually", "https://www.persistentfoundation.org/", "Supports children's & women's healthcare, education scholarships, digital labs, and community development.", (29, 27, 18, 9, 9), "https://www.persistentfoundation.org/", "Draft Ready - Pending Approval"),
    ("NPF-047", "Hinduja Foundation CSR Team", "Hinduja Foundation", "Corporate Foundation", "India (Mumbai, Maharashtra)", "foundation@hindujagroup.com", "Not verified in search - lookup manually", "https://www.hindujafoundation.org/", "Drives healthcare, education, skilling, water stewardship, and rural development programmes across India.", (29, 25, 20, 9, 8), "https://www.hindujafoundation.org/", "Draft Ready - Pending Approval"),
    ("NPF-048", "Srinivasan Services Trust (SST) Team", "Srinivasan Services Trust (TVS CSR)", "CSR Arm (TVS Group)", "India (Chennai, Tamil Nadu)", "sst@tvssst.org", "Not verified in search - lookup manually", "https://www.tvssst.org/", "TVS Group's social arm driving education, healthcare, economic development, and women's social development.", (29, 26, 19, 9, 8), "https://www.tvssst.org/ | https://csrbox.org/", "Draft Ready - Pending Approval"),
    ("NPF-049", "Cummins India Foundation Team", "Cummins India Foundation (CIF)", "Corporate Foundation", "India (Pune, Maharashtra)", "indiacr@cummins.com", "Not verified in search - lookup manually", "https://www.cummins.com/", "Focuses on education, equality of opportunity, environment, and local community infrastructure.", (28, 25, 19, 9, 9), "https://www.cummins.com/ | https://csrbox.org/", "Draft Ready - Pending Approval"),
    ("NPF-050", "AMM Foundation Team", "AMM Foundation (Murugappa Group)", "Philanthropic Arm (Murugappa Group)", "India (Chennai, Tamil Nadu)", "secretary@ammfoundation.org", "Not verified in search - lookup manually", "https://www.ammfoundation.org/", "Murugappa Group foundation running schools, scholarships, hospitals, and mobile health units.", (28, 25, 19, 9, 8), "https://www.ammfoundation.org/ | https://www.murugappa.com/", "Draft Ready - Pending Approval"),
    ("NPF-051", "Goodearth / Eicher Group Foundation", "Eicher Group Foundation / Goodearth Education Foundation", "Corporate Foundations (Eicher / VECV)", "India (New Delhi, Delhi)", "gef@eicher.co.in", "Not verified in search - lookup manually", "https://www.eicher.in/", "Prioritizes primary & girl-child education, maternal/child healthcare, and women's empowerment. Alt: pkjain@vecv.in.", (28, 26, 19, 9, 8), "https://www.eicher.in/ | https://www.vecv.in/ | https://www.zaubacorp.com/", "Draft Ready - Pending Approval"),
    ("NPF-052", "Ambereen Ali Shah", "Nestle India Limited", "Head - Corporate Communications (CSR Routing)", "India (Gurugram, Haryana)", "ambereen.shah@in.nestle.com", "Not verified in search - lookup manually", "https://www.nestle.in/", "Nestle India CSR covers Healthy Kids nutrition education, Project Jagriti, WASH hygiene, and girl-child education. Alt: WeCare@in.nestle.com.", (28, 27, 19, 8, 9), "https://www.nestle.in/ | https://www.nestleprofessional.in/", "Draft Ready - Needs Routing"),
    ("NPF-053", "Billion Hearts Beating Foundation", "Billion Hearts Beating Foundation (Apollo)", "Corporate Health Foundation", "India (New Delhi, Delhi)", "info@billionheartsbeating.org", "Not verified in search - lookup manually", "https://billionheartsbeating.com/", "Apollo Hospitals CSR foundation supporting preventive healthcare, health & nutrition camps, and community care.", (27, 25, 18, 9, 8), "https://billionheartsbeating.com/", "Draft Ready - Pending Approval"),
    ("NPF-054", "Ms. Suneeta Reddy", "Apollo Hospitals Enterprise Ltd", "Managing Director (CSR Routing)", "India (Chennai, Tamil Nadu)", "Suneetareddy@apollohospitals.com", "Not verified in search - lookup manually", "https://www.apollohospitals.com/", "MD of Apollo Hospitals overseeing CSR pillars including SACHI child health, nutrition, and rural women's healthcare.", (27, 25, 20, 8, 9), "https://www.apollohospitals.com/", "Draft Ready - Needs Routing"),
    ("NPF-055", "Aurko Dasgupta / Mission Sunehra Kal CSR", "ITC Limited", "Corporate Queries & CSR Routing", "India (Kolkata, West Bengal)", "contactus@itc.in", "Not verified in search - lookup manually", "https://www.itcportal.com/", "ITC's flagship Mission Sunehra Kal CSR spans women's empowerment, education, health, nutrition, and rural livelihoods.", (29, 25, 20, 5, 6), "https://www.itcportal.com/ | https://www.foundationcenter.org/", "Draft Ready - Needs Routing"),
    ("NPF-056", "Bosch India CSR / Social Engagement", "Bosch India Foundation", "Corporate Social Engagement Desk", "India (Bengaluru, Karnataka)", "Connect@in.bosch.com", "Not verified in search - lookup manually", "https://www.bosch.in/", "Runs Kishori Manch (women/adolescent girl empowerment), education, healthcare, and skilling initiatives.", (28, 25, 19, 7, 8), "https://www.bosch.in/ | https://www.bosch-softwaretechnologies.com/", "Draft Ready - Needs Routing"),
    ("NPF-057", "UNM Foundation (Torrent Group)", "UNM Foundation / Torrent Group", "Corporate Foundation", "India (Ahmedabad, Gujarat)", "cs@torrentpower.com", "Not verified in search - lookup manually", "https://www.unmfoundation.com/", "Named after Shri U.N. Mehta; supports community healthcare, Shiksha Setu education, and women's vocational training.", (26, 25, 19, 6, 8), "https://www.unmfoundation.com/ | https://www.zaubacorp.com/", "Draft Ready - Needs Routing"),
    ("NPF-058", "Zydus Foundation CSR Team", "Zydus Foundation (Zydus Lifesciences)", "Section 8 CSR Arm", "India (Ahmedabad, Gujarat)", "dhavalsoni@zyduslife.com", "Not verified in search - lookup manually", "https://zydusfoundation.com/", "Section 8 arm managing healthcare facilities, medical access, and rural education programmes.", (26, 24, 18, 6, 8), "https://zydusfoundation.com/ | https://www.zyduswellness.com/", "Draft Ready - Needs Routing"),
    ("NPF-059", "Marico Innovation Foundation (MIF)", "Marico Innovation Foundation", "Philanthropic / Innovation Arm (Marico)", "India (Mumbai, Maharashtra)", "mif@marico.com", "Not verified in search - lookup manually", "https://www.maricoinnovationfoundation.org/", "Founded by Harsh Mariwala; supports social/environmental innovation scale-ups rather than direct food/pad grants (asked for ecosystem guidance).", (27, 17, 17, 9, 8), "https://www.maricoinnovationfoundation.org/ | https://www.marico.com/", "Draft Ready - Ecosystem Inquiry"),
    ("NPF-060", "Haldiram Educational Society / CSR Team", "Haldiram Snacks Food Pvt Ltd", "Corporate Office & Educational Society (Noida)", "India (Noida, Uttar Pradesh)", "customercare@haldiram.com", "Not verified in search - lookup manually", "https://www.haldiram.com/", "Noida/UP food giant running Haldiram Educational Society, Skill Academy, and regional school/health initiatives.", (24, 24, 17, 4, 7), "https://www.haldiram.com/ | https://haldiram-csr.com/ | https://csrbox.org/", "Draft Ready - Needs Routing"),
]

new_rows = []
sheet_values = []
counts = {"HOT": 0, "WARM": 0, "LOW": 0}

for p in PROSPECTS_B3:
    pid, name, company, position, country, email, linkedin, website, evidence, scores, sources, status = p
    combined = f"{name} {company}".lower()
    for blk in DEC18_BLOCKLIST:
        assert blk not in combined, f"DEC 18 BLOCKLIST HIT ({blk}) in {pid}: {company}"
    assert pid.upper() not in existing_ids, f"Duplicate ID: {pid}"
    assert email.lower() not in existing_emails, f"Duplicate email: {email}"
    assert name.lower() not in existing_names, f"Duplicate name: {name}"

    existing_ids.add(pid.upper())
    existing_emails.add(email.lower())
    existing_names.add(name.lower())

    total = sum(scores)
    priority = "HOT" if total >= 80 else ("WARM" if total >= 60 else "LOW")
    counts[priority] += 1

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
        "Email Draft": drafts_by_id[pid],
        "Contact Status": status,
        "Date Contacted": "",
        "Follow-up Date": "",
        "Response": "",
        "Donation Status": "Not Contacted",
    }
    new_rows.append(row_dict)
    sheet_values.append([row_dict[h] for h in headers])

# Also update Usha International (NPF-040, row 41) and SBI Foundation (NPF-028, row 29) in local CSV
for r in existing_rows:
    if r["ID"] == "NPF-040":
        r["Contact Status"] = "Replied - Shared Contact Details (2026-12-20)"
        r["Response"] = "Sent Shivam (+91 9142841324) + official helplines (+91 8318500748 / +91 8115898988)"
    elif r["ID"] == "NPF-028":
        r["Contact Status"] = "Forwarded to md@sbifoundation.co.in (2026-12-20)"
        r["Response"] = "Forwarded as requested by SBI auto-reply"

all_rows = existing_rows + new_rows
with CSV_PATH.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(all_rows)

MANIFEST.write_text(json.dumps(gmail_manifest, indent=2, ensure_ascii=False), encoding="utf-8")

sheet_ops = [
    {"op": "write", "range": "DonorPipeline!N41", "data": [["Replied - Shared Contact Details (2026-12-20)"]]},
    {"op": "write", "range": "DonorPipeline!Q41", "data": [["Sent Shivam (+91 9142841324) + official helplines (+91 8318500748 / +91 8115898988)"]]},
    {"op": "write", "range": "DonorPipeline!N29", "data": [["Forwarded to md@sbifoundation.co.in (2026-12-20)"]]},
    {"op": "write", "range": "DonorPipeline!Q29", "data": [["Forwarded as requested by SBI auto-reply"]]},
    {"op": "write", "range": "DonorPipeline!A42:R61", "data": sheet_values},
]
SHEET_PAYLOAD.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"SUCCESS: Appended {len(new_rows)} unique Batch 03 rows (total CSV rows: {len(all_rows)})")
print(f"Batch 03 breakdown: {counts}")
print(f"Dec 18 blocklist + Batch 01 + Batch 02 duplicates: 0")
