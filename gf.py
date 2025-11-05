from get_cities import get_cities_for_travel
import config
print(get_cities_for_travel("Лодзь", "2024-09-09", 1, "Cities.txt", config.WEATHER_API_KEY))