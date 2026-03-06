import pandas as pd

FILE_PATH = "data/weather_history.csv"

def analyze():

    df = pd.read_csv(FILE_PATH)

    avg_temp = df["temperature"].mean()
    max_temp = df["temperature"].max()
    min_temp = df["temperature"].min()

    print("Average Temperature:", avg_temp)
    print("Max Temperature:", max_temp)
    print("Min Temperature:", min_temp)