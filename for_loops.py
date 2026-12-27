from requests import get

websites = (
    "google.com",
    "airbnb.com",
    "https://facebook.com",
    "twitter.com",
    "https://apple.com"
)

for website in websites:
    if not website.startswith("https://"):
        website = f"https://{website}"
    print(website)