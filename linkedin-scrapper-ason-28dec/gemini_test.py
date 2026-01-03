from google import genai
import requests

# ---- LinkedIn authentication cookie ----
cookies = {
    "li_at": "AQEDAWLcuigC6uhsAAABm2BJZ8sAAAGbhFXry1YAg0S-ahuqpneD_Ioj2zk-82J41WRIax-HL9cFY5OEymh81rerByiWdcnLLPfZuRZ0YJ-5Bb1yntbIesLgT3-KSlxqZTuZYQoON2DgGgueA8MnhbgI"
}
# ----------------------------------------

# Gemini client (you already have this part)
client = genai.Client(api_key="AIzaSyAA1rCN0FCl37Aet57yGkqvfieIYD--l7Q")

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="API key works"
)

print(response.text)

# Example of using LinkedIn cookie later in your analyzer:
# res = requests.get("linkedin-profile-or-job-url", cookies=cookies)
