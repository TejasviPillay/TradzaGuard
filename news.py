import xml.etree.ElementTree as ET

import requests
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

FEED = "https://news.google.com/rss/search"

HYPE = [
    "guaranteed profit", "guaranteed returns", "100x", "1000x",
    "to the moon", "can't lose", "risk free", "risk-free", "get rich",
]


def get_headlines(coin_name, limit=10):
    params = {"q": f"{coin_name} crypto", "hl": "en-IN", "gl": "IN", "ceid": "IN:en"}
    response = requests.get(FEED, params=params, timeout=20)
    response.raise_for_status()
    root = ET.fromstring(response.content)
    return [item.findtext("title", "") for item in root.findall(".//item")[:limit]]


def analyse_news(coin_name):
    """Return mood and hype flag. None means unknown."""
    headlines = get_headlines(coin_name)
    if not headlines:
        return {"mood": None, "hype_words": None, "headlines": []}

    analyzer = SentimentIntensityAnalyzer()
    average = sum(analyzer.polarity_scores(h)["compound"] for h in headlines) / len(headlines)
    mood = "positive" if average >= 0.05 else "negative" if average <= -0.05 else "neutral"

    text = " ".join(headlines).lower()
    return {
        "mood": mood,
        "hype_words": any(phrase in text for phrase in HYPE),
        "headlines": headlines,
    }


if __name__ == "__main__":
    result = analyse_news(input("Coin name: ").strip())
    print("Mood:", result["mood"] or "unknown")
    print("Hype words:", result["hype_words"])
    for headline in result["headlines"][:5]:
        print("-", headline)
