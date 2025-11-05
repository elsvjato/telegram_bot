# ⛵ Travel Boat Telegram Bot

Full-stack Telegram bot application for planning trips and finding vacation destinations - University Project

## 📱 About

Travel Boat is a Telegram bot built with aiogram that helps users plan their trips by suggesting nearby cities for vacation. It features real-time weather information, intelligent city recommendations based on distance, and an interactive conversational interface.

**Status**: Completed as University Project (2024)

**University**: University of Łódź

## ✨ Key Features

- **Interactive Dialog Flow**: FSM-based state management for smooth user conversations

- **Weather Integration**: Real-time weather data from OpenWeatherMap API

- **Smart City Recommendations**: Distance-based algorithm to find nearby cities for travel

- **Geographic Calculations**: Haversine formula for accurate distance calculations between cities

- **City Database**: Comprehensive database of cities with coordinates

- **User-Friendly Interface**: Emoji-rich messages and clear error handling

- **Modular Architecture**: Clean router-based code structure

- **Media Handling**: Support for various media types with appropriate responses

## 🛠️ Tech Stack

- **Framework**: aiogram 3.0+

- **Language**: Python 3.x

- **API Integration**: OpenWeatherMap API

- **State Management**: aiogram FSM (Finite State Machine)

- **Configuration**: Pydantic Settings

- **HTTP Requests**: requests library

## 🏗️ Architecture

- Router-based architecture

- Modular design for easy maintenance

- FSM for managing conversation states

- Separation of concerns (handlers, routers, utilities)

- Environment-based configuration

- Error handling and user feedback

## 📊 Key Algorithms

### City Distance Algorithm

The bot implements the Haversine formula to calculate the great-circle distance between two points on Earth based on their latitude and longitude. This ensures accurate distance calculations for finding nearby cities for travel recommendations.

### City Recommendation Algorithm

The application uses a greedy algorithm to find the nearest cities from a starting point, ensuring minimum distance while maintaining diversity in recommendations. The algorithm filters cities to ensure they are at least 50km apart and not previously selected.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher

- pip package manager

- Telegram Bot Token (get from [@BotFather](https://t.me/BotFather))

- OpenWeatherMap API Key (get from [OpenWeatherMap](https://openweathermap.org/api))

### Installation

```bash
# Clone the repository
git clone https://github.com/elsvjato/telegram_bot.git
cd telegram_bot

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
# Create .env file with:
BOT_TOKEN=your_telegram_bot_token_here
WEATHER_API_KEY=your_openweathermap_api_key_here
```

### Running the Bot

```bash
python travel_boat.py
```

## 📁 Project Structure

```
.
├── travel_boat.py              # Main entry point
├── config.py                   # Configuration and settings
├── functions.py                # Core functions (API, distance calculations)
├── get_cities.py               # City recommendation logic
├── gf.py                       # Utility script
├── routers/                    # Bot routers
│   ├── __init__.py            # Router initialization
│   ├── common.py              # Common message handlers
│   ├── media_handlers.py      # Media message handlers
│   └── questions/             # Question flow handlers
│       ├── __init__.py
│       ├── handlers.py        # Main conversation handlers
│       └── answers_info.py    # FSM states definition
├── Cities.txt                  # City database
├── test/                       # Test files
│   ├── test.py
│   └── test_cities.txt
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

## 🎓 Academic Context

This project was completed as a University Project at the University of Łódź, demonstrating:

- Backend development with Python

- Telegram Bot API integration

- RESTful API consumption

- Geographic algorithms implementation

- State machine design patterns

- Software engineering best practices

## 📝 Key Learnings

- Asynchronous programming with aiogram

- FSM (Finite State Machine) for conversation management

- Geographic calculations using Haversine formula

- API integration with OpenWeatherMap

- Error handling and user experience design

- Modular code architecture

- Environment variable management

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Sviatoslav Galenskyi**

- GitHub: [@elsvjato](https://github.com/elsvjato)

- Email: sviatoslav.galenskyi@gmail.com

## 🙏 Acknowledgments

- University of Łódź for academic guidance

- aiogram team for excellent Telegram bot framework

- OpenWeatherMap for weather data API

- Python community for resources and support
