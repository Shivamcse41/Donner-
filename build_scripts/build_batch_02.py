import csv
import json
import re
from pathlib import Path

CSV_PATH = Path(r"d:\donner\nayepankh_donor_pipeline.csv")
DRAFTS_MD = Path(r"d:\donner\batch_02_email_drafts.md")
SCRATCH = Path(r"C:\Users\PC\.gemini\antigravity\brain\00d9623e-3c07-4aae-b038-587777007b8e\scratch\gmail_bodies_b2")
SCRATCH.mkdir(parents=True, exist_ok=True)
SHEET_PAYLOAD = SCRATCH / "sheet_batch02_payload.json"
MANIFEST = SCRATCH / "manifest.json"

# Load existing CSV for strict duplicate prevention
with CSV_PATH.open(encoding="utf-8-sig") as f:
    existing_rows = list(csv.DictReader(f))

existing_ids = {r["ID"].strip().upper() for r in existing_rows}
existing_emails = {r["Email"].strip().lower() for r in existing_rows}
existing_names = {r["Name"].strip().lower() for r in existing_rows}
headers = list(existing_rows[0].keys())

# Parse Batch 02 drafts from markdown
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

PROSPECTS_B2 = [
    ("NPF-021", "Nusrat Pathan", "HDFC Bank (Parivartan CSR)", "Head - CSR & Sustainability", "India (Mumbai, Maharashtra)", "nusrat.pathan@hdfcbank.com", "Not verified in search - lookup manually", "https://www.hdfcbank.com/", "Leads HDFC Bank Parivartan CSR across education, healthcare, sanitation, hygiene, rural development, and women's empowerment. Alt: csr@hdfcbank.com.", (30, 27, 20, 10, 10), "https://www.banktrack.org/ | https://www.hdfc.bank.in/ | https://economictimes.indiatimes.com/", "Draft Ready - Pending Approval"),
    ("NPF-022", "Gayatri Divecha", "Godrej Industries Ltd (Good & Green)", "Head - Good & Green (CSR & Sustainability)", "India (Mumbai, Maharashtra)", "gayatri.divecha@godrejinds.com", "Not verified in search - lookup manually", "https://www.godrejinds.com/", "Heads Godrej's Good & Green CSR & sustainability portfolio covering community welfare, employability, women's empowerment, and health. Direct email from NSE filing.", (29, 26, 20, 10, 10), "https://www.nseindia.com/ | https://www.entrepreneurindia.com/", "Draft Ready - Pending Approval"),
    ("NPF-023", "Saurabh Singh / Vineet Rungta", "ICICI Foundation for Inclusive Growth", "President / Vice President", "India (Mumbai, Maharashtra)", "Vineet.rungta@icicifoundation.org", "Not verified in search - lookup manually", "https://www.icicifoundation.org/", "ICICI Group's social arm running nationwide elementary education, primary healthcare, skill development, and sustainable livelihood projects. Alt: info@icicifoundation.org.", (30, 26, 20, 10, 9), "https://www.icicifoundation.org/ | https://csrbox.org/", "Draft Ready - Pending Approval"),
    ("NPF-024", "Project Nanhi Kali / K. C. Mahindra Education Trust", "Mahindra Group (KCMET)", "CSR Education Trust / Girl Child Program", "India (Mumbai, Maharashtra)", "support@nanhikali.org", "Not verified in search - lookup manually", "https://www.nanhikali.org/", "Flagship Mahindra programme educating underprivileged girls across India. Alt contacts: dmello.sabina@mahindra.com, roche.lavina@mahindra.com.", (30, 27, 19, 9, 9), "https://www.nanhikali.org/ | https://www.kcmet.org/", "Draft Ready - Pending Approval"),
    ("NPF-025", "Dr. G Chandrasekhar Gowda", "Sun Pharmaceutical Industries Ltd", "AVP & Head - CSR", "India (Mumbai, Maharashtra)", "csr.mumbai@sunpharma.com", "Not verified in search - lookup manually", "https://sunpharma.com/", "Heads Sun Pharma CSR across community healthcare, education, sanitation, and social welfare initiatives across India.", (28, 26, 19, 9, 10), "https://sunpharma.com/", "Draft Ready - Pending Approval"),
    ("NPF-026", "Kurush Irani", "Bajaj Beyond / Bajaj Finserv CSR", "President & Group Head - CSR", "India (Pune, Maharashtra)", "info@bajajbeyond.co.in", "Not verified in search - lookup manually", "https://www.bajajbeyond.co.in/", "Leads Bajaj Group's umbrella CSR platform (Bajaj Finserv & Bajaj Auto) spanning education, youth skilling, healthcare, and community development. Alt: csr@bajajautofoundation.co.in.", (29, 25, 20, 8, 10), "https://www.bajajbeyond.co.in/ | https://www.aboutbajajfinserv.com/ | https://bajajautofoundation.org/", "Draft Ready - Pending Approval"),
    ("NPF-027", "Axis Bank Foundation CSR Team", "Axis Bank Foundation (ABF)", "Corporate Foundation (CSR Arm)", "India (Mumbai, Maharashtra)", "foundation@axisbank.com", "Not verified in search - lookup manually", "https://www.axisbankfoundation.org/", "Axis Bank's CSR arm funding equitable education, women-focused empowerment, financial inclusion, and sustainable livelihoods across India.", (29, 26, 20, 9, 8), "https://www.axisbankfoundation.org/ | https://csrbox.org/", "Draft Ready - Pending Approval"),
    ("NPF-028", "SBI Foundation Leadership Team", "SBI Foundation", "Corporate Foundation (State Bank of India CSR)", "India (Mumbai, Maharashtra)", "md.sbifoundation@sbi.co.in", "Not verified in search - lookup manually", "https://www.sbifoundation.in/", "SBI's CSR arm driving pan-India education, healthcare, women's empowerment, livelihood, and rural development programmes. Alt: coo@sbifoundation.org.", (29, 26, 20, 9, 8), "https://www.zaubacorp.com/ | https://mybharat.gov.in/ | https://www.organdonor.in/", "Draft Ready - Pending Approval"),
    ("NPF-029", "LHWRF CSR Team", "Lupin Human Welfare & Research Foundation", "CSR Arm (Lupin Limited)", "India (Pune / New Delhi)", "infolhwrf@lupin.com", "Not verified in search - lookup manually", "https://www.lupinfoundation.in/", "Lupin's dedicated CSR foundation running health, education, women's empowerment, nutrition, and rural livelihood initiatives across India.", (29, 27, 18, 9, 8), "https://www.lupinfoundation.in/ | https://give.do/", "Draft Ready - Pending Approval"),
    ("NPF-030", "Dr. Reddy's Foundation CSR Team", "Dr. Reddy's Foundation (DRF)", "CSR / Not-for-Profit Arm", "India (Hyderabad, Telangana)", "info@drreddysfoundation.org", "Not verified in search - lookup manually", "https://drreddysfoundation.org/", "Runs education, healthcare, inclusion, skill development, and rural livelihood initiatives across India.", (29, 26, 18, 9, 8), "https://drreddysfoundation.org/ | https://avpn.asia/", "Draft Ready - Pending Approval"),
    ("NPF-031", "Asian Paints CSR Team", "Asian Paints Limited", "Corporate Social Responsibility Desk", "India (Mumbai, Maharashtra)", "csr@asianpaints.com", "Not verified in search - lookup manually", "https://www.asianpaints.com/", "Dedicated CSR desk managing healthcare, hygiene, education, water, and community development initiatives across India.", (28, 26, 19, 9, 8), "https://www.asianpaints.com/", "Draft Ready - Pending Approval"),
    ("NPF-032", "DLF Foundation CSR Team", "DLF Foundation", "Corporate Foundation (DLF Ltd CSR)", "India (Gurugram, Haryana)", "dlf-foundation@dlf.in", "Not verified in search - lookup manually", "https://www.dlffoundation.in/", "Operates DLF CARES education, healthcare, social sustainability, and women/skilling initiatives across NCR & India.", (28, 26, 19, 9, 8), "https://www.dlffoundation.in/ | https://www.dlf.in/", "Draft Ready - Pending Approval"),
    ("NPF-033", "Ambuja Foundation Leadership Team", "Ambuja Foundation", "Corporate / Independent Foundation", "India (Mumbai, Maharashtra)", "ceooffice@ambujafoundation.com", "Not verified in search - lookup manually", "https://www.ambujafoundation.org/", "Runs pan-India health, women's empowerment, education, water resource management, and rural development programmes.", (29, 25, 18, 9, 8), "https://www.ambujafoundation.org/ | https://csrbox.org/", "Draft Ready - Pending Approval"),
    ("NPF-034", "Kotak Education Foundation CSR Team", "Kotak Education Foundation (KEF)", "CSR Arm (Kotak Mahindra Group)", "India (Mumbai, Maharashtra)", "contact@kotakeducation.org", "Not verified in search - lookup manually", "https://kotakeducationfoundation.org/", "Kotak Group's primary CSR arm advancing schooling transformations, health interventions, and livelihoods for underserved children.", (29, 25, 19, 8, 8), "https://kotakeducationfoundation.org/ | https://www.kotakneo.com/", "Draft Ready - Pending Approval"),
    ("NPF-035", "Havells / QRG Foundation CSR Team", "Havells India Ltd / QRG Foundation", "Corporate Headquarters CSR", "India (Noida, Uttar Pradesh)", "compliance@qrgihl.com", "Not verified in search - lookup manually", "https://www.havells.com/", "UP-based group operating large-scale Mid-Day Meal kitchens, foundational literacy, and school sanitation/girl-child toilet drives. Note: compliance email; request routing to CSR team.", (28, 29, 18, 5, 8), "https://www.havells.com/ | https://qrgihl.com/ | https://csrbox.org/", "Draft Ready - Needs Routing"),
    ("NPF-036", "IndusInd Bank CSR Desk (Sattvam)", "IndusInd Bank Limited", "CSR & Sustainability Desk", "India (Mumbai, Maharashtra)", "sattvam@indusind.com", "Not verified in search - lookup manually", "https://www.indusind.com/", "Dedicated CSR desk supporting education, healthcare, sustainable livelihoods, and women/girl initiatives such as IndusInd Girl Power.", (26, 26, 18, 9, 7), "https://www.indusind.bank.in/", "Draft Ready - Pending Approval"),
    ("NPF-037", "Mankind Pharma CSR Team", "Mankind Pharma Limited", "Corporate Headquarters CSR", "India (New Delhi, Delhi)", "contact@mankindpharma.com", "Not verified in search - lookup manually", "https://www.mankindpharma.com/", "Delhi-headquartered pharma group supporting community healthcare, education, women's empowerment, and hygiene initiatives. Note: general contact email; request CSR routing.", (24, 25, 18, 6, 7), "https://www.mankindpharma.com/", "Draft Ready - Needs Routing"),
    ("NPF-038", "Wipro Foundation / Wipro Cares Team", "Wipro Foundation / Wipro Cares", "CSR Arm (Wipro Limited)", "India (Bengaluru, Karnataka)", "wipro.foundation@wipro.com", "Not verified in search - lookup manually", "https://wiprofoundation.org/", "Runs education and primary healthcare programmes; requires formal portal applications for NGO grants (emailed briefly to ask about portal windows).", (29, 23, 15, 5, 7), "https://wiprofoundation.org/ | https://www.wipro.com/ | https://csrbox.org/", "Draft Ready - Portal Only"),
    ("NPF-039", "Relaxo Foundation CSR Team", "Relaxo Foundation (Relaxo Footwears Ltd)", "Corporate Foundation", "India (New Delhi, Delhi)", "rfl@relaxofootwear.com", "Not verified in search - lookup manually", "https://www.relaxofootwear.com/", "Delhi NCR group running remedial education and vocational training for children, youth, and women.", (24, 23, 15, 7, 7), "https://www.relaxofootwear.com/ | https://www.primeinfobase.com/", "Draft Ready - Pending Approval"),
    ("NPF-040", "Usha International CSR Team", "Usha International Limited", "Corporate CSR Desk (Usha Silai School)", "India (Gurugram, Haryana)", "corporate@usha.com", "Not verified in search - lookup manually", "https://www.usha.com/", "Runs flagship Usha Silai School women's livelihood programme plus localized education initiatives.", (25, 22, 15, 6, 7), "https://www.usha.com/ | https://www.ushasew.com/", "Draft Ready - Needs Routing"),
]

