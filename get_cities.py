from functions import get_weather, get_coordinates_of, find_cities, distance_between

def get_cities_for_travel(current_city, travel_date, number_of_cities, database_name, api_key):
    if(type(current_city) != str):
        raise TypeError("Name of the city must be a string. Got {}" .format(type(current_city)))
    if (type(travel_date) != str):
        raise TypeError("Travel date must be a string. Got {}".format(type(travel_date)))
    if (type(number_of_cities) != int):
        raise TypeError("Number of cities must be a int. Got {}".format(type(number_of_cities)))
    if (type(database_name) != str):
        raise TypeError("Name of the database must be a string. Got {}".format(type(database_name)))
    if (type(api_key) != str):
        raise TypeError("Api key must be a string. Got {}".format(type(api_key)))

    possible_cities_with_weather = []
    current_city_coordinates = get_coordinates_of(current_city, api_key)

    possible_cities_with_weather = find_cities(current_city_coordinates, database_name, number_of_cities)

    for i in range(len(possible_cities_with_weather)):
        coordinates = [possible_cities_with_weather[i].split("+")[1], possible_cities_with_weather[i].split("+")[2]]
        weather_data = get_weather(coordinates, travel_date, api_key)
        possible_cities_with_weather[i] = (possible_cities_with_weather[i][:possible_cities_with_weather[i].find("+")]
                                            + " " + weather_data[0] + " " + weather_data[1] + " " + weather_data[2]
                                            + " " + weather_data[3] + " " + possible_cities_with_weather[i].split("+")[3])

    return possible_cities_with_weather