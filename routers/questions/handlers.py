import json
import re
import requests
import config

from aiogram import Router, types, F
from aiogram.enums import ParseMode, ChatAction
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.utils import markdown

from .answers_info import AnswersInfo
from get_cities import get_cities_for_travel

router = Router(name=__name__)


@router.message(Command("help"))
async def handle_help(message: types.Message):
    await message.bot.send_chat_action(
        chat_id=message.chat.id,
        action=ChatAction.TYPING,
    )
    text = ("Hello there👋\n"
            "Many people face many problems when planning their trip🫠🤕 and I will try to help you plan yours so that it is like a dream come true✈️🏖⛵️\\.\n"
            "I was created to offer you a place for vacation\\, so that it would be as comfortable as possible for you😇🤗"
            "\nSo let\\'s start your journey\\!\n"
            "To start you should press \\/start in menu section")
    await message.answer(text=text, parse_mode=ParseMode.MARKDOWN_V2)

@router.message(CommandStart())
async def handle_starting_city(message: types.Message,
                               state: FSMContext):
    await state.set_state(AnswersInfo.starting_city)
    await message.bot.send_chat_action(
        chat_id=message.chat.id,
        action=ChatAction.TYPING,
    )
    await message.answer(
        f"Hi {message.from_user.first_name}👋👋👋\n"
                             f"Wanna go somewhere this weekend?🧳✈️\n"
                             f"I can give you some hints😇\n"
                             f"What is your starting point?🫣🤭",
        parse_mode=ParseMode.HTML,
    )

@router.message(AnswersInfo.starting_city, F.text)
async def handle_date(message: types.Message, state: FSMContext):
    response = requests.get(
        'http://api.openweathermap.org/geo/1.0/direct?q=%s&appid=%s' % (message.text, config.WEATHER_API_KEY))
    data = json.loads(response.text)
    if not (bool(data)):
        await message.bot.send_chat_action(
            chat_id=message.chat.id,
            action=ChatAction.TYPING,
        )
        await message.reply("Is it on our planet?🐄🛸 \n"
                            "Sorry, can't find it, try again🤔")
        return
    start_city = message.text
    await state.update_data(starting_city=start_city)
    await state.set_state(AnswersInfo.date)
    await message.bot.send_chat_action(
        chat_id=message.chat.id,
        action=ChatAction.TYPING,
    )
    await message.answer(
        f"Hmmm... {markdown.hbold(start_city)}? When would you like to go?📆 \n"
        f"Please write in the format 2024-12-31 and I will try to come up with something✍️😉",
        parse_mode=ParseMode.HTML,
    )
@router.message(AnswersInfo.date, F.text)
async def handle_date(
        message: types.Message,
        state: FSMContext,
):
    date_of_trip = message.text
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", date_of_trip):
        await message.bot.send_chat_action(
            chat_id=message.chat.id,
            action=ChatAction.TYPING,
        )
        await message.reply(
            "Did you decide to wipe the keyboard and accidentally hit enter?🤔"
            " Please enter in format: 2024-12-31😌")
        return
    await message.bot.send_chat_action(
        chat_id=message.chat.id,
        action=ChatAction.TYPING,
    )
    await message.reply("How many cities can I show you? "
                        "(the more cities, the longer I have to think)?😅🤔🤕")
    await state.update_data(date=date_of_trip)
    await state.set_state(AnswersInfo.number)

@router.message(AnswersInfo.number, F.text)
async def handle_number(
        message: types.Message,
        state: FSMContext,
):
    if not message.text.isdigit():
        await message.bot.send_chat_action(
            chat_id=message.chat.id,
            action=ChatAction.TYPING,
        )
        await message.reply("We didn't learn this in mathematics😣🤕, please enter a number like 1,2,3,4,5,...🥺")
        return
    await message.bot.send_chat_action(
        chat_id=message.chat.id,
        action=ChatAction.TYPING,
    )
    await message.reply("Let me think a little🤔⏳")
    await state.update_data(number=message.text)
    await handle_answers(message, await state.get_data())


async def handle_answers(message: types.Message, data: dict) -> None:
    cities_info = get_cities_for_travel(data["starting_city"], data["date"], int(data["number"]), "Cities.txt", config.WEATHER_API_KEY)
    text = markdown.text(
        markdown.text("I've tried to search something for you on ",
                    markdown.hbold(data["date"]),
                    "and found these ",markdown.hbold(data["number"]),
                      "cities:"),
    )
    await message.answer(text=text)
    await display_cities_info(message, cities_info)
    await handle_feedback(message)


async def display_cities_info(message: types.Message, cities_info: list):
    for city_info in cities_info:
        city_data = city_info.split()
        city_name = city_data[0]
        country_name = city_data[1]
        temperature = city_data[2]
        humidity = city_data[3]
        cloud_cover = city_data[4]
        precipitation = city_data[5]
        fun_fact = ' '.join(city_data[6:])

        formatted_city_info = (
            f"<b>📍City:</b> {city_name}, {country_name}\n"
            f"<b>🌡Temperature:</b> {temperature}°C\n"
            f"<b>💦Humidity:</b> {humidity}%\n"
            f"<b>🌤Cloud cover:</b> {cloud_cover}%\n"
            f"<b>☔️Precipitation:</b> {precipitation}\n"
            f"<b>✍️Fun fact:</b> {fun_fact}"
        )
        await message.bot.send_chat_action(
            chat_id=message.chat.id,
            action=ChatAction.TYPING,
        )
        await message.answer(formatted_city_info, parse_mode=ParseMode.HTML)
    await message.answer(text="What do you think about them?🧐🤔")

async def handle_feedback(message: types.Message):
    if any(word in message.text.lower() for word in ["thank", "great", "super", "100%", "best", "👍"]):
        await message.answer("I'm happy to help you!")
    elif any(word in message.text.lower() for word in ["bad", "worst", "not good", "👎"]):
        await message.answer("Sorry, maybe we can try again? (please press /start)")