new_rows = []
sheet_values = []
counts = {"HOT": 0, "WARM": 0, "LOW": 0}
duplicates_excluded = 0

for p in PROSPECTS_B2:
    pid, name, company, position, country, email, linkedin, website, evidence, scores, sources, status = p
    if pid.upper() in existing_ids or email.lower() in existing_emails or name.lower() in existing_names:
        duplicates_excluded += 1
        raise ValueError(f"DUPLICATE DETECTED: {pid} / {name} / {email}")

    existing_ids.add(pid.upper())
    existing_emails.add(email.lower())
    existing_names.add(name.lower())

    total = sum(scores)
    priority = "HOT" if total >= 80 else ("WARM" if total >= 60 else "LOW")
    counts[priority] += 1
    draft = drafts_by_id[pid]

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
        "Email Draft": draft,
        "Contact Status": status,
        "Date Contacted": "",
        "Follow-up Date": "",
        "Response": "",
        "Donation Status": "Not Contacted",
    }
    new_rows.append(row_dict)
    sheet_values.append([row_dict[h] for h in headers])

# Update the 3 Batch 01 bounced rows in local CSV too
bounce_updates = {
    "NPF-002": ("Sent - Direct Email Bounced (CC jbf@jubl.com delivered)", "Direct vivek_prakash@jubl.com bounced (550 5.4.1)"),
    "NPF-009": ("Bounced - Submit via edelgive.org form", "NXDOMAIN on edelgivefoundation.org"),
    "NPF-017": ("Bounced - Retry shambhu.singh@jkcement.com", "Inactive mailbox ho.grey@jkcement.com (550 5.2.1)"),
}
for r in existing_rows:
    if r["ID"] in bounce_updates:
        r["Contact Status"], r["Response"] = bounce_updates[r["ID"]]

