import requests



def wind_direction(degrees):

    if degrees < 22.5:

        return "Северный"

    elif degrees < 67.5:

        return "Северо-восточный"

    elif degrees < 112.5:

        return "Восточный"

    elif degrees < 157.5:

        return "Юго-восточный"

    elif degrees < 202.5:

        return "Южный"

    elif degrees < 247.5:

        return "Юго-западный"

    elif degrees < 292.5:

        return "Западный"

    elif degrees < 337.5:

        return "Северо-западный"

    else:

        return "Северный"




cities = {

    "Калининград": {"lat": 54.43, "lon": 20.30},

    "Москва": {"lat": 55.45, "lon": 37.37},

    "Самара": {"lat": 53.12, "lon": 50.06},

    "Екатеринбург": {"lat": 56.50, "lon": 60.35},

    "Омск": {"lat": 54.58, "lon": 73.23},

    "Новосибирск": {"lat": 55.01, "lon": 82.55},

    "Иркутск": {"lat": 52.17, "lon": 104.18},

    "Якутск": {"lat": 62.02, "lon": 129.43},

    "Владивосток": {"lat": 43.06, "lon": 131.52},

    "Магадана": {"lat": 59.56, "lon": 150.80},

    "Петропавловск-Камчатский": {"lat": 53.01, "lon": 158.39},

}




base_params = {

    "current_weather": "true",

    "timezone": "Europe/Moscow",

    "hourly":  (
    "temperature_2m,"
    "relativehumidity_2m,"
    "wind_speed_10m,"
    "pressure_msl,"
    "wind_direction_10m"

    ),
}




for city, coords in cities.items():

    params = base_params.copy()

    params["latitude"] = coords["lat"]

    params["longitude"] = coords["lon"]



    response = requests.get("https://api.open-meteo.com/v1/forecast", params=params)

    data = response.json()

    hourly = data['hourly']





    print(f"\n{city}")

    print(f"Часовой пояс: {data['timezone']}")

    print(f"Температура: {data['current_weather']['temperature']}°C")

    print(f"Влажность: {hourly['relativehumidity_2m'][0]}%")

    print(f"Ветер: {hourly['wind_speed_10m'][0]} м/с")



    wind_deg = hourly['wind_direction_10m'][0]

    wind_text = wind_direction(wind_deg)

    print(f"Направление ветра: {wind_text} ({wind_deg}°)")

    print(f"Давление: {hourly['pressure_msl'][0]} гПа")








