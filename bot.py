import asyncio
import os
import yt_dlp
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# 🔑 توکن ربات را اینجا بگذار
TOKEN = "8924586404:AAH0-lKjXOd47_4XANkBbkDarlU12vy1YRs"

bot = Bot(token=TOKEN)
dp = Dispatcher()


# 📥 دانلود از اینستاگرام
def download_instagram(url: str):
    output_file = "downloaded_video.mp4"

    ydl_opts = {
        "outtmpl": "downloaded_video.%(ext)s",
        "format": "best",
        "quiet": True,
        "noplaylist": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    # پیدا کردن فایل خروجی
    for file in os.listdir():
        if file.startswith("downloaded_video"):
            return file

    return None


# 🚀 استارت
@dp.message(CommandStart())
async def start(msg: types.Message):
    await msg.answer(
        "📥 ربات دانلود اینستاگرام\n\n"
        "لینک پست یا ریلز رو بفرست."
    )


# 📩 گرفتن لینک
@dp.message()
async def handle_message(msg: types.Message):
    url = msg.text.strip()

    if "instagram.com" not in url:
        await msg.answer("❌ فقط لینک اینستاگرام بفرست")
        return

    await msg.answer("⏳ در حال دانلود...")

    try:
        file_path = download_instagram(url)

        if not file_path:
            await msg.answer("❌ دانلود ناموفق بود")
            return

        # ارسال ویدیو
        await msg.answer_video(types.FSInputFile(file_path))

        # پاک کردن فایل بعد از ارسال
        os.remove(file_path)

    except Exception as e:
        await msg.answer(f"❌ خطا در دانلود\n{str(e)}")


# ▶️ اجرا
async def main():
    print("Bot is running...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())