"""
run_daily.py
─────────────────────────────────────────────────────────
The ONE script you run every morning.

Usage:
    python run_daily.py

It will:
  1. Scrape Seek + We Work Remotely for new BA/DA jobs
  2. Skip jobs already in your tracker
  3. Generate a tailored cover letter for each new job
  4. Save everything to job_applications.csv
  5. Open the top 5 jobs in your browser for quick review
─────────────────────────────────────────────────────────
"""

import os
import webbrowser
import time

from job_scraper import run_scraper
from cover_letter_generator import generate_cover_letters_batch
from tracker import init_tracker, load_seen_urls, log_jobs, print_summary

# ── SET YOUR API KEY HERE (or set it as an environment variable) ─────────────
# Option A: paste your key directly (not recommended for sharing)
# ANTHROPIC_API_KEY = "sk-ant-..."

# Option B: set it as environment variable (recommended)
# On Mac/Linux: export ANTHROPIC_API_KEY="sk-ant-..."
# On Windows:   set ANTHROPIC_API_KEY=sk-ant-...
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
# ─────────────────────────────────────────────────────────────────────────────

TOP_N_OPEN_IN_BROWSER = 5   # How many jobs to auto-open for review


def main():
    print("=" * 55)
    print("  🤖 Venkatesh's Daily Job Hunt Agent")
    print(f"  {time.strftime('%A, %d %B %Y – %I:%M %p')}")
    print("=" * 55)

    # 1. Load URLs already tracked (avoid duplicates)
    init_tracker()
    seen_urls = load_seen_urls()
    print(f"\n📂 Already tracked {len(seen_urls)} jobs — skipping these.")

    # 2. Scrape new jobs
    new_jobs = run_scraper(seen_urls)

    if not new_jobs:
        print("\n😴 No new jobs found today. Check back tomorrow!")
        print_summary()
        return

    # 3. Generate cover letters (requires API key)
    if ANTHROPIC_API_KEY:
        new_jobs = generate_cover_letters_batch(new_jobs, ANTHROPIC_API_KEY)
    else:
        print("\n⚠️  No ANTHROPIC_API_KEY found — skipping cover letter generation.")
        print("   Set it with: export ANTHROPIC_API_KEY='sk-ant-...'")

    # 4. Log to tracker CSV
    log_jobs(new_jobs)

    # 5. Open top jobs in browser for quick review
    print(f"\n🌐 Opening top {min(TOP_N_OPEN_IN_BROWSER, len(new_jobs))} jobs in your browser...")
    for job in new_jobs[:TOP_N_OPEN_IN_BROWSER]:
        print(f"   → {job['title']} @ {job['company']} ({job['source']})")
        if job.get("url"):
            webbrowser.open(job["url"])
            time.sleep(0.8)

    # 6. Summary
    print_summary()
    print("\n✅ Done! Check job_applications.csv for your full list + cover letters.")
    print("   You can import this CSV into Google Sheets anytime.\n")


if __name__ == "__main__":
    main()
