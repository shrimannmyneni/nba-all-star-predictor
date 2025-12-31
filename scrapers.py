
import bs4
from bs4 import BeautifulSoup
import pandas as pd
import requests
import traceback


def scrape_advanced_player_data(year: int) -> pd.DataFrame:
    """Scraper portion for advanced player stats
    Using BeautifulSoup to scrape data from Basketball reference
    """
    # scraping data from pro basketball ref
    # url = requests.get ("https://www.sports-reference.com/cbb/seasons/2023-school-stats.html")
    try:
        # 1st table to scrape: Advanced Player Stats
        adv_stats_url = requests.get(f"https://www.basketball-reference.com/leagues/NBA_{year}_advanced.html")
        adv_stats_soup = BeautifulSoup(adv_stats_url.text, 'html.parser')
        adv_stats_table = adv_stats_soup.find("div", attrs = {'id':'div_advanced'}).find("table").find("tbody")
        adv_stats_rows = adv_stats_table.find_all("tr")
        
        adv_stats_column_names = [
            'Name', 
            'Team',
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
            'VORP',
            'is_all_star']        

        df1 = pd.DataFrame(columns=adv_stats_column_names)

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
            stats.append(columns[0].text) # name
            stats.append(columns[2].text) # team
            stats.append(int(columns[1].text)) # age
            stats.append(columns[3].text) # position
            for i in range(4, 6 + 1): # games, games_started, minutes_played
                stats.append(int(columns[i].text))
            for i in [7, 8, 18, 21, 22, 25, 26]: # _per_, ts_pct, usg_pct, WS, WS/48, BPM, VORP
                stats.append(float(columns[i].text))

            is_all_star = False # check if all star, assign boolean value. column can be dropped for current season's df
            if columns[27].text:
                awards = columns[27].text.split(',')
                for a in awards:
                    if a == 'AS':
                        is_all_star = True
            stats.append(1 if is_all_star else 0) # binary value for ML stage

            if len(stats) == len(adv_stats_column_names): # append to df
                df1.loc[len(df1)] = stats

        return df1

    except (ConnectionError, Exception) as e:
        print(e)
        traceback.print_exc()



def scrape_per_game_player_data(year: int) -> pd.DataFrame:
    """
    Scraper portion for per game player stats
    Using BeautifulSoup to scrape data from Basketball reference
    """
    # 2nd table to scrape: Per Game Player Stats
    pg_url =  requests.get(f"https://www.basketball-reference.com/leagues/NBA_{year}_per_game.html")
    pg_stats_soup = BeautifulSoup(pg_url.text, 'html.parser')
    pg_stats_table = pg_stats_soup.find("div", attrs = {'id':'div_per_game_stats'}).find("table").find("tbody")
    pg_stats_rows = pg_stats_table.find_all("tr")

    per_game_column_names = [ #  Keep track of 'Name/Team', For merging
            'Name',
            'Team',
            'FGA/Game',  # Field goal attempts
            'FG_Pct',  # Field goal %
            'FG3A/Game',  # Three-point attempts
            '3PPct', # Three-point fg %
            'FT_Pct',
            'TRPG',  # Total rebounds per game
            'Assists/Game', # assists per game
            'Steals/Game',
            'Blocks/Game',  
            'Turnovers/Game', 
            'PPG',
            'Conference' # what conference each player is in (E/W) - useful later
        ]
    df2 = pd.DataFrame(columns=per_game_column_names)

    for row in pg_stats_rows:
        columns = row.find_all("td")
        empty_columns = 0 # drop player from data if too many
        for col in columns:
            if not col.text:
                empty_columns += 1
        if empty_columns > 1: # not a relevant player if they dont have these stats
            continue

        stats = []
        stats.append(columns[0].text) # name
        team = columns[2].text
        stats.append(team) # team
        for i in [8, 9, 11, 12, 19, 22, 23, 24, 25, 26, 28]:
            if columns[i].text:
                stats.append(float(columns[i].text))
            else:
                # getting errors with None. Happens due to some players 
                # not having any attempts of a particular type of shot (usually 3's)
                stats.append(0.0)
            
        wcf_teams = {'DAL', 'DEN', 'GSW', 'HOU', 'LAC', 'LAL', 'MEM', 'MIN', 'NOP', 'OKC', 'PHO', 'POR', 'SAC', 'SAS', 'UTA'}
        conference = None
        if team in wcf_teams:
            conference = 'West'
        else:
            conference = 'East'
        
        # need to handle players that are labeled as 2TM
        stats.append(conference)

        if len(stats) == len(per_game_column_names): # append to df
            df2.loc[len(df2)] = stats
    
    return df2



    