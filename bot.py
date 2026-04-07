import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, FSInputFile, InputMediaPhoto
from aiogram.filters import CommandStart

# ====== SETTINGS ======
BOT_TOKEN = "YOUR_BOT_TOKEN"

# ====== FILES ======
img_main = FSInputFile("files/main.png")
img_1 = FSInputFile("files/service1.png")
img_2 = FSInputFile("files/service2.png")
img_3 = FSInputFile("files/service3.png")

# ====== BOT ======
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ====== KEYBOARDS ======
main_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Service 1", callback_data="btn1")],
        [InlineKeyboardButton(text="Service 2", callback_data="btn2")],
        [InlineKeyboardButton(text="Service 3", callback_data="btn3")]
    ]
)

service_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Contact", url="https://t.me/your_username")],
        [InlineKeyboardButton(text="Back", callback_data="back")]
    ]
)

back_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Main Menu", callback_data="back")]
    ]
)

# ====== START ======
@dp.message(CommandStart())
async def start(message: Message):
    try:
        await message.answer_photo(
            photo=img_main,
            caption="Choose a service:",
            reply_markup=main_kb
        )
    except Exception as e:
        await message.answer(f"Error: {e}")

# ====== HANDLERS ======
@dp.callback_query(F.data == "btn1")
async def service1(callback):
    media = InputMediaPhoto(
        media=img_1,
        caption="Service 1 description"
    )
    try:
        await callback.message.edit_media(media, reply_markup=service_kb)
        await callback.answer()
    except:
        await callback.message.edit_text("Loading error", reply_markup=back_kb)
        await callback.answer()


@dp.callback_query(F.data == "btn2")
async def service2(callback):
    media = InputMediaPhoto(
        media=img_2,
        caption="Service 2 description"
    )
    try:
        await callback.message.edit_media(media, reply_markup=service_kb)
        await callback.answer()
    except:
        await callback.message.edit_text("Loading error", reply_markup=back_kb)
        await callback.answer()


@dp.callback_query(F.data == "btn3")
async def service3(callback):
    media = InputMediaPhoto(
        media=img_3,
        caption="Service 3 description"
    )
    try:
        await callback.message.edit_media(media, reply_markup=service_kb)
        await callback.answer()
    except:
        await callback.message.edit_text("Loading error", reply_markup=back_kb)
        await callback.answer()


@dp.callback_query(F.data == "back")
async def back(callback):
    media = InputMediaPhoto(
        media=img_main,
        caption="Choose a service:"
    )
    try:
        await callback.message.edit_media(media, reply_markup=main_kb)
        await callback.answer()
    except:
        await callback.message.edit_text("Main menu", reply_markup=main_kb)
        await callback.answer()

# ====== RUN ======
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())