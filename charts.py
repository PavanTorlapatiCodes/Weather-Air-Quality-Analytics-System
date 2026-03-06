import pandas as pd
import matplotlib.pyplot as plt

FILE_PATH = "data/weather_history.csv"

def plot_temperature():

    df = pd.read_csv(FILE_PATH)

    plt.figure()

    plt.plot(df["temperature"])

    plt.title("Temperature Trend")

    plt.xlabel("Records")

    plt.ylabel("Temperature")

    plt.show()