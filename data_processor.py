from datetime import datetime

def process_data(weather, air):

    data = {
        "datetime": datetime.now(),
        "temperature": weather["main"]["temp"],
        "humidity": weather["main"]["humidity"],
        "pressure": weather["main"]["pressure"],
        "wind_speed": weather["wind"]["speed"]
    }

    return data