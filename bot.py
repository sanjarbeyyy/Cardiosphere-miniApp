import asyncio
import logging
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from dotenv import load_dotenv

# .env fayldan o'zgaruvchilarni yuklash (lokal ishga tushirganda kerak)
load_dotenv()

# Token va Mini App manzili
BOT_TOKEN = os.getenv("BOT_TOKEN", "8967410320:AAGeOQB17DnXuAc2o16WLR9uZvG-ErqlKJA")
WEBAPP_URL = "https://sanjarbeyyy.github.io/Cardiosphere-miniApp/"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# --- Render uchun soxta HTTP server (portni ochiq ushlab turadi) ---
class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Cardiosphera bot ishlayapti!")

    # Loglarni ortiqcha so'rovlar bilan to'ldirmaslik uchun
    def log_message(self, format, *args):
        return


def run_health_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    logging.info(f"HTTP server {port}-portda ishga tushdi.")
    server.serve_forever()


# --- Bot buyruqlari ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🫀 Cardiosphera'ni ochish",
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ]
        ]
    )
    await message.answer(
        "Assalomu alaykum! **Cardiosphera** EKG kursining Mini App ilovasiga xush kelibsiz.\n\n"
        "Darslar va testlarni boshlash uchun quyidagi tugmani bosing:",
        reply_markup=keyboard,
        parse_mode="Markdown",
    )


async def main():
    # Oldingi webhook qolib ketgan bo'lsa tozalab, pollingni xatosiz boshlash
    await bot.delete_webhook(drop_pending_updates=True)
    logging.info("Bot polling rejimida ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    # HTTP serverni alohida oqimda (thread) ishga tushiramiz
    threading.Thread(target=run_health_server, daemon=True).start()
    # Botni ishga tushiramiz
    asyncio.run(main())
