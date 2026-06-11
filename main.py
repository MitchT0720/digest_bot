import schedule
import time
import logging
from fetchers import fetch_weather, fetch_news
from renderer import render_digest
from mailer import send_email
from config import WEATHER_API_KEY, NEWS_API_KEY, SENDER, PASSWORD, RECIPIENT, CITY, TOPIC

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("digest.log"),
        logging.StreamHandler()
    ]
)

def run_digest():
    try:
        logging.info("Starting digest...")

        weather = fetch_weather(api_key=WEATHER_API_KEY, city=CITY)
        logging.info(f"Weather fetched for {weather['city']}")

        news = fetch_news(api_key=NEWS_API_KEY, topic=TOPIC)
        logging.info(f"Fetched {len(news)} articles")

        html = render_digest(weather=weather, news=news, topic=TOPIC)
        logging.info("Template rendered")

        send_email(
            sender=SENDER,
            password=PASSWORD,
            recipient=RECIPIENT,
            subject=f"Morning Digest — {weather['city']}",
            html=html
        )

        logging.info("Digest sent successfully")

    except Exception as e:
        logging.error(f"Digest failed: {e}")

schedule.every().day.at("08:00").do(run_digest)

print("Scheduler running. Waiting for 08:00...")

while True:
    schedule.run_pending()
    time.sleep(60)