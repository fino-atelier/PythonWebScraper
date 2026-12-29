# README
# 2026년 12월 29일 기준으로, 이 코드는 실제 requests 사용 시 
# RemoteOK 측에서 placeholder만 들어간 html을 return하기 때문에 동작하지 않을 것입니다.
# Playwright 학습 후 업데이트 해보도록 하겠습니다.

import requests
from bs4 import BeautifulSoup

keywords = ["flutter", "python", "golang"]

# keyword argument를 받아 requests 모듈로 요청을 보내고, 그 결과의 content를 return합니다.
class GetResponse:
    def __init__(self, keyword):
        self.url = f"https://remoteok.com/remote-{keyword}-jobs"
        self.response = requests.get(self.url, headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36"
        })

    def return_content(self):
        return self.response.content

# 각 keyword별로 soup을 만들어 웹 크롤링 작업을 진행합니다. (Title/Company/Position/Region/Url)
class Soup:
    def __init__(self, keyword):
        self.results = []
        self.content = GetResponse(keyword).return_content()
        self.soup = BeautifulSoup(
            self.content,
            "html.parser"
        )
        self.jobs = self.soup.find_all("tr", class_="job")
        for job in self.jobs:
            self.positions = [h3.get_text(strip=True) for h3 in job.find("td", class_="tags").find_all("h3")]
            job = job.find("td", class_="company_and_position")
            self.title = job.find("a", class_="preventLink")
            self.url = f"https://remoteok.com{self.title["href"]}"
            self.title = self.title.find("h2", itemprop="title").get_text(strip=True)
            self.company = job.find("span", class_="companyLink").get_text(strip=True)
            self.region = job.find("div", class_="location").text

            self.result = {
                "title": self.title,
                "company": self.company,
                "positions": self.positions,
                "region": self.region,
                "url": self.url
            }
            self.results.append(self.result)

    def return_results(self):
        return self.results

# 시작 지점
for keyword in keywords:
    print(Soup(keyword).return_results())