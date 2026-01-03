import requests

cookies = {
    "li_at": "AQEDAWLcuigC6uhsAAABm2BJZ8sAAAGbhFXry1YAg0S-ahuqpneD_Ioj2zk-82J41WRIax-HL9cFY5OEymh81rerByiWdcnLLPfZuRZ0YJ-5Bb1yntbIesLgT3-KSlxqZTuZYQoON2DgGgueA8MnhbgI"
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "text/html",
    "Connection": "keep-alive"
}

# Try a less-protected page instead of /feed/
response = requests.get("https://www.linkedin.com/", cookies=cookies, headers=headers)

print("Status Code:", response.status_code)
print("LinkedIn access works!" if response.status_code == 200 else "Access failed")
