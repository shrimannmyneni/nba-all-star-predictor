import bs4
from bs4 import BeautifulSoup
import pandas as pd
import requests
import traceback


def main():
    print("hello world")

    """Scraper portion for advanced player stats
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
        
        adv_stats_column_names = [
            'Name/Team', # combine name and team - unique record for players switching teams
            'Age',
            'Position',
            'Games',
            'Games_Started',
            'Minutes_Played',
            'PER',
            'TS_Pct',
            'USG_Pct',
            'WS',
            'WS_Per_48',
            'BPM',
            'VORP']        

        df = pd.DataFrame(columns=adv_stats_column_names)
        print(df.columns)
        

        # want to add to the dataframe some data
        for row in adv_stats_rows:
            columns = row.find_all("td")
            empty_columns = 0 # drop player from data if too many
            for col in columns:
                if not col.text:
                    empty_columns += 1
            # print(f"Player Name: {columns[0].text} Empty Columns: {empty_columns}")
            if empty_columns > 1:
                continue
            
            # get relevant stats
            stats = [] # stats to add to df for the player
            stats.append(f"{columns[0].text}_{columns[2].text}") # name/team attributes
            stats.append(int(columns[1].text)) # age
            stats.append(columns[3].text) # position
            for i in range(4, 6 + 1): # games, games_started, minutes_played
                stats.append(int(columns[i].text))
            for i in [7, 8, 18, 21, 22, 25, 26]: # _per_, ts_pct, usg_pct, WS, WS/48, BPM, VORP
                stats.append(float(columns[i].text))

            print(stats)
            if len(stats) == len(adv_stats_column_names): # append to df
                df.loc[len(df)] = stats
        
        print(df)


        """
        Scraper portion for per game player stats
        
        """

        per_game_columns = [
            'Name',  # For merging
            'PTS',  # Points per game - MOST CRITICAL
            'TRB',  # Total rebounds per game
            'AST',  # Assists per game
            'FG_Pct',  # Field goal %
            'FG3_Pct', # Three-point %
            'FT_Pct',  # Free throw %
            'STL',  # Steals
            'BLK',  # Blocks
            'TOV',  # Turnovers
            'FGA',  # Field goal attempts (volume indicator)
            'FG3A'  # Three-point attempts (modern game emphasis)
        ]






            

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