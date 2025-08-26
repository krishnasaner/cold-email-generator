#!/usr/bin/env python3
"""
Cold Email Generator (verbose)
- Reads leads from CSV
- Renders subject+body from template
- Writes generated_emails.csv
- Optional preview printing
"""

import argparse, csv, os, random, re, sys, time
from dataclasses import dataclass
from typing import List

SUBJECT_BANK = [
    "Quick idea for {company}",
    "A fast win for your {role} team",
    "{first_name}, thought this might help",
    "Cut time-to-value at {company}",
    "{company} + a 15-min idea?",
]

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

@dataclass
class Lead:
    first_name: str
    company: str
    role: str
    pain_point: str
    website: str
    email: str

def valid_email(addr: str) -> bool:
    return bool(EMAIL_REGEX.match(addr or ""))

def load_leads(path: str) -> List[Lead]:
    leads: List[Lead] = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"first_name", "company", "role", "pain_point", "website", "email"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"[ERROR] Missing columns in leads CSV: {', '.join(sorted(missing))}")
        for row in reader:
            lead = Lead(
                first_name=(row.get("first_name") or "").strip(),
                company=(row.get("company") or "").strip(),
                role=(row.get("role") or "").strip(),
                pain_point=(row.get("pain_point") or "").strip(),
                website=(row.get("website") or "").strip(),
                email=(row.get("email") or "").strip(),
            )
            if not valid_email(lead.email):
                print(f"[WARN] Skipping invalid email: {lead.email} ({lead.company})", file=sys.stderr)
                continue
            leads.append(lead)
    if not leads:
        raise SystemExit("[ERROR] No valid leads found.")
    return leads

def render_subject(lead: Lead) -> str:
    template = random.choice(SUBJECT_BANK)
    return template.format(first_name=lead.first_name, company=lead.company, role=lead.role)

def render_body(template_text: str, lead: Lead) -> str:
    return template_text.format(
        first_name=lead.first_name,
        company=lead.company,
        role=lead.role,
        pain_point=lead.pain_point,
        website=lead.website,
        email=lead.email,
    )

def main():
    parser = argparse.ArgumentParser(description="Generate (and optionally send) cold emails.")
    parser.add_argument("--leads", required=True, help="Path to leads.csv")
    parser.add_argument("--template", required=True, help="Path to email template (str.format style)")
    parser.add_argument("--out", default="generated_emails.csv", help="Output CSV file")
    parser.add_argument("--preview", type=int, default=0, help="Print the first N emails and exit")
    args = parser.parse_args()

    print("[INFO] CWD:", os.getcwd())
    print("[INFO] args:", vars(args))

    # Load template
    with open(args.template, "r", encoding="utf-8") as f:
        template_text = f.read()
    print("[INFO] Loaded template chars:", len(template_text))

    # Load leads
    leads = load_leads(args.leads)
    print("[INFO] Loaded leads:", len(leads))

    # Generate
    rows = []
    for i, lead in enumerate(leads, 1):
        subject = render_subject(lead)
        body = render_body(template_text, lead)
        rows.append({"email": lead.email, "subject": subject, "body": body})

        if args.preview and i <= args.preview:
            print("=" * 72)
            print(f"To: {lead.email}")
            print(f"Subject: {subject}")
            print(body)
            print("=" * 72)

    out_path = os.path.abspath(args.out)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["email", "subject", "body"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"[OK] Wrote {len(rows)} rows to {out_path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        # Ensure message prints in PowerShell/VS Code
        print(e)
        raise
    except Exception:
        import traceback
        traceback.print_exc()
        raise
