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

Could you kindly route this note to the appropriate CSR coordinator or share your guidelines for collaborating with grassroots organisations in Uttar Pradesh? We would be glad to share our programme details and documentation upon request.

Warm regards,  
Shivam  
NayePankh Foundation Volunteer  
+91 9142841324 | https://nayepankh.com/"""

BATCH_20 = [
    ("NPF-381", "Mastek Foundation Team", "Mastek Limited (Mastek Foundation)", "Dedicated CSR Foundation Email", "India (Mumbai, Maharashtra)",
     "mastekfoundation@mastek.com", "", "https://www.mastek.com/", "Mastek Foundation supports child education, healthcare, nutrition, and women's empowerment.", 96,
     "https://mastekfoundation.in/", "Mastek Foundation Team", "Attention: Mastek Foundation — Child Education, Nutrition & Hygiene (UP)",
     "Mastek Foundation's dedication to education, health, and community empowerment closely mirrors our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-382", "Greenpanel Foundation Team", "Greenpanel Industries Limited", "Dedicated CSR Foundation Email", "India (Kolkata, West Bengal)",
     "info@greenpanelfoundation.com", "info@greenpanel.com", "https://www.greenpanel.com/", "Greenpanel Foundation funds school education, nutrition, sanitation, and women's welfare.", 95,
     "https://www.greenpanel.com/", "Greenpanel Foundation Team", "Attention: Greenpanel Foundation — Education, Hygiene & Food Relief (UP)",
     "Greenpanel Foundation's focus on child education, sanitation, and community welfare aligns closely with our work in Kanpur, Uttar Pradesh."),
    ("NPF-383", "Manoj Arora (Global Head - CSR)", "Pearl Global Industries Limited", "Global Head - Social Compliance & CSR", "India (Gurugram, Haryana)",
     "manoj.arora@pearlglobal.com", "", "https://www.pearlglobal.com/", "Named Global Head of CSR leading women's empowerment, health, and education initiatives.", 95,
     "https://www.pearlglobal.com/", "Mr. Arora and Pearl Global CSR Team", "Attention: Mr. Manoj Arora — Women's Health, Education & Food Relief (UP)",
     "Pearl Global's focus on women's empowerment, social welfare, and education strongly complements our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-384", "Shreya Gulati (Corp Comms & CSR)", "Honasa Consumer Limited (Mamaearth)", "Corporate Communications & CSR", "India (Gurugram, Haryana)",
     "shreya.gulati@mamaearth.in", "info@mamaearth.in", "https://honasa.in/", "Mamaearth Goodness Inside CSR supports women's welfare, hygiene, and children's well-being.", 94,
     "https://honasa.in/", "Ms. Gulati and Honasa / Mamaearth CSR Team", "Attention: Honasa / Mamaearth CSR — Women's Hygiene, Education & Nutrition (UP)",
     "Honasa's purpose-driven commitment to women's hygiene, health, and community good resonates deeply with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-385", "Ankit Arora (Head - IR & Sustainability)", "Arvind Fashions Limited", "Head - IR & Sustainability", "India (Bengaluru / Ahmedabad)",
     "ankit.arora@arvindfashions.com", "", "https://www.arvindfashions.com/", "Supports education, women's welfare, healthcare, and community sustainability.", 92,
     "https://www.arvindfashions.com/", "Mr. Arora and Arvind Fashions CSR Team", "Attention: Arvind Fashions CSR — Education, Health & Women's Hygiene (UP)",
     "Arvind Fashions' sustainability and CSR focus on education and women's welfare aligns closely with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-386", "Corporate Desk (Netweb Technologies)", "Netweb Technologies India Limited", "Official Corporate Contact", "India (Faridabad, Haryana)",
     "info@netwebindia.com", "", "https://netwebindia.com/", "Supports education, digital inclusion, healthcare, and community welfare.", 87,
     "https://netwebindia.com/", "Netweb Technologies CSR Team", "Attention: Netweb Technologies CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-387", "Corporate Desk (MapmyIndia)", "C.E. Info Systems Limited (MapmyIndia)", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "contact@mapmyindia.com", "", "https://www.mapmyindia.com/", "Supports education, community safety, healthcare, and women's empowerment.", 88,
     "https://www.mapmyindia.com/", "MapmyIndia CSR Team", "Attention: MapmyIndia CSR — Education, Health & Women's Hygiene (UP)",
     "MapmyIndia's commitment to community impact and education aligns well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-388", "Corporate Desk (Newgen Software)", "Newgen Software Technologies Ltd", "Official Corporate Contact", "India (New Delhi / Noida, UP)",
     "info@newgensoft.com", "", "https://newgensoft.com/", "Newgen Digital Discovery Paathshala supports underprivileged children's education and nutrition in NCR/UP.", 92,
     "https://newgensoft.com/", "Newgen Software CSR Team", "UP CSR Collaboration: Child Education, Nutrition & Hygiene (Kanpur)",
     "Newgen's strong CSR focus on underprivileged children's education and nutrition resonates closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-389", "Corporate Desk (Intellect Design)", "Intellect Design Arena Limited", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "contact@intellectdesign.com", "", "https://www.intellectdesign.com/", "Mission Samriddhi / CSR supports child education, healthcare, and women's livelihoods.", 89,
     "https://www.intellectdesign.com/", "Intellect Design CSR Team", "Attention: Intellect Design CSR — Child Education, Health & Food Relief (UP)",
     "Intellect Design's commitment to education and social upliftment closely mirrors our ongoing work in Kanpur, Uttar Pradesh."),
    ("NPF-390", "Compliance & Secretarial (RateGain)", "RateGain Travel Technologies Ltd", "Corporate Compliance Routing", "India (Noida, Uttar Pradesh)",
     "compliance@rategain.com", "", "https://rategain.com/", "Noida, UP-headquartered SaaS leader supporting education, health, and community welfare.", 90,
     "https://rategain.com/", "RateGain CSR Team", "UP CSR Collaboration: Education, Food Relief & Women's Hygiene (Kanpur)",
     "As a leading Noida, Uttar Pradesh-headquartered tech company, RateGain's CSR commitment aligns closely with our active programmes in Kanpur, UP."),
    ("NPF-391", "Corporate Desk (LatentView Analytics)", "LatentView Analytics Limited", "Investor & Corporate Routing", "India (Chennai, Tamil Nadu)",
     "investorcare@latentview.com", "", "https://www.latentview.com/", "Supports education, healthcare, nutrition, and women's empowerment.", 87,
     "https://www.latentview.com/", "LatentView Analytics CSR Team", "Attention: LatentView CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-392", "Investor & Corporate Desk (OFSS)", "Oracle Financial Services Software Ltd", "Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "investors-vp-ofss_in_grp@oracle.com", "", "https://www.oracle.com/financial-services/", "Supports STEM/child education, community health, and women's empowerment.", 88,
     "https://www.oracle.com/", "OFSS India CSR Team", "Attention: OFSS India CSR — Education, Health & Food Relief (UP)",
     "I am writing from NayePankh Foundation to share our grassroots education, food-relief, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-393", "Investor & Corporate Desk (Finolex Cables)", "Finolex Cables Limited", "Official Corporate Routing", "India (Pune, Maharashtra)",
     "investors@finolex.com", "", "https://finolex.com/", "Supports education, healthcare, sanitation, and community nutrition.", 88,
     "https://finolex.com/", "Finolex Cables CSR Team", "Attention: Finolex Cables CSR — Child Education, Health & Hygiene (UP)",
     "Finolex's community focus on education, health, and welfare aligns well with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-394", "Head Office (RR Kabel)", "R R Kabel Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "mumbai.rrkabel@rrglobal.com", "", "https://www.rrkabel.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 87,
     "https://www.rrkabel.com/", "RR Kabel CSR Team", "Attention: RR Kabel CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-395", "Corporate Desk (HFCL Limited)", "HFCL Limited", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "info@hfcl.com", "", "https://www.hfcl.com/", "HFCL Social Services Society funds preventive healthcare, education, and women's welfare.", 90,
     "https://www.hfcl.com/", "HFCL Social Services Society & CSR Team", "Attention: HFCL CSR / HSSS — Preventive Health, Education & Hygiene (UP)",
     "HFCL Social Services Society's work in education and preventive healthcare closely mirrors our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-396", "Corporate Desk (Tejas Networks)", "Tejas Networks Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "corporate@tejasnetworks.com", "", "https://www.tejasnetworks.com/", "Focuses on digital inclusion, early childhood development, and education.", 89,
     "https://www.tejasnetworks.com/", "Tejas Networks CSR Team", "Attention: Tejas Networks CSR — Child Education, Nutrition & Hygiene (UP)",
     "Tejas Networks' CSR commitment to early childhood development and education aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-397", "Corporate Care (Vodafone Idea)", "Vodafone Idea Limited (Vi)", "Official Corporate Routing Desk", "India (Gandhinagar / Mumbai)",
     "corporatecare.india@vodafoneidea.com", "", "https://www.myvi.in/", "Vi CSR drives education, women's empowerment, health, and nutrition.", 89,
     "https://www.myvi.in/", "Vodafone Idea CSR Team", "Attention: Vi CSR Team — Education, Women's Health & Food Relief (UP)",
     "Vodafone Idea's CSR initiatives in education, health, and women's empowerment align well with our ongoing field programmes in Kanpur, UP."),
    ("NPF-398", "Corporate Desk (RattanIndia)", "RattanIndia Enterprises Limited", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "rel@rattanindia.com", "", "https://www.rattanindia.com/", "Supports education, healthcare, sanitation, and community welfare.", 86,
     "https://www.rattanindia.com/", "RattanIndia CSR Team", "Attention: RattanIndia CSR — Child Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-399", "Consumer Affairs (Colgate-Palmolive)", "Colgate-Palmolive (India) Limited", "Official Corporate Routing Desk", "India (Mumbai, Maharashtra)",
     "consumeraffairs_india@colpal.com", "", "https://www.colgatepalmolive.co.in/", "Keep India Smiling CSR supports hygiene, child education, nutrition, and women's empowerment.", 92,
     "https://www.colgatepalmolive.co.in/", "Colgate-Palmolive India CSR Team", "Attention: Keep India Smiling / CSR — Hygiene, Education & Nutrition (UP)",
     "Colgate-Palmolive's flagship focus on community hygiene and education strongly aligns with our menstrual hygiene, education, and food-relief drives in Kanpur, UP."),
    ("NPF-400", "Corporate Desk (P&G Hygiene)", "Procter & Gamble Hygiene & Health Care Ltd", "Corporate & Investor Routing", "India (Mumbai, Maharashtra)",
     "investorpghh.im@pg.com", "", "https://in.pg.com/", "P&G Shiksha & Whisper menstrual hygiene education directly align with NayePankh's mission.", 94,
     "https://in.pg.com/", "P&G India Shiksha & CSR Team", "Attention: P&G Shiksha / CSR — Child Education & Women's Hygiene (UP)",
     "P&G's leadership in child education (Shiksha) and menstrual hygiene directly mirrors our Education For All and Health & Hygiene drives in Kanpur, UP."),
]

