import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

headlines = soup.find_all("h2")

print("\n🔥 BBC Latest News:\n")

count = 1

for headline in headlines:
    text = headline.get_text(strip=True)

    if len(text) > 30:
        print(f"{count}. {text}")
        count += 1

    if count > 10:
        break
