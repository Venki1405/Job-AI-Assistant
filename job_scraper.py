"""
job_scraper.py
Scrapes multiple job sources for Business Analyst / Data Analyst jobs.
"""

import requests
from bs4 import BeautifulSoup
import json
import datetime
import time

KEYWORDS = ["business analyst", "data analyst", "analytics", "reporting analyst", "product analyst", "insights analyst"]

def keyword_match(text):
    return any(kw in text.lower() for kw in KEYWORDS)


def scrape_linkedin():
    """Scrape LinkedIn public job listings (no login needed)."""
    jobs = []
    searches = [
        {"keywords": "Business Analyst", "location": "Perth, Western Australia, Australia"},
        {"keywords": "Business Analyst", "location": "Melbourne, Victoria, Australia"},
        {"keywords": "Data Analyst",     "location": "Perth, Western Australia, Australia"},
        {"keywords": "Data Analyst",     "location": "Melbourne, Victoria, Australia"},
        {"keywords": "Business Analyst", "location": "Australia"},
    ]
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
        "Accept-Language": "en-AU,en;q=0.9",
    }
    for search in searches:
        try:
            url = (
                f"https://www.linkedin.com/jobs/search/?keywords={search['keywords'].replace(' ', '%20')}"
                f"&location={search['location'].replace(' ', '%20').replace(',', '%2C')}"
                f"&f_TPR=r86400&sortBy=DD"  # last 24 hours, sorted by date
            )
            resp = requests.get(url, headers=headers, timeout=20)
            soup = BeautifulSoup(resp.text, "html.parser")

            cards = soup.find_all("div", class_=lambda x: x and "job-search-card" in str(x))
            if not cards:
                cards = soup.find_all("li", class_=lambda x: x and "jobs-search" in str(x))

            for card in cards:
                title_el = card.find("h3") or card.find("a", class_=lambda x: x and "job-title" in str(x).lower())
                if not title_el:
                    continue
                title = title_el.get_text(strip=True)
                if not keyword_match(title):
                    continue

                link_el = card.find("a", href=True)
                job_url = link_el["href"].split("?")[0] if link_el else ""

                company_el = card.find("h4") or card.find(class_=lambda x: x and "company" in str(x).lower())
                location_el = card.find(class_=lambda x: x and "location" in str(x).lower())

                jobs.append({
                    "source":     "LinkedIn",
                    "title":      title,
                    "company":    company_el.get_text(strip=True) if company_el else "N/A",
                    "location":   location_el.get_text(strip=True) if location_el else search["location"],
                    "listed":     str(datetime.date.today()),
                    "url":        job_url,
                    "applied":    "No",
                    "notes":      "",
                    "scraped_at": str(datetime.date.today()),
                })

            print(f"     LinkedIn: '{search['keywords']}' in '{search['location']}' → {len(jobs)} jobs so far")
            time.sleep(3)  # be polite

        except Exception as e:
            print(f"  [LinkedIn] Error: {e}")

    return jobs


def scrape_jobicy():
    """Free remote jobs API."""
    jobs = []
    urls = [
        "https://jobicy.com/api/v2/remote-jobs?count=50&tag=business-analyst",
        "https://jobicy.com/api/v2/remote-jobs?count=50&tag=data-analyst",
        "https://jobicy.com/api/v2/remote-jobs?count=50&tag=analytics",
    ]
    for url in urls:
        try:
            resp = requests.get(url, timeout=15)
            data = resp.json()
            for job in data.get("jobs", []):
                title = job.get("jobTitle", "")
                if not keyword_match(title):
                    continue
                jobs.append({
                    "source":     "Jobicy (Remote)",
                    "title":      title,
                    "company":    job.get("companyName", "N/A"),
                    "location":   "Remote",
                    "listed":     job.get("pubDate", str(datetime.date.today()))[:10],
                    "url":        job.get("url", ""),
                    "applied":    "No",
                    "notes":      "",
                    "scraped_at": str(datetime.date.today()),
                })
            time.sleep(1)
        except Exception as e:
            print(f"  [Jobicy] Error: {e}")
    return jobs


def scrape_remotive():
    """Free remote jobs API."""
    jobs = []
    for cat in ["business", "data"]:
        try:
            resp = requests.get(f"https://remotive.com/api/remote-jobs?category={cat}&limit=50", timeout=15)
            data = resp.json()
            for job in data.get("jobs", []):
                title = job.get("title", "")
                if not keyword_match(title):
                    continue
                jobs.append({
                    "source":     "Remotive (Remote)",
                    "title":      title,
                    "company":    job.get("company_name", "N/A"),
                    "location":   "Remote",
                    "listed":     job.get("publication_date", str(datetime.date.today()))[:10],
                    "url":        job.get("url", ""),
                    "applied":    "No",
                    "notes":      "",
                    "scraped_at": str(datetime.date.today()),
                })
            time.sleep(1)
        except Exception as e:
            print(f"  [Remotive] Error: {e}")
    return jobs


def scrape_weworkremotely():
    """We Work Remotely RSS feed."""
    jobs = []
    feeds = [
        "https://weworkremotely.com/categories/remote-management-and-finance-jobs.rss",
        "https://weworkremotely.com/categories/remote-data-science-jobs.rss",
        "https://weworkremotely.com/categories/remote-other-jobs.rss",
    ]
    for feed_url in feeds:
        try:
            resp = requests.get(feed_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
            soup = BeautifulSoup(resp.text, "xml")
            for item in soup.find_all("item"):
                title = item.find("title").get_text(strip=True) if item.find("title") else ""
                if not keyword_match(title):
                    continue
                company_tag = item.find("company") or item.find("author")
                pub_date = item.find("pubDate")
                link = item.find("link")
                jobs.append({
                    "source":    "WeWorkRemotely",
                    "title":     title,
                    "company":   company_tag.get_text(strip=True) if company_tag else "N/A",
                    "location":  "Remote",
                    "listed":    pub_date.get_text(strip=True)[:16] if pub_date else str(datetime.date.today()),
                    "url":       link.get_text(strip=True) if link else "",
                    "applied":   "No",
                    "notes":     "",
                    "scraped_at": str(datetime.date.today()),
                })
            time.sleep(1)
        except Exception as e:
            print(f"  [WWR] Error: {e}")
    return jobs


def deduplicate(jobs, seen_urls):
    new_jobs = []
    for job in jobs:
        if job["url"] and job["url"] not in seen_urls:
            seen_urls.add(job["url"])
            new_jobs.append(job)
    return new_jobs


def run_scraper(seen_urls=None):
    if seen_urls is None:
        seen_urls = set()
    all_jobs = []

    print("\n🔍 Scraping LinkedIn (Perth, Melbourne, Remote)...")
    li = scrape_linkedin()
    print(f"   Found {len(li)} LinkedIn jobs")
    all_jobs.extend(li)

    print("\n🔍 Scraping Jobicy (Remote)...")
    j = scrape_jobicy()
    print(f"   Found {len(j)} jobs")
    all_jobs.extend(j)

    print("\n🔍 Scraping Remotive (Remote)...")
    r = scrape_remotive()
    print(f"   Found {len(r)} jobs")
    all_jobs.extend(r)

    print("\n🔍 Scraping We Work Remotely...")
    w = scrape_weworkremotely()
    print(f"   Found {len(w)} jobs")
    all_jobs.extend(w)

    new_jobs = deduplicate(all_jobs, seen_urls)
    print(f"\n✅ {len(new_jobs)} new unique jobs found today")
    return new_jobs


if __name__ == "__main__":
    jobs = run_scraper()
    print(json.dumps(jobs[:3], indent=2))
