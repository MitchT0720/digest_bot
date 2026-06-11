# Digest Bot (Python / Automation)

## 📌 Description

A Python automation bot that fetches live weather and top news headlines, renders them into a formatted HTML email using Jinja2, and delivers it to your inbox on a daily schedule.
Built with a clean four-stage architecture — Fetch → Render → Send → Schedule — with timestamped logging, error handling, and secrets management via `.env`.

---

## 🚀 Features

- Live weather data for any city via OpenWeatherMap API
- Top news headlines by topic via NewsAPI
- HTML email with plain text fallback for unsupported clients
- Daily scheduling with the `schedule` library
- Timestamped logging to file and console
- Silent failure recovery — script stays alive if a single run fails
- Secrets managed via `.env` — nothing hardcoded in source code

---

## 🛠 How to Run

1. Clone the repository
2. Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```
4. Create a `.env` file in the project root:
```
WEATHER_API_KEY=your_openweathermap_key
NEWS_API_KEY=your_newsapi_key
GMAIL_SENDER=your_gmail@gmail.com
GMAIL_PASSWORD=your_16_char_app_password
GMAIL_RECIPIENT=recipient@gmail.com
CITY=London
TOPIC=technology
```
5. Run the bot:
```bash
python main.py
```
6. The bot will run daily at 08:00 and send the digest email. Logs are written to `digest.log`.

---

## 📂 Project Structure

```
digest_bot/
│
├── fetchers.py        # API calls and response shaping
├── renderer.py        # Jinja2 HTML template rendering
├── mailer.py          # SMTP email sending
├── main.py            # Scheduler, orchestration, logging
├── config.py          # Environment variable loader
│
├── templates/
│   └── digest.html    # HTML email template
│
├── .env               # Secrets (not committed)
├── .gitignore
└── requirements.txt
```

---

## 🛠 Tech Stack

- Python
- Jinja2
- Requests
- schedule
- python-dotenv
- smtplib (Python standard library)

---

## 🏗 Architecture

The bot is split into four independent stages:

```
[Fetch]  →  [Render]  →  [Send]  →  [Schedule]
fetchers.py  renderer.py  mailer.py   main.py
```

- **Fetchers** — handles all external API calls. Each source is a separate function returning a clean shaped dict. Raw API response never leaks into the rest of the app.
- **Renderer** — receives shaped data, returns a rendered HTML string via Jinja2. Knows nothing about APIs or email.
- **Mailer** — builds a MIMEMultipart email with HTML and plain text fallback, sends via Gmail SMTP.
- **Scheduler** — orchestrates all stages on a daily timer with full logging and try/except so a failed run never kills the process.

This separation means any layer can be swapped independently — for example, switching the news source only requires changing `fetchers.py`.

---

## 📚 What I Learned

- Fetching and shaping data from external REST APIs
- Jinja2 templating for HTML email generation
- Sending HTML email with plain text fallback via smtplib
- MIME email structure (MIMEMultipart, MIMEText)
- Daily task scheduling with the `schedule` library
- Secrets management with python-dotenv
- Timestamped logging to file and console with Python's `logging` module
- Error handling in long-running scripts to prevent silent failures
- Separating concerns across fetch, render, send, and schedule layers
- Gmail App Password authentication for programmatic email sending

---

## 📸 Screenshots

### Email Received
![Email](screenshots/email.png)

### Terminal Log
![Log](screenshots/log.png)
