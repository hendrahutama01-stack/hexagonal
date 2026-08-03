import sys
import uuid
import requests
import time
from playwright.sync_api import sync_playwright

# Usage: python playwright_worker.py <task_id> <url>

API_URL = "http://127.0.0.1:8000/extract"


def extract_and_send(task_id, url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=30000)
        time.sleep(1)
        try:
            body = page.text_content('body')
            if not body:
                body = page.content()
        except Exception:
            body = page.content()
        browser.close()

    payload = {
        'id': str(uuid.uuid4()),
        'task_id': task_id,
        'url': url,
        'text_snippet': (body or '')[:20000],
        'timestamp': None,
    }
    resp = requests.post(API_URL, json=payload)
    print('POST', API_URL, 'status', resp.status_code, resp.text)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Usage: python playwright_worker.py <task_id> <url>')
        sys.exit(1)
    task_id = sys.argv[1]
    url = sys.argv[2]
    extract_and_send(task_id, url)
