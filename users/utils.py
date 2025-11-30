import os

import requests

TOKEN = os.getenv("TOKEN")

URL = f'https://api.telegram.org/bot{TOKEN}/sendMessage'

CHAT_ID = os.getenv("CHAT_ID")

def send_telegram(message):
    payload = {
        'chat_id': CHAT_ID,
        'text': message
    }
    r = requests.post(URL, data=payload)
    print(r.status_code , r.text)