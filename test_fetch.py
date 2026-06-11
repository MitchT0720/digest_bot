from fetchers import fetch_weather, fetch_news
from renderer import render_digest
from mailer import send_email

weather = fetch_weather(api_key="1a75a8b9a828a0b3aee30c5448245423", city="London")
news = fetch_news(api_key="69221498b96c48c784c74656532257c8", topic="technology")

print(weather)
print("---")
for article in news:
    print(article["title"])

html = render_digest(weather=weather, news=news, topic="technology")

with open("preview.html", "w", encoding="utf-8") as f:
    f.write(html)

print("preview.html created")

send_email(
    sender="tanakamichitake@gmail.com",
    password="hnfq viph bvqz mjnx",
    recipient="tanakamichitake@gmail.com",
    subject="Morning Digest Test",
    html=html
)