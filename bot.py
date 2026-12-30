import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
WEB_APP_URL = os.getenv("WEB_APP_URL", "https://example.com")  # HTTPS havola qo'yiladi

if not TOKEN:
    raise ValueError("BOT_TOKEN topilmadi! .env faylini tekshiring.")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🫀 EKG Kursini ochish",
                    web_app=WebAppInfo(url=WEB_APP_URL),
                )
            ]
        ]
    )
    await message.answer(
        f"Assalomu alaykum, {message.from_user.first_name}! 🫀\n\n"
        "<b>Cardiosphera</b> — EKG o'rganish platformasiga xush kelibsiz.\n"
        "Boshlash uchun quyidagi tugmani bosing:",
        parse_mode="HTML",
        reply_markup=keyboard,
    )


async def main():
    print("Bot ishga tushdi! To'xtatish uchun Ctrl+C bosing.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
