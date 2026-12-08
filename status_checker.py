from requests import get

websites = [
    "google.com",
    "http://airbnb.com",
    "x.com",
    "facebook.com",
    "https://apple.com",
    "https://ji2jtijioj.com"
]

results = {}
error_logs = {}

for website in websites:
    try:
        if not website.startswith("https://"):
            if website.startswith("http://"):
                website = website.replace("http://", "https://")
            else:
                website = f"https://{website}"
        response = get(website)
        results[website] = f"{response.status_code} {response.reason}"
    except Exception as e:
        results[website] = f"ERROR: {type(e).__name__}"
        error_logs[website] = f"ERROR REASON: {e}"

print(f"[ RESULTS ] : {results}")
print(f"[ ERROR_LOG ] : {error_logs}")