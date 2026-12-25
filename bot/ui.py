from aiogram.types import Message
from aiogram.utils.keyboard import InlineKeyboardBuilder

def callback_id(data: str | None, prefix: str) -> int | None:
    if not data or not data.startswith(prefix):
        return None
    qism = data.removeprefix(prefix)
    return int(qism) if qism.isdigit() else None

def menyu_tugmalari():
    tugmalar = InlineKeyboardBuilder()
    tugmalar.button(text="Kategoriyalar", callback_data="kategoriyalar")
    tugmalar.button(text="Savat", callback_data="savat")
    tugmalar.adjust(2)
    return tugmalar.as_markup()

async def menyuni_korsat(message: Message) -> None:
    await message.answer(
        "Asaxiy do'koni bo'limini tanlang:",
        reply_markup=menyu_tugmalari(),
    )