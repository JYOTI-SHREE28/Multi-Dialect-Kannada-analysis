import requests
from urllib.parse import quote

def fetch_wikipedia_summary(title, lang="kn"):
    """
    Fetches Wikipedia summary for a given title.
    lang: 'kn' for Kannada, 'en' for English
    """
    safe_title = quote(title)
    url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{safe_title}"

    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return {
                "title": data.get("title"),
                "summary": data.get("extract"),
                "url": data.get("content_urls", {}).get("desktop", {}).get("page")
            }
        else:
            return None
    except Exception as e:
        print("Wikipedia fetch error:", e)
        return None


# Test
if __name__ == "__main__":
    result = fetch_wikipedia_summary("Kannada language", lang="en")
    if result:
        print(result["title"])
        print(result["summary"][:300])
