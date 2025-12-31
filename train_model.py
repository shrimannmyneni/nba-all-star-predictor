import pandas as pd

"""
Machine Learning on All Star Data
We are doing binary classification on whether players are labeled all-stars or not.
Note that there will be a fixed amount of All-Stars - 12 from each conference.




MAY IGNORE:
New Format (2026 onwards):
A pool of 24 All-Stars is chosen.
These are split into two U.S. teams and one World team for a round-robin tournament.
Commissioner Adam Silver adds players if needed to meet the 16 U.S. / 8 World minimums. 
"""

# need to handle players that are labeled as 2TM



def train():
    try: 
        # file path to csv of last 10 seasons player data w/ binary all-star labels
        train_data_file_path = "scraped_data/prev_seasons_player_data.csv"

        train_data = pd.read_csv(train_data_file_path) # load in data
        print(train_data)

        

    
    except FileNotFoundError as e:
        print(e)

    except Exception as e:
        print(e)

train()