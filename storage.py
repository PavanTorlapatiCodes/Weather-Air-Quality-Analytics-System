import pandas as pd
import os

FILE_PATH = "data/weather_history.csv"

def save_data(data):

    # create folder if not exists
    os.makedirs("data", exist_ok=True)

    df = pd.DataFrame([data])

    # create file with header if not exists
    if not os.path.exists(FILE_PATH):
        df.to_csv(FILE_PATH, index=False)
    else:
        df.to_csv(FILE_PATH, mode="a", header=False, index=False)

    print("Data saved to CSV successfully")