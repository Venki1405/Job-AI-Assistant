# 🤖 Venkatesh's Daily Job Hunt Agent
### Automatically finds BA/DA jobs on Seek & We Work Remotely, writes cover letters, and tracks applications

---

## 📦 What's in this package

| File | What it does |
|---|---|
| `run_daily.py` | ⭐ The ONE script you run every morning |
| `job_scraper.py` | Scrapes Seek + We Work Remotely |
| `cover_letter_generator.py` | Writes tailored cover letters using Claude AI |
| `tracker.py` | Logs jobs to a CSV file |
| `job_applications.csv` | Your tracker (auto-created on first run) |

---

## 🚀 Setup (one-time, ~10 minutes)

### Step 1 — Install Python
Download from: https://www.python.org/downloads/
✅ During install, check **"Add Python to PATH"**

### Step 2 — Install required libraries
Open **Terminal** (Mac) or **Command Prompt** (Windows) and run:
```
pip install anthropic requests beautifulsoup4 lxml
```

### Step 3 — Get your free Claude API key
1. Go to: https://console.anthropic.com/
2. Sign up (free)
3. Go to **API Keys** → Create a new key
4. Copy the key (starts with `sk-ant-...`)

### Step 4 — Set your API key

**On Mac/Linux** — run this in Terminal:
```
export ANTHROPIC_API_KEY="sk-ant-YOUR-KEY-HERE"
```

**On Windows** — run this in Command Prompt:
```
set ANTHROPIC_API_KEY=sk-ant-YOUR-KEY-HERE
```

> 💡 To make it permanent on Mac, add the export line to your `~/.zshrc` file.

### Step 5 — Put all files in a folder
Create a folder called `job_hunt` on your Desktop and put all 4 `.py` files inside.

---

## 📅 Running it every morning

Open Terminal / Command Prompt, navigate to your folder:
```
cd Desktop/job_hunt
python run_daily.py
```

That's it! It will:
- 🔍 Find new BA/DA jobs on Seek (Perth, Melbourne, Remote) + We Work Remotely
- ✍️ Write a tailored cover letter for each job
- 📋 Save everything to `job_applications.csv`
- 🌐 Open the top 5 jobs in your browser

---

## 📊 Tracking your applications

Open `job_applications.csv` — it has these columns:

| Column | Description |
|---|---|
| date_found | When the job was found |
| source | Seek or WeWorkRemotely |
| title | Job title |
| company | Company name |
| location | Perth / Melbourne / Remote |
| url | Direct link to apply |
| applied | Change to **Yes** after you apply |
| date_applied | Fill in when you applied |
| cover_letter | Your tailored cover letter |
| notes | Any personal notes |

### Import to Google Sheets (optional but recommended)
1. Open Google Sheets → File → Import
2. Upload `job_applications.csv`
3. You can access it from your phone and mark jobs as applied

---

## ⏰ Auto-run every morning (optional)

### Mac — using cron
Run `crontab -e` and add:
```
0 9 * * 1-5 cd ~/Desktop/job_hunt && /usr/bin/python3 run_daily.py >> job_log.txt 2>&1
```
This runs at 9am Monday–Friday automatically.

### Windows — Task Scheduler
1. Open **Task Scheduler** → Create Basic Task
2. Set trigger: Daily at 9:00 AM
3. Action: Start a program → `python` with argument `C:\Users\YourName\Desktop\job_hunt\run_daily.py`

---

## ❓ Troubleshooting

**"ModuleNotFoundError"** → Run `pip install anthropic requests beautifulsoup4 lxml` again

**"No jobs found"** → Seek may have changed its HTML structure. Let me know and I'll update the scraper.

**Cover letters not generating** → Make sure your API key is set correctly (Step 4)

---

## 🙋 Need help?
Just come back to Claude and say *"my job scraper isn't working"* — I'll fix it! 😊

Good luck Venkatesh! 🚀
