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

Could you kindly share your CSR grant / partnership guidelines or route this note to the concerned programme lead? We would welcome the opportunity to submit a formal concept note aligned with your priorities and share all compliance documentation upon request.

Warm regards,  
Shivam  
NayePankh Foundation Volunteer  
+91 9142841324 | https://nayepankh.com/"""

BATCH_24 = [
    ("NPF-455", "J.P. Morgan India CSR Team", "J.P. Morgan India (Global Philanthropy)", "Dedicated India CSR Email", "India (Mumbai / Bengaluru)",
     "J.P.Morgan.India.CSR@jpmorgan.com", "", "https://www.jpmorgan.com/", "Dedicated India CSR & Global Philanthropy mailbox managing major INR CSR grants.", 98,
     "https://www.jpmorgan.com/", "J.P. Morgan India CSR & Philanthropy Team", "CSR Partnership Inquiry: Child Education, Nutrition & Women's Hygiene (Kanpur, UP)",
     "J.P. Morgan's India CSR investments in inclusive community growth, education, and women's empowerment closely align with our active grassroots programmes in Kanpur, UP."),
    ("NPF-456", "Shiv Nadar Foundation Team", "Shiv Nadar Foundation", "Foundation Connect Desk", "India (Noida, Uttar Pradesh)",
     "foundationconnect@shivnadarfoundation.org", "", "https://www.shivnadarfoundation.org/", "Premier UP/NCR philanthropic foundation funding transformative education initiatives.", 97,
     "https://www.shivnadarfoundation.org/", "Shiv Nadar Foundation Team", "UP Education Philanthropy: Grassroots Child Learning & Welfare (Kanpur)",
     "As one of India's most respected education-focused foundations rooted in Uttar Pradesh, your mission deeply inspires our grassroots child education drives in Kanpur, UP."),
    ("NPF-457", "Azim Premji Foundation Grants", "Azim Premji Foundation", "Philanthropy Registrations Desk", "India (Bengaluru, Karnataka)",
     "philanthropy.registrations@azimpremjifoundation.org", "", "https://azimpremjifoundation.org/", "Major multi-year INR grantmaker supporting vulnerable communities, education, health, and nutrition.", 97,
     "https://azimpremjifoundation.org/", "Azim Premji Foundation Philanthropy Team", "Grant Inquiry: Grassroots Education, Nutrition & Women's Health (Kanpur, UP)",
     "Azim Premji Foundation's multi-year commitment to vulnerable communities, education, and health strongly resonates with our active grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-458", "EkStep Foundation Team", "EkStep Foundation", "Foundation Desk", "India (Bengaluru, Karnataka)",
     "info@ekstep.org", "", "https://ekstep.org/", "Nandan Nilekani philanthropic foundation strengthening foundational child learning.", 95,
     "https://ekstep.org/", "EkStep Foundation Team", "Foundational Child Education & Community Learning — Kanpur, UP",
     "EkStep's commitment to joyful foundational learning for children closely aligns with our weekend classes, mentorship, and learning-kit drives in Kanpur, Uttar Pradesh."),
    ("NPF-459", "Rainmatter Foundation Team", "Rainmatter Foundation (Zerodha)", "Foundation Partnerships Desk", "India (Bengaluru, Karnataka)",
     "info@rainmatter.org", "", "https://rainmatter.org/", "Nikhil Kamath / Zerodha philanthropic foundation funding resilient grassroots initiatives.", 92,
     "https://rainmatter.org/", "Rainmatter Foundation Team", "Grassroots Community Resilience & Impact — NayePankh Foundation (Kanpur, UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-460", "Wadhwani Foundation Grants", "Wadhwani Foundation", "Grants Support Desk", "India (Bengaluru / New Delhi)",
     "grants.support@wadhwanifoundation.org", "", "https://wadhwanifoundation.org/", "Major philanthropic foundation running large-scale India grant programmes.", 93,
     "https://wadhwanifoundation.org/", "Wadhwani Foundation Grants Team", "Grant Partnership Inquiry: NayePankh Foundation (Kanpur, Uttar Pradesh)",
     "I am reaching out to introduce NayePankh Foundation's grassroots education, food-relief, and women's health drives in Kanpur, Uttar Pradesh."),
    ("NPF-461", "GiveIndia Partnerships", "GiveIndia (Give.do)", "NGO Onboarding & Donor Platform", "India (Bengaluru / Mumbai)",
     "info@giveindia.org", "", "https://www.give.do/", "India's largest giving platform connecting verified 12A/80G NGOs to major corporate & retail donors.", 97,
     "https://www.give.do/", "GiveIndia Partnerships Team", "Verified NGO Onboarding & CSR Matchmaking — NayePankh Foundation (UP)",
     "We are reaching out to explore onboarding NayePankh Foundation on GiveIndia/Give.do to connect our verified 12A/80G programmes with corporate and individual donors."),
    ("NPF-462", "United Way Mumbai Team", "United Way Mumbai", "CSR Advisory & Grantmaking", "India (Mumbai, Maharashtra)",
     "contact@unitedwaymumbai.org", "", "https://www.unitedwaymumbai.org/", "Major CSR intermediary managing multi-crore corporate grants for vetted NGOs.", 96,
     "https://www.unitedwaymumbai.org/", "United Way Mumbai Partnerships Team", "CSR Implementing Partner Inquiry: Education, Nutrition & Hygiene (Kanpur, UP)",
     "United Way Mumbai's leadership in connecting corporate CSR funds with impactful grassroots NGOs motivates us to introduce our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-463", "United Way Delhi Team", "United Way Delhi", "North India CSR Grantmaking", "India (New Delhi, Delhi)",
     "info@unitedwaydelhi.org", "", "https://www.unitedwaydelhi.org/", "Active North India / NCR-UP CSR grantmaker focused on education, health, and nutrition.", 97,
     "https://www.unitedwaydelhi.org/", "United Way Delhi Partnerships Team", "North India / UP NGO Partnership: Education, Health & Food Relief (Kanpur)",
     "Given United Way Delhi's strong North India footprint in education, health, and community impact, we would be grateful to explore partnering on our Kanpur, UP drives."),
    ("NPF-464", "United Way Bengaluru Team", "United Way Bengaluru", "CSR Grantmaking Desk", "India (Bengaluru, Karnataka)",
     "info@uwbengaluru.org", "", "https://www.uwbengaluru.org/", "Major CSR intermediary partnering with large MNCs for education and health grants.", 95,
     "https://www.uwbengaluru.org/", "United Way Bengaluru Team", "Grassroots CSR Partnership Inquiry — NayePankh Foundation (Kanpur, UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-465", "United Way Hyderabad Team", "United Way Hyderabad", "CSR Grantmaking Desk", "India (Hyderabad, Telangana)",
     "contact@unitedwayhyderabad.org", "", "https://unitedwayhyderabad.org/", "CSR intermediary managing corporate grants in education, health, and livelihoods.", 94,
     "https://unitedwayhyderabad.org/", "United Way Hyderabad Team", "NGO Partner Inquiry: Food Relief, Education & Women's Hygiene (UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene programmes in Kanpur, Uttar Pradesh."),
    ("NPF-466", "NASSCOM Foundation Team", "NASSCOM Foundation", "CSR & Social Impact Desk", "India (Noida, Uttar Pradesh)",
     "info@nasscomfoundation.org", "", "https://www.nasscomfoundation.org/", "Noida, UP-based tech philanthropy giant funding education, women's welfare, and inclusion.", 97,
     "https://www.nasscomfoundation.org/", "NASSCOM Foundation Team", "UP CSR Collaboration: Child Education, Women's Welfare & Inclusion (Kanpur)",
     "With NASSCOM Foundation headquartered in Uttar Pradesh, we admired your leadership in education and inclusion and would love to share our grassroots work in Kanpur, UP."),
    ("NPF-467", "CSRBOX Partnerships Team", "CSRBOX (Renalysis Consultants)", "India CSR Matchmaking Hub", "India (Ahmedabad, Gujarat)",
     "info@csrbox.org", "", "https://csrbox.org/", "India's largest CSR intelligence & corporate-NGO matchmaking platform.", 95,
     "https://csrbox.org/", "CSRBOX Partnerships Team", "CSR Showcase & Implementing Partner Listing — NayePankh Foundation (UP)",
     "I am reaching out to explore listing NayePankh Foundation's verified Kanpur, UP programmes on CSRBOX to connect with aligned corporate CSR partners."),
    ("NPF-468", "CII Foundation Team", "CII Foundation (Confederation of Indian Industry)", "National Industry CSR Desk", "India (New Delhi, Delhi)",
     "info@cii.in", "", "https://www.cii.in/", "India's apex industry body mobilizing heavy CSR partnerships for health, nutrition, and education.", 94,
     "https://www.cii.in/", "CII Foundation & CSR Team", "Attention: CII Foundation — Grassroots Education, Nutrition & Hygiene (UP)",
     "CII Foundation's work mobilizing corporate CSR for community health, nutrition, and education aligns closely with our active drives in Kanpur, Uttar Pradesh."),
    ("NPF-469", "Forbes Marshall Foundation", "Forbes Marshall (Social Initiatives)", "Dedicated Social Initiatives Email", "India (Pune, Maharashtra)",
     "socini@forbesmarshall.com", "", "https://www.forbesmarshall.com/", "Dedicated social initiatives desk funding education, maternal/women's health, and sanitation.", 96,
     "https://www.forbesmarshall.com/", "Forbes Marshall Social Initiatives Team", "Attention: Social Initiatives — Child Education, Women's Health & Hygiene (UP)",
     "Forbes Marshall's long-standing social commitment to education, women's health, and community well-being strongly resonates with our drives in Kanpur, Uttar Pradesh."),
    ("NPF-470", "Lila Poonawalla Foundation", "Lila Poonawalla Foundation", "Dedicated Girls' Education Foundation", "India (Pune, Maharashtra)",
     "info@lilapoonawallafoundation.com", "", "https://www.lilapoonawallafoundation.com/", "Major Poonawalla foundation championing girls' education and women's empowerment.", 94,
     "https://www.lilapoonawallafoundation.com/", "Lila Poonawalla Foundation Team", "Girls' Education & Menstrual Hygiene Collaboration — Kanpur, UP",
     "Lila Poonawalla Foundation's inspiring dedication to girls' education and empowerment strongly mirrors our work in child education and women's hygiene in Kanpur, UP."),
    ("NPF-471", "Deshpande Foundation India", "Deshpande Foundation India", "Foundation Desk", "India (Hubballi, Karnataka)",
     "info@deshpandefoundation.org", "", "https://www.deshpandefoundation.org/", "Major philanthropic foundation catalyzing grassroots social impact and education.", 93,
     "https://www.deshpandefoundation.org/", "Deshpande Foundation Team", "Grassroots Impact Collaboration — NayePankh Foundation (Kanpur, UP)",
     "Deshpande Foundation's model for scalable grassroots impact motivates us to introduce our food-relief, education, and women's hygiene programmes in Kanpur, UP."),
    ("NPF-472", "Shantilal Muttha Foundation", "Shantilal Muttha Foundation (SMF)", "Foundation Admin / Partnerships", "India (Pune, Maharashtra)",
     "gkulkarni@mutthafoundation.org", "", "https://mutthafoundation.org/", "Major foundation transforming education, nutrition, and community welfare across India.", 92,
     "https://mutthafoundation.org/", "Shantilal Muttha Foundation Team", "Attention: SMF Partnerships — Child Education & Community Welfare (UP)",
     "Shantilal Muttha Foundation's work in education and social development resonates deeply with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-473", "SK Foundation (SK Finance)", "SK Foundation (SK Finance Ltd)", "Dedicated CSR Email", "India (Jaipur, Rajasthan)",
     "csr@skfoundation.in", "", "https://skfoundation.in/", "Dedicated CSR foundation funding education, healthcare, sanitation, and women's welfare.", 94,
     "https://skfoundation.in/", "SK Foundation CSR Team", "Attention: SK Foundation CSR — Education, Health & Women's Hygiene (UP)",
     "SK Foundation's CSR commitment to education, healthcare, and community welfare aligns closely with our active grassroots programmes in Kanpur, Uttar Pradesh."),
    ("NPF-474", "Superhouse Limited (Kanpur/Unnao)", "Superhouse Limited", "Local UP Industrial Corporate Desk", "India (Kanpur / Unnao, UP)",
     "share@superhouse.in", "", "https://www.superhouse.in/", "Major Kanpur/Unnao-based listed exporter with local UP Schedule VII CSR mandate.", 95,
     "https://www.superhouse.in/", "Superhouse Limited CSR Team", "Local Kanpur/Unnao CSR Partnership — NayePankh Foundation",
     "As a fellow Kanpur/Unnao organisation, we would be honored to partner with Superhouse Limited on local food relief, child education, and women's hygiene drives in Kanpur."),
]

