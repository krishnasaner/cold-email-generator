# Cold Email Generator (Python)

## Files
- `leads.csv` — sample leads (edit with your prospects)
- `email_template.txt` — personalize with your offer
- `cold_email_generator.py` — generator script

## Quickstart
```bash
cd /mnt/data/cold_email_generator
python3 cold_email_generator.py --leads leads.csv --template email_template.txt --out generated_emails.csv --preview 2
python3 cold_email_generator.py --leads leads.csv --template email_template.txt --out generated_emails.csv
```

## Optional Sending (SMTP)
Set environment variables:
- `SMTP_SERVER`, `SMTP_PORT` (587), `SMTP_USER`, `SMTP_PASS`, `SENDER`

Then run:
```bash
python3 cold_email_generator.py --leads leads.csv --template email_template.txt --out generated_emails.csv --send --rate 10
```

## Tips
- Keep subjects under ~45 characters.
- 1 clear ask, 3–5 short lines.
- Throttle sends and warm up domain to protect deliverability.
- Always include a plain‑text version (this script sends plain‑text only).
