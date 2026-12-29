import csv
import re
from pathlib import Path

DRAFTS_PATH = Path(r"d:\donner\batch_01_email_drafts.md")
CSV_PATH = Path(r"d:\donner\nayepankh_donor_pipeline.csv")

HEADERS = [
    "ID",
    "Name",
    "Company",
    "Position",
    "Country",
    "Email",
    "LinkedIn",
    "Website",
    "Charity Evidence",
    "Lead Score",
    "Priority",
    "Research Sources",
    "Email Draft",
    "Contact Status",
    "Date Contacted",
    "Follow-up Date",
    "Response",
    "Donation Status",
]

# Extract email drafts by NPF-XXX ID from batch_01_email_drafts.md
draft_text = DRAFTS_PATH.read_text(encoding="utf-8")
drafts_by_id = {}
sections = re.split(r"\n---\n", draft_text)
for sec in sections:
    m = re.search(r"##\s+\d+\.\s+(NPF-\d{3})\s+—", sec)
    if m:
        npf_id = m.group(1)
        # Strip header line, keep full draft body
        body_lines = sec.strip().splitlines()[1:]
        drafts_by_id[npf_id] = "\n".join(body_lines).strip()

# Prospects: (id, name, company, position, country_city, email, linkedin, website, charity_evidence, scores_tuple, sources, contact_status)
# scores_tuple = (charitable_30, relevance_30, ability_20, contact_10, identity_10)
PROSPECTS = [
    (
        "NPF-001",
        "Dr. Nidhi Pundhir",
        "HCLFoundation (HCLTech)",
        "SVP - Global CSR & Director, HCLFoundation",
        "India (Noida, Uttar Pradesh)",
        "hclfoundation@hcltech.com",
        "https://www.linkedin.com/in/nidhi-pundhir-a7042517/",
        "https://www.hcltech.com/",
        "Directs HCLTech's CSR arm HCLFoundation implementing large-scale education, health, women's empowerment, gender equity, and livelihood programmes across India including Uttar Pradesh.",
        (30, 28, 20, 9, 10),
        "https://www.hcltech.com/ | https://csrbox.org/ | https://thecsruniverse.com/ | https://www.ifcci.org.in/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-002",
        "Vivek Prakash",
        "Jubilant Bhartia Foundation (Jubilant Bhartia Group)",
        "Associate Vice President (CSR Leadership / Chief Functionary)",
        "India (Noida, Uttar Pradesh)",
        "vivek_prakash@jubl.com",
        "Not verified in search - lookup manually",
        "https://www.jubilantbhartiafoundation.com/",
        "Leads CSR arm running Project Muskaan (primary education & foundational learning) and Swasthya Prahari (community healthcare, mobile clinics, maternal/child nutrition) with strong Uttar Pradesh presence. Alt email: jbf@jubl.com.",
        (29, 28, 18, 10, 10),
        "https://www.jubilantbhartiafoundation.com/ | https://csrbox.org/ | https://www.jubilantingrevia.com/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-003",
        "Dr. Kiran Mazumdar-Shaw",
        "Biocon Foundation (Biocon)",
        "Founder & Managing Trustee",
        "India (Bengaluru, Karnataka)",
        "info.bioconfoundation@biocon.com",
        "https://www.linkedin.com/in/kiranmazumdarshaw",
        "https://www.bioconfoundation.org/",
        "Founded Biocon Foundation driving preventive healthcare, women's cancer screening, eLAJ clinics, digital education (Chinnara Ganita, Shiksha Vruksha), WASH infrastructure, and women's empowerment.",
        (30, 27, 20, 8, 10),
        "https://www.bioconfoundation.org/ | https://www.biocon.com/ | https://www.bioconbiologics.com/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-004",
        "N. E. Sridhar",
        "Titan Company Limited (Titan Kanya)",
        "Chief Sustainability Officer (CSR Lead)",
        "India (Bengaluru, Karnataka)",
        "sridharne@titan.co.in",
        "Not verified in search - lookup manually",
        "https://www.titancompany.in/",
        "Heads corporate sustainability/CSR overseeing Titan Kanya, a flagship programme dedicated to girl child education and women's empowerment across India.",
        (29, 26, 19, 10, 10),
        "https://www.titancompany.in/ | https://www.titan.co.in/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-005",
        "Mamta Saikia",
        "Bharti Airtel Foundation",
        "Chief Executive Officer",
        "India (Gurugram, Haryana)",
        "bharti.foundation@bhartiairtelfoundation.org",
        "Not verified in search - lookup manually",
        "https://bhartiairtelfoundation.org/",
        "Leads Bharti Enterprises' philanthropic arm operating the Satya Bharti School Program, Quality Support Program, digital learning, and higher education scholarships for underserved children.",
        (30, 25, 20, 9, 10),
        "https://bhartiairtelfoundation.org/ | https://www.airtel.in/ | https://www.bharti.com/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-006",
        "Chetan Kapoor",
        "Tech Mahindra Foundation",
        "Chief Executive Officer",
        "India (New Delhi, Delhi)",
        "info@techmahindrafoundation.org",
        "Not verified in search - lookup manually",
        "https://techmahindrafoundation.org/",
        "Leads Tech Mahindra's CSR arm focusing on school education, healthcare, women's empowerment, and employability/skilling across India. Media alt: communications@techmahindrafoundation.org.",
        (30, 27, 19, 8, 10),
        "https://techmahindrafoundation.org/ | https://csrbox.org/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-007",
        "Dr. Swati Piramal",
        "Piramal Foundation (Piramal Group)",
        "Vice Chairperson, Piramal Group & Director, Piramal Foundation",
        "India (Mumbai, Maharashtra)",
        "contact@piramalfoundation.org",
        "Not verified in search - lookup manually",
        "https://www.piramalfoundation.org/",
        "Directs Piramal Foundation's CSR and philanthropic initiatives spanning primary education, public health, maternal/child nutrition, and women/youth empowerment.",
        (30, 27, 20, 7, 10),
        "https://www.piramalfoundation.org/ | https://www.piramal.com/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-008",
        "Vijay Wadhwani",
        "Britannia Nutrition Foundation (Britannia Industries)",
        "Head of Foundation",
        "India (Bengaluru, Karnataka)",
        "infobnf@britindia.com",
        "Not verified in search - lookup manually",
        "https://www.britannianutritionfoundation.com/",
        "Heads Britannia's CSR foundation exclusively addressing child nutrition, fighting hunger, and combating malnutrition across India.",
        (29, 28, 18, 8, 9),
        "https://www.britannianutritionfoundation.com/ | https://www.britannia.co.in/ | https://give.do/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-009",
        "Naghma Mulla",
        "EdelGive Foundation (Edelweiss Group)",
        "Chief Executive Officer & Board Member",
        "India (Mumbai, Maharashtra)",
        "info@edelgivefoundation.org",
        "https://www.linkedin.com/in/naghma-mulla-62245b68/",
        "https://www.edelgive.org/",
        "Leads EdelGive Foundation driving Collaborators for Transforming Education, Coalition for Women's Empowerment, and grassroots NGO capacity-building. Note: email from directory; verify/submit via edelgive.org contact forms too.",
        (30, 27, 19, 6, 10),
        "https://www.edelgive.org/ | https://idronline.org/ | https://www.zaubacorp.com/",
        "Draft Ready - Verify Web Form",
    ),
    (
        "NPF-010",
        "SUNDESH / Dabur India CSR Team",
        "Sustainable Development Society (SUNDESH) / Dabur India Ltd",
        "CSR Implementation Arm (Dabur India)",
        "India (Ghaziabad, Uttar Pradesh)",
        "info@sundesh.org",
        "Not verified in search - lookup manually",
        "https://sundesh.org/",
        "Dabur's CSR implementation arm in UP focusing directly on education, nutrition, women's empowerment, and health/hygiene. Corp alt: corpcomm@dabur.com.",
        (28, 29, 18, 8, 8),
        "https://sundesh.org/ | https://www.dabur.com/ | https://pradipburman.in/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-011",
        "Rohini Nilekani",
        "Rohini Nilekani Philanthropies",
        "Founder & Chairperson",
        "India (Bengaluru, Karnataka)",
        "contact@rohininilekaniphilanthropies.org",
        "Not verified in search - lookup manually",
        "https://rohininilekaniphilanthropies.org/",
        "Prominent Indian philanthropist funding initiatives in education, gender equity, civil society, and public wellbeing through Rohini Nilekani Philanthropies.",
        (30, 24, 20, 7, 10),
        "https://rohininilekaniphilanthropies.org/ | https://tracxn.com/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-012",
        "Neera Nundy",
        "Dasra",
        "Co-Founder & Partner",
        "India (Mumbai, Maharashtra)",
        "info@dasra.org",
        "Not verified in search - lookup manually",
        "https://www.dasra.org/",
        "Co-founded Dasra, a leading strategic philanthropy foundation focusing on adolescent girls, women's empowerment, education, and strengthening Indian nonprofits.",
        (29, 25, 17, 7, 10),
        "https://www.dasra.org/ | https://www.dasraus.org/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-013",
        "Anurag Mishra",
        "Cipla Foundation (Cipla Ltd)",
        "Head, Cipla Foundation",
        "India (Mumbai, Maharashtra)",
        "contactus@cipla.com",
        "Not verified in search - lookup manually",
        "https://www.cipla.com/",
        "Leads Cipla Foundation's CSR pillars in community health, education, skilling, and women-centric welfare initiatives. Note: general corporate email; request routing to Cipla Foundation.",
        (28, 25, 19, 5, 10),
        "https://www.cipla.com/ | https://csrbox.org/",
        "Draft Ready - Needs Routing",
    ),
    (
        "NPF-014",
        "Hero WeCare CSR Team",
        "Hero MotoCorp Ltd",
        "Corporate Social Responsibility Team (Hero WeCare)",
        "India (New Delhi / Gurugram)",
        "wecare@heromotocorp.com",
        "Not verified in search - lookup manually",
        "https://www.heromotocorp.com/",
        "Operates Hero WeCare CSR initiatives focused on community education, women's empowerment, health, and hygiene. Note: verify current CSR head (Bharatendu Kabi stepped down July 2024).",
        (26, 25, 19, 7, 5),
        "https://www.heromotocorp.com/ | https://economictimes.indiatimes.com/",
        "Draft Ready - Verify Head",
    ),
    (
        "NPF-015",
        "Murlidhar Gyanchandani & Family / CSR Team",
        "RSPL Group / RSPL Welfare Foundation (Ghadi)",
        "Promoters / Corporate Headquarters CSR",
        "India (Kanpur, Uttar Pradesh)",
        "info@rsplgroup.com",
        "Not verified in search - lookup manually",
        "https://www.rsplgroup.com/",
        "Kanpur-headquartered group running RSPL Welfare Foundation & Laxmi Devi Dayal Das Charitable Trust (charitable hospital in Kanpur, education, women/rural welfare). Phone: +91-512-2221201-05.",
        (24, 24, 18, 6, 9),
        "https://www.rsplgroup.com/",
        "Draft Ready - Needs Routing",
    ),
    (
        "NPF-016",
        "Rashid Ahmed Mirza & Tauseef Ahmad Mirza / CSR Team",
        "Mirza International Limited (Red Tape)",
        "Promoters / Corporate Headquarters CSR",
        "India (Kanpur & Unnao, Uttar Pradesh)",
        "mirzaknp@redtapeindia.com",
        "Not verified in search - lookup manually",
        "https://www.mirza.co.in/",
        "Kanpur/Unnao company supporting local schools, scholarships, mobile medical units, health camps, and women's vocational empowerment (sewing machines). Alt CS: dcpandey@redtapeindia.com.",
        (24, 25, 16, 6, 9),
        "https://www.mirza.co.in/ | https://csrbox.org/ | https://www.nseindia.com/",
        "Draft Ready - Needs Routing",
    ),
    (
        "NPF-017",
        "Raghavpat Singhania / CSR Team",
        "J.K. Cement Ltd",
        "Managing Director / Corporate HQ CSR",
        "India (Kanpur, Uttar Pradesh)",
        "ho.grey@jkcement.com",
        "Not verified in search - lookup manually",
        "https://www.jkcement.com/",
        "Kanpur-headquartered cement group running CSR programmes in education, healthcare, women's upliftment, and rural community welfare. Alt CS: shambhu.singh@jkcement.com.",
        (24, 22, 19, 5, 9),
        "https://www.jkcement.com/",
        "Draft Ready - Needs Routing",
    ),
    (
        "NPF-018",
        "Triveni Foundation CSR Team",
        "Triveni Engineering & Industries Ltd",
        "Corporate Foundation (CSR Arm)",
        "India (Noida, Uttar Pradesh)",
        "info@trivenigroup.com",
        "Not verified in search - lookup manually",
        "https://www.trivenigroup.com/",
        "Noida/UP industrial group operating Triveni Foundation for school education, women's empowerment, and Mobile Chikitsa healthcare near plant communities in UP.",
        (23, 23, 16, 6, 7),
        "https://www.trivenigroup.com/",
        "Draft Ready - Needs Routing",
    ),
    (
        "NPF-019",
        "BRSR & CSR Desk",
        "Info Edge (India) Ltd",
        "ESG / BRSR & CSR Desk",
        "India (Noida, Uttar Pradesh)",
        "BRSR@infoedge.com",
        "Not verified in search - lookup manually",
        "https://www.infoedge.in/",
        "Noida-based tech company (Naukri.com) whose CSR policy encompasses education, healthcare, and empowerment of women and children.",
        (21, 22, 17, 7, 7),
        "https://www.infoedge.in/",
        "Draft Ready - Pending Approval",
    ),
    (
        "NPF-020",
        "Archana Chandra & Amit Chandra",
        "A.T.E. Chandra Foundation",
        "Founders",
        "India (Mumbai, Maharashtra)",
        "outreach@atecf.org",
        "Not verified in search - lookup manually",
        "https://atecf.org/",
        "Private family/group philanthropy focusing primarily on water/agriculture, urban systems change, and capacity building. Explicitly states it is a private non-CSR philanthropy not operating as an open grant-maker.",
        (27, 11, 4, 6, 9),
        "https://atecf.org/ | https://www.indianphilanthropy.org/ | https://www.zaubacorp.com/",
        "Held Back - Closed Private Philanthropy",
    ),
]

