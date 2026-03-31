import time
import hmac
import hashlib
import requests
import os
from urllib.parse import urlencode
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
SECRET_KEY = os.getenv("BINANCE_API_SECRET")
BASE_URL = os.getenv("BINANCE_BASE_URL")


# 🔐 Create signature (VERY IMPORTANT)
def sign(params):
    query_string = urlencode(params)
    signature = hmac.new(
        SECRET_KEY.encode(),
        query_string.encode(),
        hashlib.sha256
    ).hexdigest()
    return signature


# 🌐 Send request to Binance API
def send_request(method, endpoint, params={}):
    params['timestamp'] = int(time.time() * 1000)

    # Add signature
    params['signature'] = sign(params)

    headers = {
        "X-MBX-APIKEY": API_KEY
    }

    url = BASE_URL + endpoint

    if method == "POST":
        response = requests.post(url, headers=headers, params=params)
    else:
        response = requests.get(url, headers=headers, params=params)

    return response.json()