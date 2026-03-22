import requests, hashlib

API_KEY = "YOUR_API_KEY_HERE"

def check_file_hash(path):
    try:
        with open(path, "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()

        url = f"https://www.virustotal.com/api/v3/files/{h}"
        headers = {"x-apikey": API_KEY}

        r = requests.get(url, headers=headers)

        if r.status_code == 200:
            data = r.json()
            if data["data"]["attributes"]["last_analysis_stats"]["malicious"] > 0:
                return "MALICIOUS (Online)"
            return "CLEAN (Online)"

        return "UNKNOWN"

    except:
        return "ERROR"
