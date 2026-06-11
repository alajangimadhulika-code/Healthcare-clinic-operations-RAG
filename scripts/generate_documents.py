from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
DOCS_DIR = BASE_DIR / "data" / "source_docs"


TOPICS = [
    {
        "prefix": "DIAB",
        "name": "Type 2 Diabetes Care",
        "keywords": ["diabetes", "A1C", "metformin", "glucose", "foot exam", "retinopathy"],
        "sections": [
            "Adults with type 2 diabetes should receive A1C testing every three months when therapy changes and every six months when stable.",
            "First-line treatment usually includes nutrition counseling, physical activity, weight management, and metformin unless contraindicated.",
            "Annual foot examination, kidney function testing, urine albumin screening, and retinal screening reduce avoidable complications.",
            "Escalation should be considered when A1C remains above individualized target despite adherence and lifestyle support.",
            "Patient education should include hypoglycemia symptoms, medication timing, glucose monitoring, sick-day planning, and follow-up access.",
        ],
    },
    {
        "prefix": "HYP",
        "name": "Hypertension Management",
        "keywords": ["hypertension", "blood pressure", "sodium", "ACE inhibitor", "home monitoring"],
        "sections": [
            "Blood pressure should be confirmed with repeated office readings or validated home monitoring before long-term treatment decisions.",
            "Lifestyle treatment includes sodium reduction, regular aerobic activity, limited alcohol intake, sleep assessment, and weight reduction.",
            "Medication selection may include thiazide-type diuretics, ACE inhibitors, ARBs, or calcium channel blockers based on patient factors.",
            "Follow-up within four weeks is recommended after medication initiation or dose adjustment until blood pressure is controlled.",
            "Urgent evaluation is required for severe blood pressure elevation with chest pain, neurologic symptoms, or acute kidney injury.",
        ],
    },
    {
        "prefix": "ASTH",
        "name": "Asthma Protocols",
        "keywords": ["asthma", "inhaler", "spirometry", "wheeze", "exacerbation", "steroid"],
        "sections": [
            "Asthma assessment should document symptom frequency, nighttime awakenings, reliever use, triggers, and activity limitation.",
            "Spirometry is recommended for diagnosis when feasible and should be repeated when control changes or treatment is adjusted.",
            "Every patient should have an inhaler technique check and a written action plan for worsening cough, wheeze, or shortness of breath.",
            "Controller therapy should be stepped up when symptoms remain uncontrolled and stepped down after sustained control.",
            "Emergency referral is needed for severe exacerbation, poor response to bronchodilator treatment, cyanosis, or exhaustion.",
        ],
    },
    {
        "prefix": "INF",
        "name": "Infection Control",
        "keywords": ["infection", "hand hygiene", "PPE", "isolation", "disinfection", "exposure"],
        "sections": [
            "Hand hygiene is required before and after patient contact, after glove removal, and after contact with potentially contaminated surfaces.",
            "Personal protective equipment should match the anticipated exposure risk and must be removed without contaminating clothing or skin.",
            "Exam rooms should be disinfected between patients using approved contact times for high-touch surfaces and reusable equipment.",
            "Patients with suspected airborne or highly contagious illness should be masked, separated quickly, and placed in the appropriate room.",
            "Staff exposures must be reported immediately for risk assessment, documentation, counseling, and post-exposure follow-up.",
        ],
    },
    {
        "prefix": "MED",
        "name": "Medication Safety",
        "keywords": ["medication", "reconciliation", "allergy", "dose", "adverse event", "high-alert"],
        "sections": [
            "Medication reconciliation should occur at every transition of care and include prescriptions, over-the-counter drugs, supplements, and allergies.",
            "High-alert medications require independent double-checks, clear labeling, indication review, and patient-specific dosing verification.",
            "Allergy documentation must include reaction type, severity, date if known, and whether the reaction represents intolerance or true allergy.",
            "Patients should receive plain-language medication instructions covering dose, timing, missed doses, side effects, and storage.",
            "Adverse drug events should be documented, communicated to the care team, and reviewed for preventable system causes.",
        ],
    },
    {
        "prefix": "TEL",
        "name": "Telehealth Workflow",
        "keywords": ["telehealth", "remote", "video", "consent", "identity", "follow-up"],
        "sections": [
            "Telehealth visits require identity verification, patient location confirmation, consent, and documentation of technology limitations.",
            "Remote encounters are appropriate for stable chronic disease follow-up, medication review, results counseling, and minor acute concerns.",
            "Patients with red-flag symptoms should be redirected to in-person evaluation, urgent care, or emergency services.",
            "Clinicians should document assessment limits when physical examination is incomplete because the visit occurred by video or phone.",
            "Follow-up instructions must include escalation criteria, prescriptions, testing plans, and how the patient will receive results.",
        ],
    },
    {
        "prefix": "PRIV",
        "name": "Patient Privacy",
        "keywords": ["privacy", "HIPAA", "consent", "minimum necessary", "record", "disclosure"],
        "sections": [
            "Staff should access only the minimum necessary patient information required for assigned clinical or administrative duties.",
            "Patient identity must be verified before discussing protected health information by phone, portal, video, or in person.",
            "Written authorization is required for many non-treatment disclosures unless a specific legal or operational exception applies.",
            "Privacy incidents should be reported promptly so the organization can assess risk, mitigate harm, and meet notification obligations.",
            "Records should not be left visible in public areas, and screens must be locked when workstations are unattended.",
        ],
    },
    {
        "prefix": "LAB",
        "name": "Laboratory Workflow",
        "keywords": ["laboratory", "specimen", "label", "critical result", "collection", "rejection"],
        "sections": [
            "Specimens must be labeled at the point of collection using two patient identifiers and the collection date and time.",
            "Common rejection reasons include unlabeled specimens, wrong containers, insufficient volume, hemolysis, and delayed transport.",
            "Critical laboratory results require timely clinician notification, read-back confirmation, and documentation of the communication.",
            "Fasting requirements, medication timing, and collection instructions should be explained before ordering tests that depend on preparation.",
            "Chain-of-custody specimens require special documentation, secure handling, and controlled transfer between responsible staff.",
        ],
    },
    {
        "prefix": "TRI",
        "name": "Emergency Triage",
        "keywords": ["triage", "emergency", "chest pain", "stroke", "sepsis", "red flag"],
        "sections": [
            "Triage should identify red-flag symptoms such as chest pain, severe shortness of breath, stroke signs, syncope, or uncontrolled bleeding.",
            "Possible stroke requires immediate emergency activation when facial droop, arm weakness, speech difficulty, or sudden neurologic deficit is present.",
            "Possible sepsis should be considered when infection symptoms occur with fever, low blood pressure, confusion, rapid breathing, or high heart rate.",
            "Patients with unstable vital signs should not wait for routine appointments and should be directed to emergency care.",
            "Telephone triage documentation should include symptom onset, severity, relevant history, disposition, and patient understanding.",
        ],
    },
    {
        "prefix": "CKD",
        "name": "Chronic Kidney Disease",
        "keywords": ["kidney", "CKD", "eGFR", "albumin", "nephrology", "NSAID"],
        "sections": [
            "Chronic kidney disease monitoring includes eGFR, urine albumin, blood pressure, medication review, and diabetes control when applicable.",
            "Patients with CKD should avoid unnecessary NSAID exposure and should receive dose adjustment for renally cleared medications.",
            "Nephrology referral is recommended for rapidly declining eGFR, severe albuminuria, resistant hypertension, or advanced kidney disease.",
            "Education should cover hydration, sick-day medication rules, blood pressure goals, and avoidance of nephrotoxic agents.",
            "Abnormal kidney results should be repeated when clinically appropriate to distinguish persistent disease from temporary injury.",
        ],
    },
]


