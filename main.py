from build_dataset import create_historical_data_df, create_current_season_df
import traceback

def main():
    try:
        print("Hello world")

    except (ConnectionError, Exception) as e:
        print(e)
        traceback.print_exc()


main()