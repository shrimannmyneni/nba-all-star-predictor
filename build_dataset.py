
from scrapers import scrape_per_game_player_data, scrape_advanced_player_data
import pandas as pd
import traceback

def create_historical_data_df(start_year: int, end_year: int) -> None:
    """
    Gets player data, 
    Writes Pandas df to disk with relevant data in yr range, all star binary labels
    """
    historical_player_data = [] # list to hold data from the past 10 seasons not including this one
    for year in range(start_year, end_year + 1): # inclusive
        print(f"Scraping player data from the {year-1}-{year} season ...")
        df1 = scrape_advanced_player_data(year)
        df2 = scrape_per_game_player_data(year)
        df_merged = pd.merge(df1, df2, on=['Name', 'Team'])
        df_merged['Year'] = year
        historical_player_data.append(df_merged)       
        
    historical_player_data = pd.concat(historical_player_data, axis=0, ignore_index=True) # turn list into historical data df
    print(f"Merging player data from the past 10 seasons before the {end_year}-{end_year + 1} season into one file...")

    
    file_path_csv = 'scraped_data/prev_seasons_player_data.csv'
    historical_player_data.to_csv(file_path_csv, index=False)


def create_current_season_df(curr_year: int) -> None:
    """
    Getting current season player data (2025/26)
    Drop all star column assignment as we want to predict it!
    Writes Pandas df to disk
    """
    print(f"Scraping player data from the {curr_year-1}-{curr_year} season ...")
    df1 = scrape_advanced_player_data(curr_year)
    df2 = scrape_per_game_player_data(curr_year)
    curr_season_df = pd.merge(df1, df2, on=['Name', 'Team'])
    curr_season_df['Year'] = curr_year
    del curr_season_df['is_all_star'] # want to predict on current year

    file_path_csv = 'scraped_data/curr_season_player_data.csv'
    curr_season_df.to_csv(file_path_csv, index=False)

def build_dataset(curr_year: int) -> None:
    """
    Scrapes Basketball Reference, filters data,
    writes historical season data (w/ binary All-Star labels)
    and cleaned current season data to disk
    """
    try: 
        create_current_season_df(curr_year=curr_year) # current season
        prev_seasons_start_year, prev_seasons_end_year = curr_year - 10, curr_year - 1 # calculate range of years of prev seasons
        create_historical_data_df(start_year=prev_seasons_start_year, end_year=prev_seasons_end_year)
        print("Successfully created datasets, saved in scraped_data/.")
    
    except Exception as e:
        print("There was an error creating one of the datasets, printing traceback.")
        traceback.print_exc()



build_dataset(2026)
    