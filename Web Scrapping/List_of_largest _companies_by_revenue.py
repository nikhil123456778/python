from bs4 import BeautifulSoup
import requests
import pandas as pd
[
    {
        "type": "command",
        "details": {
            "key": "python.execInTerminal"
        }
    }
]
url = "https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
print(soup)