import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://www.ibps.in/crp-specialist-officers-xiii/"

# disable SSL verification temporarily
response = requests.get(URL, verify=False)
soup = BeautifulSoup(response.text, "html.parser")

jobs = []
for item in soup.find_all("a", href=True):
    text = item.get_text(strip=True)
    href = item["href"]

    if "CRP" in text or "Recruitment" in text or "Notification" in text:
        job = {
            "Job Title": text,
            "Location": "India",
            "Post/Publish Date": "N/A",
            "Detail Link": href if href.startswith("http") else f"https://www.ibps.in/{href.lstrip('/')}"
        }
        jobs.append(job)

df = pd.DataFrame(jobs)
df.to_csv("ibps_jobs.csv", index=False, encoding="utf-8-sig")

print(f"Scraped {len(df)} jobs and saved to ibps_jobs.csv")
