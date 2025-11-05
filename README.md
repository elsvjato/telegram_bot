# Travel Boat Telegram Bot

Бекенд для Telegram бота, який допомагає планувати подорожі та перевіряти погоду в різних містах.

## Опис

Цей проект реалізує Telegram бота на базі aiogram, який:
- Допомагає знаходити міста для подорожей
- Отримує інформацію про погоду в обраних містах
- Використовує OpenWeatherMap API для отримання метеорологічних даних

## Встановлення

1. Клонуйте репозиторій:
```bash
git clone https://github.com/yourusername/travel-boat-bot.git
cd travel-boat-bot
```

2. Створіть віртуальне середовище:
```bash
python -m venv venv
```

3. Активуйте віртуальне середовище:
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

4. Встановіть залежності:
```bash
pip install -r requirements.txt
```

5. Створіть файл `.env` на основі `.env.example`:
```bash
cp .env.example .env
```

6. Заповніть `.env` файл вашими токенами:
```
BOT_TOKEN=your_telegram_bot_token_here
WEATHER_API_KEY=your_openweathermap_api_key_here
```

## Запуск

```bash
python travel_boat.py
```

## Структура проекту

```
.
├── travel_boat.py          # Головний файл запуску бота
├── config.py               # Конфігурація та налаштування
├── functions.py            # Функції для роботи з API та геолокацією
├── get_cities.py           # Модуль для отримання списку міст
├── routers/                # Роутери для обробки повідомлень
│   ├── common.py          # Загальні обробники
│   ├── media_handlers.py  # Обробка медіа-повідомлень
│   └── questions/         # Обробка питань та діалогів
├── Cities.txt             # База даних міст
└── test/                  # Тести
```

## Залежності

- `aiogram` - бібліотека для роботи з Telegram Bot API
- `pydantic-settings` - управління конфігурацією через змінні середовища
- `requests` - HTTP-запити до OpenWeatherMap API

## Ліцензія

MIT

