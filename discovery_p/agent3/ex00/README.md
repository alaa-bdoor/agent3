# Agentic 3x0 — Feed the Machine

## Data vs Invention

Tool used: Claude

### Test A — no data, generic prompt

**Prompt:**

```
You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.
```

**Result:**

```
Subject: Simplifying daily operations for your healthcare team

Hi [Name],

I know healthcare teams are often stretched thin, with too much time going into
paperwork, scheduling, and disconnected systems.

At [Company Name], we build software that helps healthcare organizations
streamline workflows, keep information in one place, and free up more time
for patient care.

Would you be open to a 15-minute call next week to see if this could help
your team?

Best regards,
[Your Name]
[Company Name]
```

### Test B — with real data

**Prompt:**

```
You are a sales representative at a software company.
Here is the profile of a prospect:
Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.
Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.
```

**Result:**

```
Subject: Centralizing patient data before your Q3 audit

Hi Sophie,

I understand MediCare Solutions is looking for a solution before your Q3 audit.

With patient records on paper and work running through Excel, the lack of a
centralized system can mean a lot of manual effort, especially across a team
of 120.

We'd like to help you bring patient data into one place and reduce that workload.

Would you have 20 minutes next week to walk me through what needs to be ready
for the audit?

Best regards,
[Your Name]
```

