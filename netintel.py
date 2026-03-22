import requests

def ip_lookup(ip):
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}").json()
        return r
    except:
        return {"error": "failed"}