BATCH_21 = [
    ("NPF-401", "Secretarial Desk (PNG Jewellers)", "P N Gadgil Jewellers Limited", "Corporate Secretarial Routing", "India (Pune, Maharashtra)",
     "secretarial@pngadgil.com", "", "https://www.pngjewellers.com/", "Supports education, healthcare, sanitation, and women's welfare.", 87,
     "https://www.pngjewellers.com/", "PNG Jewellers CSR Team", "Attention: PNG Jewellers CSR — Child Education, Health & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-402", "Investor & Corp Desk (Vaibhav Global)", "Vaibhav Global Limited", "Investor & Corporate Routing", "India (Jaipur, Rajasthan)",
     "investor_relations@vaibhavglobal.com", "", "https://www.vaibhavglobal.com/", "Your Purchase Feeds provides free meals to school children — direct mission match!", 94,
     "https://www.vaibhavglobal.com/", "Vaibhav Global CSR Team", "Attention: VGL CSR — School Meal Nutrition, Education & Hygiene (UP)",
     "Vaibhav Global's Your Purchase Feeds programme closely resonates with our Food For All, child education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-403", "Secretarial Desk (Vedant Fashions)", "Vedant Fashions Limited (Manyavar)", "Corporate Secretarial Routing", "India (Kolkata, West Bengal)",
     "secretarial@manyavar.com", "", "https://www.vedantfashions.com/", "Supports child education, healthcare, nutrition, and women's welfare.", 88,
     "https://www.vedantfashions.com/", "Vedant Fashions / Manyavar CSR Team", "Attention: Manyavar CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-404", "Secretarial Desk (ABFRL)", "Aditya Birla Fashion and Retail Ltd (ABFRL)", "Corporate Secretarial Routing", "India (Mumbai, Maharashtra)",
     "secretarial@abfrl.adityabirla.com", "", "https://www.abfrl.com/", "Supports education, healthcare, sanitation, and women's empowerment.", 89,
     "https://www.abfrl.com/", "ABFRL CSR Team", "Attention: ABFRL CSR Team — Education, Health & Women's Hygiene (UP)",
     "ABFRL's commitment to community education and women's empowerment aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-405", "Executive Office (Gokaldas Exports)", "Gokaldas Exports Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "siva.ganapathi@gokaldasexports.com", "", "https://www.gokaldasexports.com/", "Major apparel exporter with strong women workforce supporting health, hygiene, and education.", 89,
     "https://www.gokaldasexports.com/", "Mr. Ganapathi and Gokaldas Exports CSR Team", "Attention: Gokaldas Exports CSR — Women's Hygiene, Health & Education (UP)",
     "Gokaldas Exports' emphasis on women's well-being closely aligns with our menstrual hygiene, education, and food-relief drives in Kanpur, UP."),
    ("NPF-406", "Compliance Officer (Kewal Kiran)", "Kewal Kiran Clothing Limited (KKCL)", "Compliance & Nodal Officer", "India (Mumbai, Maharashtra)",
     "abhijit.warange@kewalkiran.com", "", "https://www.kewalkiran.com/", "Supports education, healthcare, and community welfare.", 86,
     "https://www.kewalkiran.com/", "Mr. Warange and KKCL CSR Team", "Attention: KKCL CSR Team — Child Education, Health & Food Relief (UP)",
     "I am writing from NayePankh Foundation to share our grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-407", "Corporate Desk (Sheela Foam)", "Sheela Foam Limited (Sleepwell)", "Official Corporate Contact", "India (Noida, Uttar Pradesh)",
     "contactus@sheelafoam.com", "", "https://www.sheelafoam.com/", "Noida, UP-headquartered Sleepwell Foundation supports education, health, and women's empowerment.", 93,
     "https://www.sheelafoam.com/", "Sleepwell Foundation & Sheela Foam CSR Team", "UP CSR Collaboration: Sleepwell Foundation — Education & Hygiene (Kanpur)",
     "As a leading Uttar Pradesh-headquartered organisation, Sleepwell Foundation's focus on education and well-being closely matches our drives in Kanpur, UP."),
    ("NPF-408", "Corporate Desk (V-Mart Retail)", "V-Mart Retail Limited", "Official Corporate Contact", "India (Gurugram, Haryana)",
     "info@vmart.co.in", "", "https://www.vmart.co.in/", "Strong Uttar Pradesh retail footprint funding education, healthcare, and nutrition.", 90,
     "https://www.vmart.co.in/", "V-Mart Retail CSR Team", "UP CSR Collaboration: Child Education, Food Relief & Hygiene (Kanpur)",
     "Given V-Mart's deep presence across Uttar Pradesh, your CSR focus on community welfare strongly complements our work in Kanpur, UP."),
    ("NPF-409", "Corporate Desk (Ratnamani Metals)", "Ratnamani Metals & Tubes Limited", "Official Corporate Contact", "India (Ahmedabad, Gujarat)",
     "info@ratnamani.com", "", "https://www.ratnamani.com/", "Supports education, healthcare, sanitation, and community nutrition.", 87,
     "https://www.ratnamani.com/", "Ratnamani CSR Team", "Attention: Ratnamani Metals CSR — Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-410", "Investor & Corp Desk (APL Apollo)", "APL Apollo Tubes Limited", "Corporate & Investor Routing", "India (Noida / Ghaziabad, UP)",
     "anubhav@aplapollo.com", "", "https://aplapollo.com/", "UP-rooted steel leader supporting education, healthcare, and community welfare.", 90,
     "https://aplapollo.com/", "APL Apollo CSR Team", "UP CSR Collaboration: Child Education, Nutrition & Hygiene (Kanpur)",
     "With APL Apollo's strong Uttar Pradesh roots, your CSR commitment to education and health aligns closely with our active drives in Kanpur, UP."),
    ("NPF-411", "Corporate Desk (Surya Roshni)", "Surya Roshni Limited", "Official Corporate Contact", "India (New Delhi, Delhi)",
     "suryaroshni@surya.in", "", "https://www.surya.co.in/", "North India lighting & steel major funding education, health, and women's welfare.", 88,
     "https://www.surya.co.in/", "Surya Roshni CSR Team", "Attention: Surya Roshni CSR — Education, Health & Women's Hygiene (UP)",
     "Surya Roshni's CSR focus on education and community health resonates closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-412", "Corporate Feedback (Shalimar Paints)", "Shalimar Paints Limited", "Official Corporate Contact", "India (Gurugram, Haryana)",
     "feedback@shalimarpaints.com", "", "https://www.shalimarpaints.com/", "Heritage Indian paint brand supporting education, sanitation, and healthcare.", 86,
     "https://www.shalimarpaints.com/", "Shalimar Paints CSR Team", "Attention: Shalimar Paints CSR — Child Education, Hygiene & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-413", "Corporate Comms (Nuvoco Vistas)", "Nuvoco Vistas Corporation Limited", "Corporate Communications Desk", "India (Mumbai, Maharashtra)",
     "india.communications@nuvoco.com", "", "https://nuvoco.com/", "Sashakt Bharat / Samriddh Bharat CSR supports education, health, and women's welfare.", 89,
     "https://nuvoco.com/", "Nuvoco Vistas CSR Team", "Attention: Nuvoco Vistas CSR — Education, Health & Women's Hygiene (UP)",
     "Nuvoco's commitment to community health, education, and women's empowerment aligns well with our work in Kanpur, Uttar Pradesh."),
    ("NPF-414", "Corporate Routing (JK Lakshmi Cement)", "JK Lakshmi Cement Limited", "Official Corporate Routing", "India (New Delhi, Delhi)",
     "jklc.customercare@jkmail.com", "", "https://www.jklakshmicement.com/", "Naya Savera CSR drives child education, maternal health, and women's empowerment.", 89,
     "https://www.jklakshmicement.com/", "JK Lakshmi Cement CSR Team", "Attention: JK Lakshmi CSR — Child Education, Health & Hygiene (UP)",
     "JK Lakshmi Cement's focus on education and maternal/women's health resonates closely with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-415", "Investor & Corp Desk (Somany Ceramics)", "Somany Ceramics Limited", "Corporate Routing Desk", "India (Noida, Uttar Pradesh)",
     "sclinvestors@somanyceramics.com", "", "https://www.somanyceramics.com/", "Noida, UP-headquartered leader supporting sanitation, education, and health.", 90,
     "https://www.somanyceramics.com/", "Somany Ceramics CSR Team", "UP CSR Collaboration: Hygiene, Sanitation & Child Education (Kanpur)",
     "As a leading Uttar Pradesh-headquartered company, Somany's commitment to hygiene and education complements our active drives in Kanpur, UP."),
    ("NPF-416", "Corporate Desk (Prism Johnson)", "Prism Johnson Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "info@prismjohnson.in", "", "https://www.prismjohnson.in/", "Supports education, healthcare, sanitation, and women's welfare across North/Central India.", 88,
     "https://www.prismjohnson.in/", "Prism Johnson CSR Team", "Attention: Prism Johnson CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-417", "Investor & Corp Desk (Star Cement)", "Star Cement Limited", "Corporate Routing Desk", "India (Kolkata, West Bengal)",
     "investors@starcement.co.in", "", "https://www.starcement.co.in/", "Supports education, healthcare, sanitation, and women's empowerment.", 87,
     "https://www.starcement.co.in/", "Star Cement CSR Team", "Attention: Star Cement CSR — Child Education, Health & Food Relief (UP)",
     "Star Cement's CSR focus on education and healthcare aligns well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-418", "Corporate Desk (HeidelbergCement India)", "HeidelbergCement India Limited", "Official Corporate Routing", "India (Gurugram, Haryana)",
     "investors.mcl@mycem.in", "", "https://www.mycemco.com/", "Active in UP (Jhansi) supporting education, sanitation, healthcare, and women's welfare.", 91,
     "https://www.mycemco.com/", "HeidelbergCement India CSR Team", "UP CSR Collaboration: Education, Health & Women's Hygiene (Kanpur)",
     "With HeidelbergCement's strong presence in Uttar Pradesh, your CSR work in education and sanitation closely mirrors our drives in Kanpur, UP."),
    ("NPF-419", "Corporate Desk (Birla Corporation)", "Birla Corporation Limited (MP Birla)", "Corporate Routing Desk", "India (Kolkata, West Bengal)",
     "investorsgrievance@birlacorp.com", "", "https://www.birlacorporation.com/", "Major UP presence (Raebareli) funding education, healthcare, and women's empowerment.", 90,
     "https://www.birlacorporation.com/", "Birla Corporation / MP Birla CSR Team", "UP CSR Collaboration: Child Education, Health & Hygiene (Kanpur)",
     "Given Birla Corporation's strong Uttar Pradesh footprint, your commitment to education and health aligns well with our work in Kanpur, UP."),
    ("NPF-420", "Corporate Desk (Sagar Cements)", "Sagar Cements Limited", "Official Corporate Contact", "India (Hyderabad, Telangana)",
     "info@sagarcements.in", "", "https://www.sagarcements.in/", "Supports education, healthcare, nutrition, and community welfare.", 86,
     "https://www.sagarcements.in/", "Sagar Cements CSR Team", "Attention: Sagar Cements CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
]

BATCH_22 = [
    ("NPF-421", "Corporate Desk (Orient Cement)", "Orient Cement Limited", "Official Corporate Routing", "India (Hyderabad, Telangana)",
     "investors@orientcement.com", "", "https://orientcement.com/", "Supports education, healthcare, sanitation, and women's welfare.", 86,
     "https://orientcement.com/", "Orient Cement CSR Team", "Attention: Orient Cement CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-422", "Corporate Desk (Shree Digvijay Cement)", "Shree Digvijay Cement Co Ltd", "Official Corporate Contact", "India (Jamnagar, Gujarat)",
     "info.sdccl@digvijaycement.com", "", "https://www.digvijaycement.com/", "Supports education, healthcare, sanitation, and community nutrition.", 85,
     "https://www.digvijaycement.com/", "Shree Digvijay Cement CSR Team", "Attention: Digvijay Cement CSR — Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-423", "Corporate Desk (India Cements)", "The India Cements Limited", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "corporate@indiacements.co.in", "", "https://www.indiacements.co.in/", "Supports education, healthcare, sanitation, and community welfare.", 86,
     "https://www.indiacements.co.in/", "India Cements CSR Team", "Attention: India Cements CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to share NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-424", "Company Secretary (West Coast Paper)", "The West Coast Paper Mills Limited", "Corporate Secretarial Routing", "India (Dandeli / Kolkata)",
     "co.sec@westcoastpaper.com", "", "https://westcoastpaper.com/", "Supports schools, healthcare, sanitation, and women's welfare.", 86,
     "https://westcoastpaper.com/", "West Coast Paper CSR Team", "Attention: West Coast Paper CSR — Child Education, Health & Food Relief (UP)",
     "I am writing from NayePankh Foundation to share our grassroots education, food-relief, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-425", "Corporate Office (Seshasayee Paper)", "Seshasayee Paper and Boards Limited", "Official Corporate Contact", "India (Erode, Tamil Nadu)",
     "edoff@spbltd.com", "", "https://www.spbltd.com/", "Supports education, healthcare, sanitation, and community development.", 86,
     "https://www.spbltd.com/", "Seshasayee Paper CSR Team", "Attention: Seshasayee Paper CSR — Education, Health & Women's Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-426", "Investor & Corp Desk (JK Tyre)", "JK Tyre & Industries Limited", "Corporate Routing Desk", "India (New Delhi, Delhi)",
     "investorjktyre@jkmail.com", "", "https://www.jktyre.com/", "Supports education, maternal/women's health, nutrition, and sanitation.", 88,
     "https://www.jktyre.com/", "JK Tyre CSR Team", "Attention: JK Tyre CSR — Child Education, Health & Women's Hygiene (UP)",
     "JK Tyre's CSR initiatives in education, health, and women's empowerment resonate closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-427", "Head Office (Ralson India)", "Ralson (India) Limited", "Official Head Office Contact", "India (Ludhiana, Punjab)",
     "ho@ralson.com", "", "https://www.ralson.com/", "North India tyre leader supporting education, healthcare, and community welfare.", 85,
     "https://www.ralson.com/", "Ralson India CSR Team", "Attention: Ralson India CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-428", "Corporate Desk (Goodyear India)", "Goodyear India Limited", "Official Corporate Contact", "India (New Delhi / Faridabad)",
     "gyi_info@goodyear.com", "", "https://www.goodyear.co.in/", "Supports education, healthcare, road safety, and community sanitation.", 87,
     "https://www.goodyear.co.in/", "Goodyear India CSR Team", "Attention: Goodyear India CSR — Education, Health & Food Relief (UP)",
     "Goodyear India's community impact focus aligns well with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-429", "Secretarial Desk (TVS Eurogrip)", "TVS Srichakra Limited (TVS Eurogrip)", "Corporate Secretarial Routing", "India (Madurai, Tamil Nadu)",
     "secretarial@eurogriptyres.com", "", "https://www.eurogriptyres.com/", "Supports education, healthcare, sanitation, and women's welfare.", 87,
     "https://www.eurogriptyres.com/", "TVS Srichakra CSR Team", "Attention: TVS Srichakra CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to share NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-430", "Secretarial Desk (Gabriel India)", "Gabriel India Limited (ANAND Group)", "Corporate Secretarial Routing", "India (Pune, Maharashtra)",
     "Secretarial@gabriel.co.in", "", "https://www.anandgroupindia.com/gabrielindia/", "SNS Foundation drives education, healthcare, women's empowerment, and sanitation.", 89,
     "https://www.anandgroupindia.com/", "SNS Foundation & Gabriel India CSR Team", "Attention: SNS Foundation / Gabriel CSR — Education & Women's Hygiene (UP)",
     "SNS Foundation's dedication to education, health, and women's empowerment aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-431", "Corporate Desk (Jamna Auto)", "Jamna Auto Industries Limited", "Official Corporate Contact", "India (New Delhi / Yamunanagar)",
     "contact@jaispring.com", "", "https://www.jaispring.com/", "Supports education, healthcare, nutrition, and sanitation.", 86,
     "https://www.jaispring.com/", "Jamna Auto CSR Team", "Attention: Jamna Auto CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-432", "Corporate Comms (JBM Auto)", "JBM Auto Limited (JBM Group)", "Corporate Communications Desk", "India (Gurugram, Haryana)",
     "corp.communications@jbmgroup.com", "", "https://www.jbmgroup.com/", "Neel Foundation supports education, healthcare, sanitation, and women's empowerment.", 89,
     "https://www.jbmgroup.com/", "Neel Foundation & JBM Auto CSR Team", "Attention: JBM Group / Neel Foundation CSR — Education & Hygiene (UP)",
     "JBM's focus on community education, health, and women's empowerment closely complements our drives in Kanpur, Uttar Pradesh."),
    ("NPF-433", "Corporate Desk (Suprajit Engineering)", "Suprajit Engineering Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "info@suprajit.com", "", "https://suprajit.com/", "Suprajit Foundation runs schools, healthcare, and community nutrition drives.", 88,
     "https://suprajit.com/", "Suprajit Foundation & CSR Team", "Attention: Suprajit Foundation — Child Education, Nutrition & Hygiene (UP)",
     "Suprajit Foundation's commitment to children's education and community welfare resonates closely with our work in Kanpur, Uttar Pradesh."),
    ("NPF-434", "Corporate Desk (Fiem Industries)", "Fiem Industries Limited", "Official Corporate Contact", "India (New Delhi / Sonipat)",
     "corporate@fiemindustries.com", "", "https://fiemindustries.com/", "Supports education, healthcare, sanitation, and community welfare.", 86,
     "https://fiemindustries.com/", "Fiem Industries CSR Team", "Attention: Fiem Industries CSR — Child Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-435", "Corporate Desk (Craftsman Automation)", "Craftsman Automation Limited", "Investor & Corporate Routing", "India (Coimbatore, Tamil Nadu)",
     "investor@craftsmanautomation.com", "", "https://www.craftsmanautomation.com/", "Supports education, healthcare, sanitation, and women's welfare.", 86,
     "https://www.craftsmanautomation.com/", "Craftsman Automation CSR Team", "Attention: Craftsman Automation CSR — Education, Health & Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-436", "Corporate Desk (Sansera Engineering)", "Sansera Engineering Limited", "Official Corporate Contact", "India (Bengaluru, Karnataka)",
     "info@sansera.in", "", "https://sansera.in/", "Supports education, healthcare, sanitation, and women's empowerment.", 86,
     "https://sansera.in/", "Sansera Engineering CSR Team", "Attention: Sansera CSR Team — Child Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-437", "Corporate Desk (Aarti Drugs)", "Aarti Drugs Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "admin@aartidrugs.com", "", "https://www.aartidrugs.com/", "Supports healthcare, education, sanitation, and community nutrition.", 87,
     "https://www.aartidrugs.com/", "Aarti Drugs CSR Team", "Attention: Aarti Drugs CSR — Health, Hygiene & Child Education (UP)",
     "Aarti Drugs' CSR commitment to healthcare and education aligns well with our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-438", "Corporate Desk (Neuland Labs)", "Neuland Laboratories Limited", "Official Corporate Contact", "India (Hyderabad, Telangana)",
     "neuland@neulandlabs.com", "", "https://www.neulandlabs.com/", "Supports preventive healthcare, education, sanitation, and women's welfare.", 87,
     "https://www.neulandlabs.com/", "Neuland Labs CSR Team", "Attention: Neuland Labs CSR — Health, Hygiene & Education (UP)",
     "Neuland Labs' focus on healthcare and community well-being resonates closely with our work in Kanpur, Uttar Pradesh."),
    ("NPF-439", "Corporate Desk (Caplin Point)", "Caplin Point Laboratories Limited", "Official Corporate Contact", "India (Chennai, Tamil Nadu)",
     "info@caplinpoint.net", "", "https://www.caplinpoint.net/", "Supports healthcare, education, nutrition, and community welfare.", 87,
     "https://www.caplinpoint.net/", "Caplin Point CSR Team", "Attention: Caplin Point CSR — Health, Child Education & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-440", "Corporate Desk (Concord Biotech)", "Concord Biotech Limited", "Official Corporate Contact", "India (Ahmedabad, Gujarat)",
     "corporate@concordbiotech.com", "", "https://www.concordbiotech.com/", "Supports healthcare, education, sanitation, and women's empowerment.", 87,
     "https://www.concordbiotech.com/", "Concord Biotech CSR Team", "Attention: Concord Biotech CSR — Health, Hygiene & Education (UP)",
     "Concord Biotech's focus on healthcare and community well-being aligns well with our active field programmes in Kanpur, Uttar Pradesh."),
]

BATCH_23 = [
    ("NPF-441", "Corporate Desk (Shilpa Medicare)", "Shilpa Medicare Limited", "Official Corporate Contact", "India (Raichur, Karnataka)",
     "info@vbshilpa.com", "", "https://www.vbshilpa.com/", "Supports healthcare, education, nutrition, and sanitation.", 86,
     "https://www.vbshilpa.com/", "Shilpa Medicare CSR Team", "Attention: Shilpa Medicare CSR — Health, Education & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-442", "Corporate Desk (Bajaj Healthcare)", "Bajaj Healthcare Limited", "Official Corporate Contact", "India (Thane, Maharashtra)",
     "bajajhealth@bajajhealth.com", "", "https://www.bajajhealth.com/", "Supports preventive healthcare, nutrition, education, and hygiene.", 86,
     "https://www.bajajhealth.com/", "Bajaj Healthcare CSR Team", "Attention: Bajaj Healthcare CSR — Health, Hygiene & Child Education (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-443", "Compliance Officer (Bajaj Consumer)", "Bajaj Consumer Care Limited", "Corporate Compliance Routing", "India (Mumbai, Maharashtra)",
     "complianceofficer@bajajconsumer.com", "", "https://www.bajajconsumercare.com/", "Supports education, women's welfare, healthcare, and sanitation.", 87,
     "https://www.bajajconsumercare.com/", "Bajaj Consumer Care CSR Team", "Attention: Bajaj Consumer Care CSR — Women's Hygiene, Health & Education (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-444", "Corporate Desk (Heritage Foods)", "Heritage Foods Limited", "Official Corporate Contact", "India (Hyderabad, Telangana)",
     "hfl@heritagefoods.in", "", "https://www.heritagefoods.in/", "NTR Memorial Trust / CSR supports nutrition, child education, and rural women.", 88,
     "https://www.heritagefoods.in/", "Heritage Foods CSR Team", "Attention: Heritage Foods CSR — Child Nutrition, Education & Hygiene (UP)",
     "Heritage Foods' focus on nutrition and community welfare closely complements our Food For All and education drives in Kanpur, UP."),
    ("NPF-445", "Corporate Desk (Dodla Dairy)", "Dodla Dairy Limited", "Official Corporate Contact", "India (Hyderabad, Telangana)",
     "mail@dodladairy.com", "", "https://www.dodladairy.com/", "Dairy & nutrition leader supporting child nutrition, education, and rural women.", 87,
     "https://www.dodladairy.com/", "Dodla Dairy CSR Team", "Attention: Dodla Dairy CSR — Nutrition, Education & Women's Health (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-446", "Corporate Routing (Parag Milk Foods)", "Parag Milk Foods Limited (Gowardhan)", "Official Corporate Routing", "India (Mumbai / Pune)",
     "customercare@paragmilkfoods.com", "", "https://www.paragmilkfoods.com/", "Nutrition & dairy leader supporting food relief, education, and women's welfare.", 87,
     "https://www.paragmilkfoods.com/", "Parag Milk Foods CSR Team", "Attention: Parag Milk Foods CSR — Nutrition, Education & Hygiene (UP)",
     "Parag Milk Foods' commitment to nutrition and community welfare resonates well with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-447", "Investor & Corp Desk (Avanti Feeds)", "Avanti Feeds Limited", "Corporate Routing Desk", "India (Hyderabad, Telangana)",
     "investors@avantifeeds.com", "", "https://avantifeeds.com/", "Supports education, healthcare, sanitation, and community nutrition.", 86,
     "https://avantifeeds.com/", "Avanti Feeds CSR Team", "Attention: Avanti Feeds CSR — Child Education, Health & Food Relief (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-448", "Corporate Desk (Venky's India)", "Venky's (India) Limited", "Official Corporate Contact", "India (Pune, Maharashtra)",
     "response@venkys.com", "", "https://www.venkys.com/", "Supports food/nutrition welfare, education, healthcare, and sanitation.", 86,
     "https://www.venkys.com/", "Venky's India CSR Team", "Attention: Venky's India CSR — Food Relief, Child Education & Hygiene (UP)",
     "I am reaching out to share NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-449", "Company Secretary (CCL Products)", "CCL Products (India) Limited", "Corporate Secretarial Routing", "India (Hyderabad, Telangana)",
     "companysecretary@cclproducts.com", "", "https://www.cclproducts.com/", "Supports education, healthcare, nutrition, and women's empowerment.", 86,
     "https://www.cclproducts.com/", "CCL Products CSR Team", "Attention: CCL Products CSR — Child Education, Nutrition & Hygiene (UP)",
     "I am writing from NayePankh Foundation to share our grassroots food-relief, child education, and women's hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-450", "Corporate Desk (Bombay Burmah)", "The Bombay Burmah Trading Corp Ltd (BBTCL)", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "writetous@bbtcl.com", "", "https://bbtcl.com/", "Wadia Group heritage company supporting education, health, and community welfare.", 87,
     "https://bbtcl.com/", "BBTCL CSR Team", "Attention: BBTCL CSR Team — Child Education, Health & Food Relief (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-451", "Investor & Corp Desk (EID Parry)", "E.I.D. - Parry (India) Limited", "Corporate Routing Desk", "India (Chennai, Tamil Nadu)",
     "investorservices@parry.murugappa.com", "", "https://www.eidparry.com/", "Supports education, healthcare, nutrition, and rural women's empowerment.", 88,
     "https://www.eidparry.com/", "EID Parry CSR Team", "Attention: EID Parry CSR Team — Child Education, Health & Hygiene (UP)",
     "EID Parry's commitment to community education, nutrition, and health aligns well with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-452", "Corporate Care (Zydus Wellness)", "Zydus Wellness Limited", "Official Corporate Contact", "India (Ahmedabad, Gujarat)",
     "customercare@zyduswellness.com", "", "https://www.zyduswellness.com/", "Nutrition & wellness leader supporting child nutrition, education, and women's health.", 89,
     "https://www.zyduswellness.com/", "Zydus Wellness CSR Team", "Attention: Zydus Wellness CSR — Child Nutrition, Education & Hygiene (UP)",
     "Zydus Wellness' focus on nutrition and wellness closely aligns with our Food For All, child education, and women's hygiene drives in Kanpur, UP."),
    ("NPF-453", "Corporate Desk (Voltas)", "Voltas Limited", "Official Corporate Contact", "India (Mumbai, Maharashtra)",
     "vcare@voltas.com", "", "https://www.voltas.com/", "Supports education, skilling, sanitation, and community healthcare.", 88,
     "https://www.voltas.com/", "Voltas CSR Team", "Attention: Voltas CSR Team — Child Education, Health & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-454", "Legal & Corp Desk (Bajaj Electricals)", "Bajaj Electricals Limited", "Corporate Secretarial / Legal Routing", "India (Mumbai, Maharashtra)",
     "legal@bajajelectricals.com", "", "https://www.bajajelectricals.com/", "Supports education, healthcare, women's empowerment, and sanitation.", 88,
     "https://www.bajajelectricals.com/", "Bajaj Electricals CSR Team", "Attention: Bajaj Electricals CSR — Education, Health & Women's Hygiene (UP)",
     "Bajaj Electricals' CSR commitment to education and community welfare aligns well with our active drives in Kanpur, Uttar Pradesh."),
]

def main():
    existing = list(csv.DictReader(open(MASTER_CSV, encoding="utf-8-sig")))
    existing_ids = {r["ID"] for r in existing}
    existing_emails = {r["Email"].strip().lower() for r in existing}
    existing_cos = {r["Company"].split("(")[0].strip().lower() for r in existing}

    all_new_rows = []
    sheet_ops = []

    for b_num, start_row, data_list in [(20, 382, BATCH_20), (21, 402, BATCH_21), (22, 422, BATCH_22), (23, 442, BATCH_23)]:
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

    payload_path = SCRATCH_DIR / "sheet_b20_to_b23_payload.json"
    payload_path.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"MASTER CSV TOTAL: {len(existing) + len(all_new_rows)} unique rows! (NEW: {len(all_new_rows)})")

if __name__ == "__main__":
    main()
