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

        player_info = df_train_data[['Name', 'Team', 'Conference', 'Year']].copy() # save player data before dropping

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

        test_player_info = player_info[~train_mask].reset_index(drop=True)

        log_reg(X_train, X_test, y_train, y_test, test_player_info) # Run Model 1
    
    except FileNotFoundError as e:
        print(e)

    except Exception as e:
        print(e)
        traceback.print_exc()

def log_reg(X_train, X_test, y_train, y_test, test_player_info: pd.DataFrame):
    """
    Model 1: Logistic Regression (w/ sklearn)
    """
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

    print("Creating a logistic regression model with the data...")
    # Note that the 'random_state' parameter will not be as useful because we will provide train-test splits(based on year)
    # consider optimizing the solver parameter later
    lr_model = LogisticRegression(
                                class_weight='balanced', # balanced class weights so we can have a similar number of all stars
                                max_iter=1000 # iterations for solvers to converge
                                )
    
    print("Logistic regression: training ...")
    lr_model.fit(X=X_train, y=y_train) # train
    print("Logistic regression: training complete!")

    y_pred = lr_model.predict(X=X_test) # make y_predictions
    y_pred_proba = lr_model.predict_proba(X=X_test)[:, 1]
    
    results = test_player_info.copy()
    results['All_Star_Probability'] = y_pred_proba.round(4)
    results['Predicted_All_Star'] = y_pred
    results['Actual_All_Star'] = y_test.values


    acc_score = accuracy_score(y_true=y_test, y_pred=y_pred)
    print(f"Accuracy Score:\n{acc_score}")

    cr = classification_report(y_true=y_test, y_pred=y_pred)
    print(f"Classification Report:\n{cr}")

    cm = confusion_matrix(y_true=y_test, y_pred=y_pred)
    print(f"Confusion Matrix:\n{cm}")

    # predictions
    big_dashed_line = "="*80
    cols_to_print = ['Name', 'Team', 'Conference', 'All_Star_Probability', 'Actual_All_Star']
    
    # top 24 predictions (both conferences)
    print("\n","TOP 24 PREDICTED ALL-STARS (Logistic Regression)\n",big_dashed_line)
    top_24 = results.nlargest(24, 'All_Star_Probability')
    print(top_24[cols_to_print].to_string(index=False))
    actual_in_top24 = top_24['Actual_All_Star'].sum()
    print(f"\nActual All-Stars in Top 24: {actual_in_top24}/24")

    # TOP 12 PER CONFERENCE
    print("\n","EASTERN CONFERENCE - TOP 12 PREDICTIONS\n",big_dashed_line)
    east_results = results[results['Conference'] == 'East'].nlargest(12, 'All_Star_Probability')
    print(east_results[cols_to_print].to_string(index=False))
    east_correct = east_results['Actual_All_Star'].sum()
    print(f"\nActual All-Stars: {east_correct}/12")

    print("\n","EASTERN CONFERENCE - TOP 12 PREDICTIONS\n",big_dashed_line)
    west_results = results[results['Conference'] == 'West'].nlargest(12, 'All_Star_Probability')
    print(west_results[cols_to_print].to_string(index=False))
    west_correct = west_results['Actual_All_Star'].sum()
    print(f"\nActual All-Stars: {west_correct}/12")

    # SAVE RESULTS
    results.sort_values(by='All_Star_Probability', ascending=False, inplace=True)
    path = "./models/logistic_regression_predictions.csv"
    results.to_csv(path, index=False)
    print(f"\n Predictions saved to {path}")

train()