BATCH_25 = [
    ("NPF-475", "Corporate Affairs & CSR (BMW India)", "BMW India Private Limited", "Dedicated Corporate Affairs / CSR Email", "India (Gurugram, Haryana)",
     "corporateaffairs@bmw.in", "", "https://www.bmw.in/", "Dedicated Corporate Affairs inbox managing BMW India's INR CSR programmes.", 96,
     "https://www.bmw.in/", "BMW India Corporate Affairs & CSR Team", "Attention: BMW India CSR — Child Education, Nutrition & Women's Hygiene (UP)",
     "BMW India's CSR commitment to education, community health, and social sustainability strongly aligns with our active programmes in Kanpur, Uttar Pradesh."),
    ("NPF-476", "Sarita Bahl (Bayer Foundation India)", "Bayer India / Bayer Foundation India", "CSR & Foundation Lead", "India (Mumbai / Thane, MH)",
     "sarita.bahl@bayer.com", "", "https://www.bayer.in/", "Named lead overseeing Bayer's health, nutrition, and community CSR in India.", 97,
     "https://www.bayer.in/", "Ms. Bahl and Bayer Foundation India Team", "Attention: Ms. Sarita Bahl — Nutrition, Health & Child Education CSR (UP)",
     "Bayer's Hunger for None & Health for All commitment closely mirrors our Food For All, education, and women's health drives in Kanpur, Uttar Pradesh."),
    ("NPF-477", "Pankaj Bahl (Legal & Secretarial / CSR)", "BASF India Limited", "Sr. Manager - Legal & Secretarial", "India (Mumbai, Maharashtra)",
     "pankaj.bahl@basf.com", "", "https://www.basf.com/in/en.html", "BASF India runs WASH, child education, and nutrition CSR programmes under Section 135.", 94,
     "https://www.basf.com/", "Mr. Bahl and BASF India CSR Team", "Attention: BASF India CSR — Education, Hygiene & Food Relief (Kanpur, UP)",
     "BASF India's commitment to education, water/sanitation, and community well-being resonates closely with our grassroots work in Kanpur, Uttar Pradesh."),
    ("NPF-478", "Reckitt India Corporate / CSR", "Reckitt India (Dettol / Harpic)", "Corporate Help & Routing Desk", "India (Gurugram, Haryana)",
     "indiahelp@reckitt.com", "", "https://www.reckitt.com/countries/india/", "Global leader in Dettol Banega Swasth India — massive hygiene & sanitation CSR spend.", 95,
     "https://www.reckitt.com/", "Reckitt India CSR / Banega Swasth India Team", "Attention: Banega Swasth India / CSR — Women's Hygiene & Education (UP)",
     "Reckitt's flagship Banega Swasth India hygiene mission directly aligns with our menstrual hygiene, sanitation, and child education drives in Kanpur, Uttar Pradesh."),
    ("NPF-479", "PepsiCo India Secretarial / CSR", "PepsiCo India Holdings Pvt Ltd", "Corporate Secretarial Routing", "India (Gurugram, Haryana)",
     "secretarial.cs@pepsico.com", "", "https://www.pepsicoindia.co.in/", "Massive Indian INR CSR spender in nutrition, food security, water, and women's empowerment.", 94,
     "https://www.pepsicoindia.co.in/", "PepsiCo India CSR Team", "Attention: PepsiCo India CSR — Food Relief, Nutrition & Women's Hygiene (UP)",
     "PepsiCo India's focus on nutrition, water, and women's empowerment strongly complements our Food For All, education, and hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-480", "Boeing India Corporate / CSR", "Boeing India Private Limited", "Corporate Compliance Routing", "India (New Delhi / Bengaluru)",
     "boeingindiacompliance@boeing.com", "", "https://www.boeing.co.in/", "Boeing Global Engagement funds child education, nutrition, and healthcare across India.", 92,
     "https://www.boeing.co.in/", "Boeing India Global Engagement & CSR Team", "Attention: Boeing India CSR — Child Education, Health & Nutrition (UP)",
     "Boeing India's community engagement in education, health, and underserved youth closely aligns with our ongoing field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-481", "Rahul Virkar (Sustainability / Comms)", "Standard Chartered Bank India", "External Comms & Sustainability Lead", "India (Mumbai, Maharashtra)",
     "rahul.virkar@sc.com", "", "https://www.sc.com/in/", "Futuremakers & WASHE programmes fund education, women's empowerment, and sanitation.", 96,
     "https://www.sc.bank.in/", "Mr. Virkar and Standard Chartered India CSR Team", "Attention: Standard Chartered Futuremakers / CSR — Education & Hygiene (UP)",
     "Standard Chartered's Futuremakers and WASHE initiatives closely align with our education, food-relief, and menstrual hygiene drives in Kanpur, Uttar Pradesh."),
    ("NPF-482", "Goldman Sachs India Corp Sec", "Goldman Sachs Services / India", "Corporate Secretarial Routing", "India (Mumbai / Bengaluru)",
     "gs-mumbai-corpsec@gs.com", "", "https://www.goldmansachs.com/", "10,000 Women & India CSR initiatives fund women's empowerment, education, and health.", 93,
     "https://www.goldmansachs.com/", "Goldman Sachs India Corporate Engagement & CSR Team", "Attention: Goldman Sachs India CSR — Women's Welfare & Education (UP)",
     "Goldman Sachs' commitment to women's empowerment and community education resonates strongly with our grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-483", "Naraayan Kannan (Director - Comms)", "Nissan Motor India Pvt Ltd", "Director - Communications", "India (Gurugram / Chennai)",
     "naraayan.kannan@email.nissan.in", "", "https://www.nissan.in/", "Nissan India CSR supports education, healthcare, sanitation, and community welfare.", 92,
     "https://www.nissan.in/", "Mr. Kannan and Nissan India CSR Team", "Attention: Nissan India CSR — Child Education, Health & Hygiene (UP)",
     "I am reaching out to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene work in Kanpur, Uttar Pradesh."),
    ("NPF-484", "Kia India Corporate / CSR Routing", "Kia India Private Limited", "Official Routing Desk", "India (Gurugram / Anantapur)",
     "kiacare@kiaindia.net", "", "https://www.kia.com/in/", "Active CSR portal funding education, health, sanitation, and women's empowerment.", 90,
     "https://www.kia.com/", "Kia India CSR Team", "Attention: Kia India CSR — Child Education, Health & Women's Hygiene (UP)",
     "Kia India's CSR focus on community well-being and education aligns closely with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-485", "Volkswagen India Corporate Routing", "Skoda Auto Volkswagen India Pvt Ltd", "Official Routing Desk", "India (Pune, Maharashtra)",
     "customer.care@volkswagen.co.in", "", "https://www.volkswagen.co.in/", "Supports education, preventive health, water, and women's empowerment under INR CSR.", 89,
     "https://www.volkswagen.co.in/", "Skoda Auto Volkswagen India CSR Team", "Attention: SAVWIPL CSR Team — Education, Health & Hygiene (Kanpur, UP)",
     "I am writing to introduce NayePankh Foundation's grassroots food-relief, child education, and women's hygiene initiatives in Kanpur, Uttar Pradesh."),
    ("NPF-486", "Philips Sustainability Desk", "Philips India Limited", "Sustainability & CSR Desk", "India (Gurugram / Pune)",
     "philips.sustainability@philips.com", "", "https://www.philips.co.in/", "Focuses on preventive healthcare, maternal/women's health, and community well-being.", 94,
     "https://www.philips.com/", "Philips Sustainability & India CSR Team", "Attention: Philips India CSR — Maternal/Women's Health, Hygiene & Education (UP)",
     "Philips' mission to improve lives through health and well-being strongly resonates with our menstrual hygiene, food-relief, and education drives in Kanpur, UP."),
    ("NPF-487", "Prashant Desai (Chairman's Office)", "Serum Institute of India Pvt Ltd", "Chairman's Office (Poonawalla Group)", "India (Pune, Maharashtra)",
     "prashant.desai@seruminstitute.com", "", "https://www.seruminstitute.com/", "India's largest private philanthropic healthcare group (Poonawalla Foundation).", 96,
     "https://www.seruminstitute.com/", "Mr. Desai and Serum Institute / Poonawalla CSR Team", "Attention: Serum Institute CSR — Health, Hygiene, Nutrition & Education (UP)",
     "Poonawalla Group's extraordinary leadership in public health deeply inspires us to introduce our active women's health, food-relief, and education drives in Kanpur, UP."),
    ("NPF-488", "Nirma Limited Corporate / CSR", "Nirma Limited", "Official Corporate Contact", "India (Ahmedabad, Gujarat)",
     "info@nirma.co.in", "", "https://www.nirma.co.in/", "Nirma Education & Research Foundation funds large-scale education and community welfare.", 93,
     "https://www.nirma.co.in/", "Nirma Group CSR & Foundation Team", "Attention: Nirma CSR Team — Child Education, Health & Food Relief (UP)",
     "Nirma Group's legacy in education and social upliftment aligns closely with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-489", "Gharda Chemicals ESG / CSR", "Gharda Chemicals Limited", "Dedicated ESG & CSR Email", "India (Mumbai, Maharashtra)",
     "esg@gharda.com", "", "https://www.gharda.com/", "Dedicated ESG/CSR desk funding rural healthcare, education, and women's empowerment.", 94,
     "https://www.gharda.com/", "Gharda Chemicals ESG & CSR Team", "Attention: Gharda Chemicals CSR — Education, Health & Women's Hygiene (UP)",
     "Gharda Chemicals' CSR focus on community health, education, and women's welfare resonates strongly with our grassroots drives in Kanpur, Uttar Pradesh."),
    ("NPF-490", "Haldia Petrochemicals Corp Desk", "Haldia Petrochemicals Limited (HPL)", "Investor & Corporate Routing", "India (Kolkata, West Bengal)",
     "investors@hpl.co.in", "", "https://www.haldiapetrochemicals.com/", "Major petrochemical company funding education, health, nutrition, and sanitation.", 89,
     "https://www.haldiapetrochemicals.com/", "Haldia Petrochemicals CSR Team", "Attention: HPL CSR Team — Child Education, Nutrition & Hygiene (UP)",
     "HPL's CSR commitment to education, healthcare, and community well-being aligns well with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-491", "Kamdhenu Limited CSR / CS", "Kamdhenu Limited", "Corporate Secretarial Routing", "India (Gurugram, Haryana)",
     "cs@kamdhenulimited.com", "", "https://www.kamdhenulimited.com/", "Kamdhenu Jeevandhara Foundation runs education, health, food-relief, and women's drives.", 92,
     "https://www.kamdhenulimited.com/", "Kamdhenu Jeevandhara Foundation & CSR Team", "Attention: Kamdhenu Jeevandhara Foundation — Education & Food Relief (UP)",
     "Kamdhenu Jeevandhara Foundation's dedication to education, health, and nutrition strongly mirrors our ongoing drives in Kanpur, Uttar Pradesh."),
    ("NPF-492", "Anindya Pal (ESG / Sustainability)", "Shyam Metalics and Energy Limited", "ESG & Sustainability Contact", "India (Kolkata, West Bengal)",
     "anindya.pal@shyamgroup.com", "", "https://www.shyammetalics.com/", "Large metals group funding schools, health camps, nutrition, and women's welfare.", 92,
     "https://www.shyammetalics.com/", "Mr. Pal and Shyam Metalics CSR Team", "Attention: Shyam Metalics CSR — Education, Health & Food Relief (UP)",
     "Shyam Metalics' CSR focus on community health, education, and nutrition aligns well with our active field programmes in Kanpur, Uttar Pradesh."),
    ("NPF-493", "Lohia Corp Limited (Kanpur HQ)", "Lohia Corp Limited", "Local Kanpur Listed/Major HQ", "India (Kanpur, Uttar Pradesh)",
     "cs@lohiagroup.com", "", "https://www.lohiagroup.com/", "Flagship Kanpur industrial group with direct local Schedule VII CSR mandate in Kanpur!", 98,
     "https://www.lohiagroup.com/", "Lohia Corp CSR & Foundation Team", "Local Kanpur CSR Partnership — NayePankh Foundation (Kanpur, UP)",
     "As one of Kanpur's most respected industrial leaders, Lohia Corp's commitment to our city makes us eager to share NayePankh Foundation's active local food-relief, child education, and women's hygiene drives right here in Kanpur."),
    ("NPF-494", "Kanpur Plastipack Limited (Kanpur HQ)", "Kanpur Plastipack Limited", "Local Kanpur Listed Company CS", "India (Kanpur, Uttar Pradesh)",
     "secretary@kanplas.com", "", "https://www.kanplas.com/", "Kanpur-headquartered listed company — highest local geography alignment for CSR!", 98,
     "https://www.kanplas.com/", "Kanpur Plastipack CSR Team", "Local Kanpur CSR Collaboration — NayePankh Foundation (Kanpur, UP)",
     "As a fellow Kanpur-headquartered organisation, Kanpur Plastipack's local roots align naturally with NayePankh Foundation's active food-relief, child education, and women's hygiene programmes serving communities across Kanpur."),
]

def main():
    existing = list(csv.DictReader(open(MASTER_CSV, encoding="utf-8-sig")))
    existing_ids = {r["ID"] for r in existing}
    existing_emails = {r["Email"].strip().lower() for r in existing}
    existing_cos = {r["Company"].split("(")[0].strip().lower() for r in existing}

    all_new_rows = []
    sheet_ops = []

    for b_num, start_row, data_list in [(24, 456, BATCH_24), (25, 476, BATCH_25)]:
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

    payload_path = SCRATCH_DIR / "sheet_b24_b25_payload.json"
    payload_path.write_text(json.dumps(sheet_ops, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"MASTER CSV TOTAL: {len(existing) + len(all_new_rows)} unique rows! (NEW: {len(all_new_rows)})")

if __name__ == "__main__":
    main()
