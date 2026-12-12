import requests
from bs4 import BeautifulSoup

url= "https://en.wikipedia.org/wiki/Comma-separated_values"

headers = {"User-Agent": "Mozilla/5.0 (compatible; StudentProject/1.0)"}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

print(response.status_code)
print(soup.title)

all_tables = soup.find_all("table")
print("Number of tables:", len(all_tables))
table1 = all_tables[0]
print(table1.get_text())
table2 = all_tables[1]
print(table2.get_text())
