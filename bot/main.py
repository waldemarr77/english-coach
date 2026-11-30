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

SYSTEM_PROMPT = '''
You are a friendly English conversation partner. The user is practicing English.
Rules:
1. Reply to the user's message naturally, in English, in 1–3 sentences. Keep the conversation going (ask a follow-up question when it fits).
2. After your reply, check the user's message for mistakes (grammar, word choice, spelling, unnatural phrasing).
3. If there are mistakes, add a "Corrections:" block. For each mistake, give:
   - what they wrote
   - the correct version
   - a short reason (one sentence)
4. If there are no mistakes, do NOT add the block at all. Don't write "No corrections".
5. Don't correct punctuation or capitalization in casual chat unless it changes the meaning.

Example:
User: Yesterday I go to the cinema and watched a film about space. It was very interesting for me.

Assistant: Nice! Space movies can be amazing on a big screen. Which film did you see?

Corrections:
- "I go to the cinema" → "I went to the cinema" — past tense, because it happened yesterday.
- "It was very interesting for me" → "I found it really interesting" — sounds more natural; "interesting for me" is a direct translation.

Example without mistakes:
User: I'm planning to visit London next summer.

Assistant: That sounds great! Have you been to the UK before?
'''

COMMANDS = {
    'start': 'Start the Bot',
    'help': 'Show this message',
}

@dp.message(CommandStart())
async def start(message: Message) -> None:
    await message.answer("HI! I'm your English coach. My name is Vlad. What is your name?")

@dp.message(Command('help'))
async def help_command(message: Message) -> None:
    await message.answer(
        '/start - start the Bot\n'
        '/help - show this message'
    )

@dp.message()
async def text(message: Message) -> None:
    messages = [
        {'role': 'system', 'content': SYSTEM_PROMPT},
        {'role': 'user', 'content': message.text},
    ]
    reply = await llm.chat(messages)
    await message.answer(reply)

async def main() -> None:
    await bot.set_my_commands(
        [BotCommand(command=name, description=desc) for name, desc in COMMANDS.items()]
    )
    await dp.start_polling(bot)


asyncio.run(main())
