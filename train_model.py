import pandas as pd
import traceback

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
        # Load in train data
        # file path to csv of last 10 seasons player data w/ binary all-star labels
        train_data_file_path = "scraped_data/prev_seasons_player_data.csv"
        df_train_data = pd.read_csv(train_data_file_path) # load in data

        # Load in data to determine most important features
        coefficient = .37 # only train on features that have a correlation of this value or higher to all star
        # path to csv of features and how well they correlate to being an all stat (from eda/)
        feature_correlations_file_path = "./eda/visualizations/all_star_feature_correlations.csv"
        df_feature_correlations = pd.read_csv(feature_correlations_file_path) # load in data
        relevant_features = list(df_feature_correlations[df_feature_correlations['Correlation'] > coefficient]['Feature'])
        relevant_features.append('is_all_star')

        # train / test split: 2015/16 - 2023/24 seasons are train, test on 2024/25(2025)
        df_model = df_train_data[relevant_features]
        X = df_model.drop('is_all_star', axis=1)
        y = df_model['is_all_star']

        train_mask = df_train_data['Year'] < 2025
        X_train = X[train_mask]
        y_train = y[train_mask]
        X_test = X[~train_mask]
        y_test = y[~train_mask]

        print(X_train.columns)
        print(y_train)
        print(X_test.shape)
        print(y_test.shape)


        

        

    
    except FileNotFoundError as e:
        print(e)

    except Exception as e:
        print(e)
        traceback.print_exc()


train()