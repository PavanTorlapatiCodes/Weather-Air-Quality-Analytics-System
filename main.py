from src.api_fetcher import get_weather, get_air_quality
from src.data_processor import process_data
from src.storage import save_data
from src.analytics import analyze

def main():

    weather = get_weather()

    print("API RESPONSE:", weather)

    lat = weather["coord"]["lat"]
    lon = weather["coord"]["lon"]

    air = get_air_quality(lat, lon)

    data = process_data(weather, air)

    save_data(data)

    analyze()


if __name__ == "__main__":
    main()