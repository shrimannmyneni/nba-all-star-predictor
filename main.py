from scrapers import scrape_advanced_player_data, scrape_per_game_player_data
import traceback
import pandas as pd


def main():
    """Merger between the two dataframes"""
    try:

        """
        Getting historical player data from the 2015/16 season to the 2024/25
        Getting df's for each year, then creating a large one
        """
        historical_player_data = [] # list to hold data from the past 10 seasons not including this one
        for year in range(2016, 2025 + 1): # 2015/16 to 2024/25, inclusive
            df1 = scrape_advanced_player_data(year)
            df2 = scrape_per_game_player_data(year)
            df_merged = pd.merge(df1, df2, on=['Name', 'Team'])
            df_merged['Year'] = year
            historical_player_data.append(df_merged)       
        
        historical_player_data = pd.concat(historical_player_data, axis=0, ignore_index=True) # turn list into historical data df


        """
        Getting current season player data - 2025/26
        Drop all star column assignment as we want to predict it!
        """
        curr_year = 2026 # references 25-26 season on website to scrape
        df1 = scrape_advanced_player_data(curr_year)
        df2 = scrape_per_game_player_data(curr_year)
        curr_season_df = pd.merge(df1, df2, on=['Name', 'Team'])
        curr_season_df['Year'] = curr_year
        del curr_season_df['is_all_star'] # want to predict on current year
        # print(curr_season_df)

    except (ConnectionError, Exception) as e:
        print(e)
        traceback.print_exc()


main()