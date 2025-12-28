from scrapers import scrape_advanced_player_data, scrape_per_game_player_data
import traceback
import pandas as pd


def tests():
    """Tests on the data. Copy of main to modify and run"""
    try:

        """
        Getting historical player data from the 2015/16 season to the 2024/25
        Getting df's for each year, then creating a large one
        """
        # test with one
        df1 = scrape_advanced_player_data(2025)
        df2 = scrape_per_game_player_data(2025)
        df_merged = pd.merge(df1, df2, on=['Name', 'Team'])
        print(df_merged)

        historical_player_data = [] # list to hold data from the past 10 seasons not including this one
        for year in range(2016, 2025 + 1): # 2015/16 to 2024/25, inclusive
            df1 = scrape_advanced_player_data(year)
            df2 = scrape_per_game_player_data(year)
            df_merged = pd.merge(df1, df2, on=['Name', 'Team'])
            df_merged['Year'] = year
            historical_player_data.append(df_merged)
            # debug
            print(df_merged)
            print(f"Columns where merged data frame from {year} has na values: {df_merged.isna().any()}")            
        
        historical_player_data = pd.concat(historical_player_data, axis=0, ignore_index=True) # turn list into historical data df

        print("James Harden's records")
        beard_data = historical_player_data[(historical_player_data['Name'] == "James Harden")]
        print(beard_data)


        print(historical_player_data)

    except (ConnectionError, Exception) as e:
        print(e)
        traceback.print_exc()


tests()