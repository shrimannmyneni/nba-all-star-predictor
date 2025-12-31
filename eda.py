# Exploratory Data Analysis
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np


def create_all_star_data_csv():
    """ (A) Creates .csv with only previous seasons all stars' data """
    # loads in prev szns data from a csv, read csv into a df
    prev_szn_data_file_path = "scraped_data/prev_seasons_player_data.csv"
    df = pd.read_csv(prev_szn_data_file_path) # load in data

    df.drop(df[df['is_all_star'] == 0].index, inplace=True) # only keep all-stars
    df.drop('is_all_star', axis=1, inplace=True) # column no longer needed

    # how many all-stars each year?
    stars_each_year = df['Year'].value_counts()
    print("Number of All-Stars each year:")
    print(stars_each_year)

    # print to csv temporarily
    file_path_csv = 'eda/all_star_data.csv'
    df.to_csv(file_path_csv, index=False)
    print(f"Data saved to path: './{file_path_csv}'")

def create_data_visualizations():
    """(B)"""
    # loads in prev szns data from a csv, read csv into a df
    prev_szn_data_file_path = "scraped_data/prev_seasons_player_data.csv"
    df = pd.read_csv(prev_szn_data_file_path) # load in data

    save_path = "./eda/visualizations"# path to save to    

    # Distribution plot
    sns.histplot(data=df, x='PPG', hue='is_all_star', bins=30)
    plt.savefig(f"{save_path}/PPG_comparision_histogram.png")
    plt.clf()  # Clear figure

    # Feature correlation to all-star table
    numeric_df = df.select_dtypes(include='number')
    correlations = numeric_df.corr()['is_all_star'].drop('is_all_star')  # Get is_all_star column, drop self
    correlations_sorted = correlations.abs().sort_values(ascending=False)  # Sort by absolute correlation (strongest first)
    dec_places = 3 # round to
    correlation_table = pd.DataFrame({
        'Feature': correlations_sorted.index,
        'Correlation': correlations[correlations_sorted.index].values.round(decimals=dec_places),
        'Abs_Correlation': correlations_sorted.values.round(decimals=dec_places)
    })
    correlation_table.to_csv(f"{save_path}/all_star_feature_correlations.csv", index=False)

    # Box plots
    sns.boxplot(data=df, x='is_all_star', y='VORP')
    plt.savefig(f"{save_path}/VORP_comparision_boxplot.png")
    plt.clf()  # Clear figure


    print(f"Created distribution histogram, correlation heatmap, and All-Star Box Plots in {save_path}/")


def eda():
    """Calls EDA function based on User Input and produces resulting figure in eda/ dir
    """
    try: 
        operations = {
            "A" : create_all_star_data_csv,
            "B" : create_data_visualizations
        }

        print("""Please choose one of the following operations for EDA Analysis.""")

        for key, operation in operations.items():
            print(f"Press '{key}' to call {str(operation)}()")
        
        op = input("Enter your operation:")
        
        if op in operations:
            print(f"Calling {str(operation)};")
            operations[op]()
        else:
            print("Not a valid operation, please run eda.py again.")

    except (KeyError, Exception) as e:
        print(e)
        

eda()