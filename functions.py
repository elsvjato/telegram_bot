import requests
import json
import re
from math import sin, cos, radians, sqrt, atan2
from datetime import date


# This function takes name of the city and api key,
# and returns geographical coordinates of a given city(latitude, longitude)
# It also validates the input before using it
# If the input is not valid, it raises needed exceptions
def get_coordinates_of(city_name, api_key):
    if(type(city_name) != str):
       raise TypeError("City name must be a string. Got {}".format(type(city_name)))
    if (city_name == ""):
        raise ValueError("City name cannot be empty")
    if (type(api_key) != str):
        raise TypeError("Api key must be a string. Got {}".format(type(api_key)))
    if (api_key == ""):
        raise ValueError("Api key cannot be empty")

    coordinates = []
    response = requests.get('http://api.openweathermap.org/geo/1.0/direct?q=%s&appid=%s' %(city_name, api_key))
    data = json.loads(response.text)

    if (bool(data)):
        coordinates.append(data[0]['lat'])
        coordinates.append(data[0]['lon'])
        return coordinates
    else:
        raise ValueError("Given city name is not found")



# This function takes coordinates of starting city, name of the file where possible locations are stored
# and a number of cities we are looking for and return a list with string entries of form "CITYNAME COUNTRYNAME+LAT+LON"
def find_cities(our_city_coordinates, file_name, number_of_cities):
    if(type(file_name) != str):
        raise TypeError("File name should be a string. Got {}".format(type(file_name)))
    if(file_name == ""):
        raise ValueError("File name cannot be empty")
    if(type(number_of_cities) != int):
        raise TypeError("Number of cities should be an integer. Got {}".format(type(number_of_cities)))
    if(number_of_cities <= 0):
        raise ValueError(" Number of cities should be greater than 0. Got {}".format(number_of_cities))

    cities = []
    for i in range(number_of_cities):
        with open(file_name, "r") as file:
           smallestDistance = 21000
           nearestCity = None
           line = file.readline()
           while line:
               currentCity = line.split("+")
               currentDistance = distance_between(*our_city_coordinates, float(currentCity[1]), float(currentCity[2]))
               if currentDistance < smallestDistance and currentDistance > 50 and not(line in cities):
                   smallestDistance = currentDistance
                   nearestCity = line
               line = file.readline()
           cities.append(nearestCity)
    return cities




# This function is used in "find_cities" to determine the distance between two cities.
# It takes four float coordinates, first two for starting point, second two for destination
# It does not verify its input, since all variables are passed from other functions
# It returns a float number "distance"
def distance_between(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    distance = 6371 * c
    return distance



# This function takes coordinates of target city, target date and an api_key
# After input verification it makes an api request to opeanweathermap.org
# It returns a list with string values of form ["Temperature(in celsius), humidity(in percent),
# cloud_cover(in percent), precipitation"]
def get_weather(coordinates, target_date, api_key):
    if (type(coordinates) != list):
        raise TypeError("Coordinates must be a list. Got {}".format(type(coordinates)))
    if (len(coordinates) != 2):
        raise ValueError("List with coordinates should be equal 2")
    if (type(target_date) != str):
        raise TypeError("Date must be a string. Got {}".format(type(target_date)))
    if re.match(r"^\d{4}-\d{2}-\d{2}$", target_date) == None:
       raise ValueError("Invalid date format. Date should be in format YYYY-MM-DD")
    if (type(api_key) != str):
        raise TypeError("Apu key must be a string. Got {}".format(type(api_key)))
    if (api_key == ""):
        raise ValueError("Api key cannot be empty")

    days_in_date = (int(target_date[:4]) * 365) + (int(target_date[5:7]) * 12) + int(target_date[8:10])
    days_now = (int(str(date.today())[:4]) * 365) + (int(str(date.today())[5:7]) * 12) + int(str(date.today())[8:10])
    if(days_in_date < days_now):
        raise ValueError("Date should be future, given past date")
    if(days_in_date - days_now > 365):
        raise ValueError("Could only take less than 365 days. Given: {}" .format(days_in_date - days_now))

    weather = []
    response = requests.get("https://api.openweathermap.org/data/3.0/onecall/day_summary?lat=%s&lon=%s&date=%s&appid=%s" %(coordinates[0], coordinates[1], target_date, api_key))
    response = json.loads(response.text)
    weather.append(str(round(response["temperature"]["afternoon"] - 273, 1)))
    weather.append(str(response["humidity"]["afternoon"]))
    weather.append(str(response["cloud_cover"]["afternoon"]))
    weather.append(str(response["precipitation"]["total"]))
    return weather