def document_text(topic: dict, variant: int) -> str:
    doc_id = f"{topic['prefix']}-{variant:02d}"
    title = f"{topic['name']} Source {variant}"
    focus = topic["sections"][variant - 1]
    related = [section for index, section in enumerate(topic["sections"], start=1) if index != variant]
    keywords = ", ".join(topic["keywords"])
    return f"""# {title}

**Document ID:** {doc_id}
**Domain:** Healthcare Clinic Operations
**Topic Keywords:** {keywords}

## Purpose
This document supports clinic staff who need consistent, evidence-informed operational guidance for {topic['name'].lower()}.

## Primary Guidance
{focus}

## Supporting Details
{related[0]}
{related[1]}

## Documentation Requirements
The care team should record the assessment, patient-specific risks, education provided, and any escalation decision. The record should use clear language so another clinician can understand the decision later.

## Quality Check
Supervisors should audit a small sample of encounters each month for complete documentation and alignment with this {topic['name'].lower()} guidance.
"""


def main() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    for old_doc in DOCS_DIR.glob("*.md"):
        old_doc.unlink()

    count = 0
    for topic in TOPICS:
        for variant in range(1, 6):
            doc_id = f"{topic['prefix']}-{variant:02d}"
            path = DOCS_DIR / f"{doc_id}.md"
            path.write_text(document_text(topic, variant), encoding="utf-8")
            count += 1
    print(f"Generated {count} documents in {DOCS_DIR}")


if __name__ == "__main__":
    main()
