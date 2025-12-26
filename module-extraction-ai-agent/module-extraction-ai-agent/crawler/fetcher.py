import requests
import time
import random

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ModuleExtractionBot/1.0)"
}

def fetch_html(url, retries=3):
    for attempt in range(retries):
        try:
            time.sleep(random.uniform(1.0, 2.0))  # throttle
            response = requests.get(url, headers=HEADERS, timeout=10)

            if response.status_code == 429:
                wait = 2 ** attempt
                print(f"[WARN] 429 received. Retrying after {wait}s: {url}")
                time.sleep(wait)
                continue

            response.raise_for_status()
            return response.text

        except Exception as e:
            print(f"[ERROR] Failed to fetch {url}: {e}")

    return None
