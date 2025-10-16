import os
from aiogram import Bot, Dispatcher, executor, types

bot = Bot(token=os.getenv('BOT_TOKEN'))
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("Бот работает на Render!")

if _name_ == "_main_":
    executor.start_polling(dp, skip_updates=True)
