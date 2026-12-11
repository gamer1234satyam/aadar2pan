import requests
import random
import re
import json
import os

def random_contact():
    return "9" + "".join(str(random.randint(0, 9)) for _ in range(9))

import tempfile

def save_full_pan(data):
    file = os.path.join(tempfile.gettempdir(), "pan.json")

    # Agar file exist hai to append karo
    if os.path.exists(file):
        try:
            with open(file, "r", encoding="utf-8") as f:
                old = json.load(f)
        except:
            old = []
    else:
        old = []

    old.append(data)

    with open(file, "w", encoding="utf-8") as f:
        json.dump(old, f, indent=4)

def fetch_pan(aadhaar):
    contact = random_contact()

    url = "https://panfindservice.com/search_pan.php"

    headers = {
        "User-Agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36",
        "Accept": "*/*",
        "Referer": "https://panfindservice.com/search_pan.php"
    }

    params = {
        "aadhaar_number": aadhaar,
        "contact_number": contact
    }

    res = requests.get(url, headers=headers, params=params, timeout=30)
    html = res.text

    # Extract Half PAN
    half_pan = None
    half_match = re.search(r'Half PAN.*?([A-Z0-9\*]{10})', html, re.I | re.S)
    if half_match:
        half_pan = half_match.group(1)

    # Extract Full PAN
    full_pan = None
    full_match = re.search(r'Full PAN Number.*?([A-Z]{5}[0-9]{4}[A-Z])', html, re.I | re.S)
    if full_match:
        full_pan = full_match.group(1)

    # Agar full PAN mila → save
    if full_pan:
        save_full_pan({
            "aadhaar_number": aadhaar,
            "full_pan": full_pan
        })

    return {
        "aadhaar_number": aadhaar,
        "half_pan": half_pan,
        "full_pan": full_pan
    }

if __name__ == "__main__":
    aadhaar = input("Enter Aadhaar Number: ").strip()

    result = fetch_pan(aadhaar)

    print("\nResult JSON:")
    print(json.dumps(result, indent=4))