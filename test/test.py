
import unittest
from unittest.mock import patch, MagicMock
from functions import get_coordinates_of, find_cities, distance_between, get_weather

class TestFunctions(unittest.TestCase):

    def test_get_coordinates_of(self):
        # Test valid input
        self.assertEqual(get_coordinates_of("Krakow", "cbd3f862982c0884fc7979f716a3c855"), [50.0619474, 19.9368564])

        # Test invalid city name
        with self.assertRaises(ValueError):
            get_coordinates_of("", "cbd3f862982c0884fc7979f716a3c855")

        # Test invalid API key
        with self.assertRaises(ValueError):
            get_coordinates_of("Krakow", "")

    def test_find_cities(self):
        # Test valid input
        our_city_coordinates = [48.8566, 2.3522]
        self.assertEqual(find_cities(our_city_coordinates, "test_cities.txt", 1), ['Kyiv Ukraine+50.4501+30.5234'])

        # Test invalid file name
        with self.assertRaises(ValueError):
            find_cities(our_city_coordinates, "", 1)

        # Test invalid number of cities
        with self.assertRaises(ValueError):
            find_cities(our_city_coordinates, "test_cities.txt", 0)

    def test_distance_between(self):
        # Test valid input
        self.assertAlmostEqual(distance_between(48.8566, 2.3522, 51.5074, 0.1278), 334.5761, places=2)

    

    @patch('functions.requests.get')
    def test_get_weather(self, mock_get):
        # Mock response data
        mock_response = self.MockResponse('{"temperature": {"afternoon": 300}, "humidity": {"afternoon": 70}, "cloud_cover": {"afternoon": 50}, "precipitation": {"total": 0.5}}')
        mock_get.return_value = mock_response

        # Test the function with mocked response
        coordinates = [48.8566, 2.3522]
        weather_data = get_weather(coordinates, "2024-09-09", "cbd3f862982c0884fc7979f716a3c855")

        # Verify that the function returns the expected data based on the mocked response
        self.assertEqual(weather_data, ['27', '70', '50', '0.5'])
        
    class MockResponse:
            def __init__(self, text):
                self.text = text

if __name__ == '__main__':
    unittest.main()
