import requests
from bs4 import BeautifulSoup
from time import sleep

USER_AGENT = "Mozilla/5.0 (compatible; SEO-Content-Detector/1.0; +https://example.com/bot)"

def fetch_and_parse(url: str) -> dict:
    try:
        r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=10)
        if r.status_code != 200:
            return {"error": f"Failed with status {r.status_code}"}

        soup = BeautifulSoup(r.text, "lxml")
        title = soup.title.string.strip() if soup.title else ""
        article = soup.find('article')
        if article:
            body = " ".join([p.get_text() for p in article.find_all('p')])
        else:
            main = soup.find('main')
            if main:
                body = " ".join([p.get_text() for p in main.find_all('p')])
            else:
                body = " ".join([p.get_text() for p in soup.find_all('p')])

        sleep(1)
        return {"title": title, "body_text": body}
    except Exception as e:
        return {"error": str(e)}
