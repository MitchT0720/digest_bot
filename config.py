import os
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
SENDER = os.getenv("GMAIL_SENDER")
PASSWORD = os.getenv("GMAIL_PASSWORD")
RECIPIENT = os.getenv("GMAIL_RECIPIENT")
CITY = os.getenv("CITY", "London")
TOPIC = os.getenv("TOPIC", "technology")