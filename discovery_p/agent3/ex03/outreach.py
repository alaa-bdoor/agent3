"""
outreach.py
--------
Base script for Agentic 3x0 - Feed the Machine

This script:
  1. Loads your API key from the .env file
  2. Reads client profiles from clients.txt
  3. Sends each profile to the AI with your prompts
  4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Your only task: fill in the two sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 outreach.py
"""

import os
import re
import sys
import time

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS     = 1000  # Includes the model's reasoning tokens, not only the email

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_EMAILS_PLACEHOLDER = "<!-- CLIENT_EMAILS -->"
HTML_UPDATED_PLACEHOLDER = "<!-- UPDATED_EMAILS -->"
CLIENTS_FILE            = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <h2>Version 1 &mdash; Original</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS -->
        </div>

        <h2>Version 2 &mdash; Data may be outdated</h2>
        <div class="emails-list">
            <!-- UPDATED_EMAILS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const list = document.querySelector(".emails-list");
        if (list && list.children.length === 0) {
            list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
        }
    </script>
</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.
    Returns the response as a plain string.

    Temperature is intentionally low here (0.4).
    Sales emails need a consistent, professional tone.
    Creativity is less important than reliability.
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
        "reasoning_effort": "low",
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def build_cards(emails: list) -> str:
    """Turn a list of emails into HTML cards."""
    html_emails = []
    for i, email_content in enumerate(emails, start=1):
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">Client {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )

    return "\n\n".join(html_emails)


def generate_html(emails: list, updated: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Generate index.html with both versions of the emails.
    The file is regenerated from scratch on each run.
    """
    html = HTML_TEMPLATE.replace(HTML_EMAILS_PLACEHOLDER, build_cards(emails))
    html = html.replace(HTML_UPDATED_PLACEHOLDER, build_cards(updated))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(emails)} email(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT         Your sales persona and the rules the AI must follow.
#                       Include the "never invent data" constraint here.
#
# USER_PROMPT_TEMPLATE  The request template for each client.
#                       {client_profile} is replaced automatically
#                       with the actual profile text from clients.txt.
#
# Reminder: temperature is 0.4 — consistent and professional.
#           You have 50 free API calls per day.
#           3 clients = 3 API calls. Write your prompts carefully.
# ============================================================

SYSTEM_PROMPT = """
You are a sales representative at a software company.
You write short, personalized outreach emails.

Rules:
- Never invent information about the client or about our product.
- Use only what is explicitly written in the client profile.
- Do not add statistics, features, past conversations, or names.
- If a field is missing or "unknown", do not guess it and do not write the word "unknown".
- Address the contact by their first name. If there is no name, start with "Hello,".
- If the whole profile is unknown, briefly introduce yourself as a software company representative and ask what challenges they face.
- Never mention internal CRM notes, such as competitors they evaluated or missing data.
- The email body must be 5 to 8 lines, with one sentence per line.
- End with one clear call to action.
- Sign off as "Sales Representative".
- Never say what our software does or promise results; ask whether we can help.
- Never claim the client told us anything (no "you mentioned" or "as we discussed").
- Return only the email, with no introduction or explanation.
"""

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile.
This is our first contact: they have never told us anything, so do not write
"you mentioned". Mention a deadline, audit or milestone ONLY if the profile
names one. If it names none, do not refer to any upcoming date or event.
Connect their pain point to their current tools and any deadline.
The Note field is internal: you may use a deadline from it, but never mention
past evaluations, competitors, or that they did not buy.
"""


OUTDATED_DATA_RULE = """
The client data may be outdated: their role, tools or priorities may have changed.
You MUST include exactly one natural sentence that checks this, for example:
"If your role or priorities have changed recently, I'd love to hear what matters to you now."
Describe their situation as your understanding ("As I understand it, ..."), not as a fact.
Do not apologize and do not add a disclaimer.
"""

# Used when the profile is empty: the AI never sees the CRM text.
UNKNOWN_PROMPT = """
Write a short, friendly outreach email to a potential client you know nothing about.
Start with "Hello,". Introduce yourself as a sales representative at a software company,
ask what challenges they face, and invite them to a short call.
Do not mention profiles, records, or missing information.
"""


# ============================================================
# Check the emails before showing them
# ============================================================

def find_problems(email: str, client: str, outdated: bool) -> list:
    """Return the mistakes found in an email (empty list = OK)."""
    if not email:
        return ["empty response"]
    text = email.lower().replace("\u2019", "'")
    profile = client.lower()
    banned = ["you mentioned", "you told", "as we discussed", "competitor",
              "you evaluated", "did not buy", "didn't buy", "crm",
              "unknown", "incomplete"]
    # No date or event unless the profile names one
    if not re.search(r"audit|deadline|milestone|\bq[1-4]\b", profile):
        banned += ["audit", "deadline", "milestone", "upcoming"]
    problems = [f"contains '{word}'" for word in banned if word in text]

    contact = re.search(r"^Contact: (\w+)", client, re.MULTILINE)
    if contact and contact.group(1) != "unknown" and contact.group(1) not in email:
        problems.append("contact name is missing")
    if outdated and "changed" not in text:
        problems.append("no sentence about possible changes")

    lines = [l for l in email.split("\n") if l.strip()]
    body = [l for l in lines if not re.match(
        r"(hi|hello|dear|best|regards|sales representative)\b", l.strip(), re.I)]
    if not 5 <= len(body) <= 8:
        problems.append(f"body has {len(body)} lines instead of 5 to 8")
    return problems


def write_email(system_prompt: str, user_prompt: str, client: str, outdated: bool) -> str:
    """Ask the AI for an email, retrying if it breaks a rule."""
    for attempt in range(1, 4):
        email = call_ai(system_prompt, user_prompt)
        time.sleep(15)  # stay under the free tier's per-minute token limit
        problems = find_problems(email, client, outdated)
        if not problems:
            print("  Check passed.")
            return email
        print(f"  Attempt {attempt} rejected: {', '.join(problems)}")
    print("  [WARNING] This email still has problems. Run the script again.")
    return email or "[Empty response - run again]"


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    # Exercise 03: all clients, two versions (original and outdated-data).
    versions = [SYSTEM_PROMPT, SYSTEM_PROMPT + OUTDATED_DATA_RULE]
    results = []
    for system_prompt in versions:
        emails = []
        for client in clients:
            if "Company: unknown" in client and "Contact: unknown" in client:
                user_prompt = UNKNOWN_PROMPT
            else:
                user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=client)
            outdated = system_prompt != SYSTEM_PROMPT
            emails.append(write_email(system_prompt, user_prompt, client, outdated))
        results.append(emails)

    generate_html(results[0], results[1])

