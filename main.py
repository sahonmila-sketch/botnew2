import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import (Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup,
                                                                         InlineKeyboardButton,)
from aiogram.filters import CommandStart, Command
import os
from dotenv import load_dotenv
load_dotenv()
klaviatura = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Telefon3'), KeyboardButton(text='kanal3')],
        [KeyboardButton(text='Telefon4'), KeyboardButton(text='kanal4')],
    ],
resize_keyboard=True
)
kanallar = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='1-kanal'), InlineKeyboardButton(text='2-kanal')],
    ]
)

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(msg:Message):
    await msg.answer("Salem adamlar")

async def main():
    print('bot isledi')
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())