from scrapers import scrape_advanced_player_data, scrape_per_game_player_data
import traceback
import pandas as pd


def main():
    """Merger between the two dataframes"""
    try:
        df1 = scrape_advanced_player_data(2026)
        df2 = scrape_per_game_player_data(2026)
        d_merged = pd.merge(df1, df2, on=['Name', 'Team'])
        print(d_merged)

    except (ConnectionError, Exception) as e:
        print(e)
        traceback.print_exc()


main()