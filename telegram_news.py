import requests
from bs4 import BeautifulSoup
import time
import re
from datetime import datetime

BOT_TOKEN = "AAEHzZI3cOh7v--j7zx3x6ZWilLcBaMZK4w"
CHAT_ID = "807701923"

sent_news = set()
daily_digest = []

# ---------------- SEND MESSAGE ----------------
def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})


# ---------------- AI SUMMARY ----------------
def summarize(text):
    text = re.sub(r"\s+", " ", text).strip()
    words = text.split()

    if len(words) <= 10:
        return text

    return "🧠 " + " ".join(words[:12]) + "..."


# ---------------- CATEGORY + BREAKING ENGINE ----------------
def analyze(text):

    t = text.lower()

    breaking_keywords = [
        "kill", "attack", "war", "explosion", "crash",
        "arrest", "shoot", "dead", "death", "fire", "breaking"
    ]

    sports = ["football", "match", "goal", "arsenal", "chelsea", "league"]
    politics = ["government", "president", "minister", "election", "policy"]
    tech = ["ai", "tech", "bitcoin", "crypto", "google", "microsoft"]
    nigeria = ["nigeria", "lagos", "abuja", "tinubu"]

    if any(w in t for w in breaking_keywords):
        priority = "🚨 BREAKING"
    else:
        priority = "📰"

    if any(w in t for w in sports):
        category = "⚽ SPORTS"
    elif any(w in t for w in politics):
        category = "🏛 POLITICS"
    elif any(w in t for w in tech):
        category = "💻 TECH"
    elif any(w in t.lower() for w in ["nigeria", "nigerian"]):
    category = "🇳🇬 NIGERIA"
    else:
        category = "🌍 WORLD"

    return f"{priority} {category}\n{summarize(text)}"


headers = {"User-Agent": "Mozilla/5.0"}


# ---------------- SCRAPERS ----------------
def get_news(url):
    try:
        r = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")
        return [t.get_text(strip=True) for t in soup.select("h2, h3")]
    except:
        return []


# ---------------- MAIN LOOP ----------------
while True:

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    send_message(f"🕒 NEWS UPDATE\n{now}")

    sources = {
        "🌍 BBC": "https://www.bbc.com/news",
        "🇳🇬 PUNCH": "https://punchng.com/"
    }

    for label, url in sources.items():

        send_message(label)

        for news in get_news(url)[:10]:

            if news not in sent_news and len(news) > 10:

                msg = analyze(news)
                send_message(msg)

                sent_news.add(news)
                daily_digest.append(msg)

    send_message("⏳ Next update in 5 min...")

    # keep memory clean (avoid crash)
    if len(sent_news) > 200:
        sent_news.clear()

    time.sleep(3600)
