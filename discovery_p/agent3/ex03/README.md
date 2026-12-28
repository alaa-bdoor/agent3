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

## Reading the Room

Tool used: Claude

**Step 2 prompt:**

```
Using only the information in this profile, write a 5-line outreach email.
Reference at least 2 specific details. Do not invent anything.
```

### Step 2 — without the system prompt

```
Hi Sophie,
With your Q3 audit ahead, I wanted to reach out about how MediCare Solutions manages patient records.
Relying on Excel and paper across a 120-person company can mean a heavy manual workload.
We help bring patient data into one centralized system, so your team spends less time chasing information.
Could we set up a 20-minute call next week to talk about what you need before the audit?
```

### Step 2 — with the system prompt

**System prompt:**

```
You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.
```

**Result:**

```
Hi Sophie,
I understand MediCare Solutions is looking for a solution before its Q3 audit.
Your current tools are Excel and paper-based patient records, with no centralized patient data system.
If reducing that manual workload is a priority, I'd like to explore whether our software can help.
Would you be open to a short call to tell me what the audit requires from your records?
```

## First Email

**SYSTEM_PROMPT:**

```
You are a sales representative at a software company.
You write short, personalized outreach emails.

Rules:
- Never invent information about the client or about our product.
- Use only what is explicitly written in the client profile.
- Do not add statistics, features, past conversations, or names.
- If a field is missing or "unknown", do not guess it.
- Address the contact by their first name.
- The email body must be 5 to 8 lines, with one sentence per line.
- End with one clear call to action.
- Sign off as "Sales Representative".
- Return only the email, with no introduction or explanation.
```

**USER_PROMPT_TEMPLATE:**

```
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile.
Connect their pain point to their current tools and to the note.
```

## Three Clients No Excuses

**Hardest client to write for:** the third one, because every field in the profile is "unknown". There is no name, company or pain point to personalize with, so the email has to be honest and ask questions instead of inventing details.

**System prompt addition for outdated data:**

```
The client data may be outdated: their role, tools or priorities may have changed.
You MUST include exactly one natural sentence that checks this, for example:
"If your role or priorities have changed recently, I'd love to hear what matters to you now."
Describe their situation as your understanding ("As I understand it, ..."), not as a fact.
Do not apologize and do not add a disclaimer.
```
