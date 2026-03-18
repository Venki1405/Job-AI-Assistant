"""
cover_letter_generator.py
Uses Claude AI to generate a tailored cover letter for each job.
"""

import anthropic
import os

# ── VENKATESH'S PROFILE ──────────────────────────────────────────────────────
CANDIDATE_PROFILE = """
Name: Venkatesh Kevulothu
Location: Melbourne, VIC (open to Perth & Remote roles)
Email: kevulothuvenkatesh@gmail.com
Phone: +61 414 161 405
LinkedIn: linkedin.com/in/Venki-kevulothu

EXPERIENCE:
1. Business Analyst @ Chemwatch (Jan 2025 – Present, Melbourne)
   - Collaborated with Product Owners using Jira to create product roadmaps
   - Coordinated with QA teams, improving development cycles by 20%
   - Gathered stakeholder requirements via in-person and remote meetings, reducing iteration cycle time by 10%
   - Analyzed sprint metrics using Jira and SQL to track progress and remove roadblocks

2. Health Claims Analyst @ Tata Consultancy Services (Jun 2019 – Jan 2022, India)
   - Used Excel for advanced data analysis, improving resolution time by 15%
   - Automated recordkeeping, increasing data retrieval efficiency by 15%
   - Streamlined claims processing, increasing efficiency by 30% and reducing errors by 25%
   - Processed 500+ monthly claims, reducing denial rates by 20%

PROJECT:
- Machine Learning Project (Coles): Customer segmentation using Orange & Tableau, boosting marketing reach by 20%

EDUCATION:
- Master of Business Analytics, Kaplan Business School, Melbourne (Jun 2024)
- BBA, London Management Academy, Hyderabad (Apr 2019)

REAL SKILLS:
- Strong: SQL, Excel, Jira, Data Analysis, Stakeholder Management, Agile/Scrum, Reporting
- Familiar: Tableau, Power BI, Python (basic)
- Soft skills: Problem Solving, Communication, Critical Thinking
"""

COVER_LETTER_PROMPT = """
You are a professional cover letter writer helping Venkatesh Kevulothu apply for jobs in Australia.

Here is Venkatesh's profile:
{profile}

Now write a tailored, genuine cover letter for this job:
Title: {title}
Company: {company}
Location: {location}
Job Description (if available): {description}

Instructions:
- Keep it to 3–4 short paragraphs (under 300 words)
- Sound natural and human, not robotic
- Match his real skills to what the job needs
- Mention Melbourne/Perth/Remote preference naturally if relevant
- Do NOT exaggerate or invent skills he doesn't have
- End with a confident but humble closing
- Do NOT include date or address headers — just start with "Dear Hiring Manager,"
"""
# ─────────────────────────────────────────────────────────────────────────────


def generate_cover_letter(job: dict, api_key: str | None = None) -> str:
    """Generate a tailored cover letter for a single job."""
    key = api_key or os.environ.get("ANTHROPIC_API_KEY", "")
    if not key:
        return "[ERROR] No Anthropic API key found. Set ANTHROPIC_API_KEY environment variable."

    client = anthropic.Anthropic(api_key=key)

    prompt = COVER_LETTER_PROMPT.format(
        profile=CANDIDATE_PROFILE,
        title=job.get("title", "Business Analyst"),
        company=job.get("company", "the company"),
        location=job.get("location", "Australia"),
        description=job.get("description", "Not provided"),
    )

    try:
        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=600,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text.strip()

    except Exception as e:
        return f"[ERROR generating cover letter: {e}]"


def generate_cover_letters_batch(jobs: list[dict], api_key: str | None = None) -> list[dict]:
    """Add cover letters to a list of job dicts."""
    print(f"\n✍️  Generating cover letters for {len(jobs)} jobs...")
    for i, job in enumerate(jobs, 1):
        print(f"   [{i}/{len(jobs)}] {job['title']} @ {job['company']}")
        job["cover_letter"] = generate_cover_letter(job, api_key)
    return jobs


if __name__ == "__main__":
    # Quick test
    test_job = {
        "title": "Business Analyst",
        "company": "Acme Corp",
        "location": "Perth, WA",
        "description": "We are looking for a BA with SQL, Jira, and stakeholder management experience."
    }
    letter = generate_cover_letter(test_job)
    print(letter)