# Validate duplicates and scores
seen_ids = set()
seen_emails = set()
rows = []
counts = {"HOT": 0, "WARM": 0, "LOW": 0}

for p in PROSPECTS:
    (
        pid,
        name,
        company,
        position,
        country,
        email,
        linkedin,
        website,
        evidence,
        scores,
        sources,
        contact_status,
    ) = p

    assert pid not in seen_ids, f"Duplicate ID: {pid}"
    seen_ids.add(pid)
    assert email.lower() not in seen_emails, f"Duplicate email: {email}"
    seen_emails.add(email.lower())

    total = sum(scores)
    if total >= 80:
        priority = "HOT"
    elif total >= 60:
        priority = "WARM"
    else:
        priority = "LOW"
    counts[priority] += 1

    if priority == "LOW":
        draft = "NO EMAIL DRAFTED - Held back (closed private philanthropy; logged for duplicate prevention)."
    else:
        draft = drafts_by_id.get(pid, "")
        assert draft, f"Missing draft for {pid}"
        assert "https://nayepankh.com/donate?ref=shiv3879" in draft, f"Missing donate URL in {pid}"

    rows.append({
        "ID": pid,
        "Name": name,
        "Company": company,
        "Position": position,
        "Country": country,
        "Email": email,
        "LinkedIn": linkedin,
        "Website": website,
        "Charity Evidence": evidence,
        "Lead Score": total,
        "Priority": priority,
        "Research Sources": sources,
        "Email Draft": draft,
        "Contact Status": contact_status,
        "Date Contacted": "",
        "Follow-up Date": "",
        "Response": "",
        "Donation Status": "Not Contacted",
    })

assert len(rows) == 20, f"Expected 20 rows, got {len(rows)}"

with CSV_PATH.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=HEADERS)
    writer.writeheader()
    writer.writerows(rows)

print(f"SUCCESS: Wrote {len(rows)} rows to {CSV_PATH}")
print(f"Priority breakdown: {counts}")
print(f"Unique emails verified: {len(seen_emails)}")
print(f"Drafts attached: {sum(1 for r in rows if 'Dear ' in r['Email Draft'])}")
