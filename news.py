import requests
from bs4 import BeautifulSoup
import time

headers = {
    "User-Agent": "Mozilla/5.0"
}

while True:

    # ========== BBC NEWS ==========
    bbc_url = "https://www.bbc.com/news"
    response = requests.get(bbc_url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    bbc_headlines = soup.find_all("h2")

    print("\n🌍 BBC NEWS\n")

    bbc_file = open("bbc_news.txt", "a", encoding="utf-8")

    count = 1
    for h in bbc_headlines:
        text = h.get_text(strip=True)

        if len(text) > 30:
            line = f"{count}. {text}"
            print(line)
            bbc_file.write(line + "\n")
            count += 1

        if count > 10:
            break

    bbc_file.write("\n--- UPDATE ---\n\n")
    bbc_file.close()


    # ========== NIGERIA NEWS ==========
    punch_url = "https://punchng.com/"
    response = requests.get(punch_url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    ng_headlines = soup.find_all("h2")

    print("\n🇳🇬 NIGERIA NEWS\n")

    ng_file = open("nigeria_news.txt", "a", encoding="utf-8")

    count = 1
    for h in ng_headlines:
        text = h.get_text(strip=True)

        if len(text) > 20:
            line = f"{count}. {text}"
            print(line)
            ng_file.write(line + "\n")
            count += 1

        if count > 10:
            break

    ng_file.write("\n--- UPDATE ---\n\n")
    ng_file.close()


    print("\n🔄 Updating again in 60 seconds...\n")
    time.sleep(60)