all_rows = existing_rows + new_rows
with CSV_PATH.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(all_rows)

MANIFEST.write_text(json.dumps(gmail_manifest, indent=2, ensure_ascii=False), encoding="utf-8")

# Google Sheets batch JSON: fix 3 bounced Batch 01 rows + write NPF-021..NPF-040 at DonorPipeline!A22:R41
sheet_ops = [
    {"op": "write", "range": "DonorPipeline!N3", "data": [[bounce_updates["NPF-002"][0]]]},
    {"op": "write", "range": "DonorPipeline!Q3", "data": [[bounce_updates["NPF-002"][1]]]},
    {"op": "write", "range": "DonorPipeline!N10", "data": [[bounce_updates["NPF-009"][0]]]},
    {"op": "write", "range": "DonorPipeline!Q10", "data": [[bounce_updates["NPF-009"][1]]]},
    {"op": "write", "range": "DonorPipeline!N18", "data": [[bounce_updates["NPF-017"][0]]]},
    {"op": "write", "range": "DonorPipeline!Q18", "data": [[bounce_updates["NPF-017"][1]]]},
    {"op": "write", "range": "DonorPipeline!A22:R41", "data": sheet_values},
]
SHEET_PAYLOAD.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"SUCCESS: Appended {len(new_rows)} unique Batch 02 rows (total CSV rows: {len(all_rows)})")
print(f"Duplicates excluded: {duplicates_excluded}")
print(f"Batch 02 breakdown: {counts}")
print(f"Gmail manifest saved: {len(gmail_manifest)} items")
