"""
tracker.py
Logs all scraped jobs + cover letters to a CSV file.
This CSV can be imported into Google Sheets for easy tracking.
"""

import csv
import os
import datetime

TRACKER_FILE = "job_applications.csv"

COLUMNS = [
    "date_found",
    "source",
    "title",
    "company",
    "location",
    "url",
    "applied",
    "date_applied",
    "cover_letter",
    "notes",
]


def init_tracker():
    """Create the CSV with headers if it doesn't exist."""
    if not os.path.exists(TRACKER_FILE):
        with open(TRACKER_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=COLUMNS)
            writer.writeheader()
        print(f"📋 Created tracker: {TRACKER_FILE}")


def load_seen_urls() -> set:
    """Return all URLs already in the tracker (to skip duplicates)."""
    seen = set()
    if not os.path.exists(TRACKER_FILE):
        return seen
    with open(TRACKER_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            seen.add(row.get("url", ""))
    return seen


def log_jobs(jobs: list[dict]):
    """Append new jobs to the CSV tracker."""
    if not jobs:
        print("No new jobs to log.")
        return

    init_tracker()
    today = str(datetime.date.today())

    with open(TRACKER_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        for job in jobs:
            writer.writerow({
                "date_found":   today,
                "source":       job.get("source", ""),
                "title":        job.get("title", ""),
                "company":      job.get("company", ""),
                "location":     job.get("location", ""),
                "url":          job.get("url", ""),
                "applied":      "No",
                "date_applied": "",
                "cover_letter": job.get("cover_letter", ""),
                "notes":        job.get("notes", ""),
            })

    print(f"✅ Logged {len(jobs)} jobs to {TRACKER_FILE}")


def print_summary():
    """Print a quick summary of the tracker."""
    if not os.path.exists(TRACKER_FILE):
        print("No tracker file found yet.")
        return

    total = applied = 0
    with open(TRACKER_FILE, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            total += 1
            if row.get("applied", "").lower() == "yes":
                applied += 1

    print(f"\n📊 Tracker Summary")
    print(f"   Total jobs logged : {total}")
    print(f"   Applied           : {applied}")
    print(f"   Pending review    : {total - applied}")


if __name__ == "__main__":
    print_summary()
