from requests import get
from requests.exceptions import RequestException
from tqdm import tqdm
from pathlib import Path

# websites.txt 파일 받아서 리스트로 변환(공백 줄은 삭제)
current_dir = Path(__file__).resolve().parent
websites_txt = current_dir.parent / "PRIVATE" / "StatusChecker" / "websites.txt"
results_txt= current_dir.parent / "PRIVATE" / "StatusChecker" / "results.txt"

with open(websites_txt, "r", encoding="utf-8") as websites_file:
    websites = websites_file.read().splitlines()
    
    # websites 리스트의 공백 줄 검사
    for website in websites:
        if website == "":
            websites.remove(website)

results = {}

# 변환된 리스트의 각 주소에 대해 status code 확인 및 결과 딕셔너리 작성
for website in tqdm(websites, desc="Processing... ", postfix=" | Wait...", unit="site", leave=True, colour="cyan"):
    try:
        response = get(website, timeout=10)
        results[website] = f"{website} : {response.status_code} {response.reason}"    
    except RequestException as error:
        results[website] = f"{website} : ERROR / {error.__class__.__name__}"

# 결과 딕셔너리를 파일로 옮기는 과정
with open(results_txt, "w", encoding="utf-8") as results_file:
    for result in results.values():
        results_file.write(f"{result}\n")

    
