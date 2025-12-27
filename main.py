import bs4
from bs4 import BeautifulSoup
import pandas as pd
import requests
import traceback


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

        df = pd.DataFrame()
        

        # want to add to the dataframe some data
        for row in adv_stats_rows:
            columns = row.find_all("td")

            empty_columns = 0 # drop player from data if too many
            for col in columns:
                print(col)
                if not col.text:
                    empty_columns += 1

            
            # print(f"Player Name: {columns[0].text} Empty Columns: {empty_columns}")
            if empty_columns > 1:
                continue

            name = columns[0].text
            age = int(columns[1].text)
            team = columns[2].text
            position = columns[3].text
            games = int(columns[4].text)
            games_started = int(columns[5].text)
            minutes_played = int(columns[6].text)
            _per_ = float(columns[7].text) # player efficiency rating
            ts_pct = float(columns[8].text) # true shooting %
            usg_pct = float(columns[18].text) # usage %
            ows = float(columns[19].text) # offensive win shares
            dws = float(columns[20].text) # defensive win shares
            ws = float(columns[21].text) # win shares
            ws_per_48 = float(columns[22].text)
            obpm = float(columns[23].text) # offensive box plus minus
            dbpm = float(columns[24].text) # defensive box plus minus
            bpm =  float(columns[25].text) # box plus minus
            vorp = float(columns[26].text) # value over replacement player

            


            print('\n')
            

    #   for row in teamRows[:20]:
    #         if((row.has_attr("class"))):
    #             x=5
    #         else:
            
    #            columns = row.find_all("td")
    #            name = columns[0].text
    #            wins = int (columns[2].text)
    #            losses = int (columns[3].text)
    #           #SOS = int (columns[6].text)
    #            ptsFor = int (columns[17].text)
    #            ptsAllowed = int (columns[18].text)
    #            blocks = int (columns[34].text)
    #            turnovers = int(columns[35].text)
    #            three_point_pct = float (columns[26].text)
    #            offensive_reb = int(columns[30].text)
               
               
    #            stats = [name, wins, losses, ptsFor, ptsAllowed, blocks, turnovers, three_point_pct, offensive_reb]

    except (ConnectionError, Exception) as e:
        print(e)
        traceback.print_exc()





main()