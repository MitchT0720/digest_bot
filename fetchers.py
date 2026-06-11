import requests

def fetch_weather(api_key: str, city: str) -> dict:
    url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    return {
        "city": data["name"],
        "temp": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "description": data["weather"][0]["description"],
        "humidity": data["main"]["humidity"],
    }

def fetch_news(api_key: str, topic: str = "technology", count: int = 5) -> list[dict]:
    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "q": topic,
        "apiKey": api_key,
        "pageSize": count,
        "language": "en"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    articles = data["articles"]

    return [
        {
            "title": article["title"],
            "source": article["source"]["name"],
            "url": article["url"],
            "description": article["description"],
        }
        for article in articles
    ]