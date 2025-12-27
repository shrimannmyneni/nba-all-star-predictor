import bs4
from bs4 import BeautifulSoup
import pandas as pd
import requests

def main():
    print("hello world")

    """Scraper portion
    Using BeautifulSoup to scrape data from Basketball reference
    """
    # scraping data from pro basketball ref
    # url = requests.get ("https://www.sports-reference.com/cbb/seasons/2023-school-stats.html")
    try:
        # 1st table to scrape: Advanced Player Stats
        adv_stats_url = requests.get("https://www.basketball-reference.com/leagues/NBA_2026_advanced.html")
        adv_stats_soup = BeautifulSoup(adv_stats_url.text, 'html.parser')
        adv_stats_table = adv_stats_soup.find("div", attrs = {'id':'div_advanced'}).find("table").find("tbody")
        adv_stats_rows = adv_stats_table.find_all("tr")

        for row in adv_stats_rows:
            print(row)
        # df1 = pd.DataFrame(adv_stats_rows)
        # print(df1)

    except (ConnectionError, Exception) as e:
        print(e)





main()