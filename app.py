from flask import Flask, render_template_string
import requests
from bs4 import BeautifulSoup
import re

app = Flask(__name__)

# ---------------- AI SUMMARY ----------------
def summarize(text):
    text = re.sub(r"\s+", " ", text).strip()
    words = text.split()
    return "🧠 " + " ".join(words[:12]) + "..." if len(words) > 12 else text

# ---------------- CATEGORY ENGINE ----------------
def categorize(text):
    t = text.lower()

    if any(w in t for w in ["kill", "attack", "war", "explosion", "breaking", "death"]):
        return "🚨 BREAKING"
    if any(w in t for w in ["football", "match", "goal", "arsenal"]):
        return "⚽ SPORTS"
    if any(w in t for w in ["government", "president", "election"]):
        return "🏛 POLITICS"
    if "nigeria" in t:
        return "🇳🇬 NIGERIA"
    return "🌍 WORLD"

# ---------------- SCRAPER ----------------
def get_news(url):
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")
        return [t.get_text(strip=True) for t in soup.select("h2, h3")][:10]
    except:
        return []

# ---------------- WEB PAGE ----------------
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>My News Platform</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: Arial; background:#111; color:#fff; padding:20px; }
        h1 { color:#00ffcc; }
        .card { background:#222; padding:10px; margin:10px 0; border-radius:10px; }
        .tag { color:#00ffcc; font-size:12px; }
    </style>
</head>
<body>
    <h1>🌍 Live News Platform</h1>

    <h2>🌍 BBC NEWS</h2>
    {% for n in bbc %}
        <div class="card">
            <div class="tag">{{ n.cat }}</div>
            {{ n.text }}
        </div>
    {% endfor %}

    <h2>🇳🇬 NIGERIA NEWS</h2>
    {% for n in ng %}
        <div class="card">
            <div class="tag">{{ n.cat }}</div>
            {{ n.text }}
        </div>
    {% endfor %}

</body>
</html>
"""

@app.route("/")
def home():

    bbc_raw = get_news("https://www.bbc.com/news")
    ng_raw = get_news("https://punchng.com/")

    bbc = []
    ng = []

    for i in bbc_raw:
        if len(i) > 10:
            bbc.append({"text": summarize(i), "cat": categorize(i)})

    for i in ng_raw:
        if len(i) > 10:
            ng.append({"text": summarize(i), "cat": categorize(i)})

    return render_template_string(HTML, bbc=bbc, ng=ng)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
