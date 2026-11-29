import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, BotCommand
from dotenv import load_dotenv

from core.llm import GroqClient


load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()
llm = GroqClient()

COMMANDS = {
    'start': 'Start the Bot',
    'help': 'Show this message',
}

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("HI! I'm your English coach. My name is Vlad. What is your name?")

@dp.message(Command('help'))
async def help_command(message: Message):
    await message.answer(
        '/start - start the Bot\n'
        '/help - show this message'
    )

@dp.message()
async def text(message: Message):
    messages = [
        {'role': 'system', 'content': 'You are an English teacher. Reply in English.'},
        {'role': 'user', 'content': message.text},
    ]
    reply = await llm.chat(messages)
    await message.answer(reply)

async def main():
    await bot.set_my_commands(
        [BotCommand(command=name, description=desc) for name, desc in COMMANDS.items()]
    )
    await dp.start_polling(bot)


asyncio.run(main())
