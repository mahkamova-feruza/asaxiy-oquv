from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup, ReplyKeyboardRemove
from .ui import menyuni_korsat

class Royxat(StatesGroup):
    kontakt = State()
    ism = State()
    manzil = State()

def kontakt_tugmasi():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Telefon raqamni yuborish", request_contact=True)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )

def register_registration_handlers(router: Router) -> None:
    @router.message(CommandStart())
    async def start_handler(message: Message, state: FSMContext) -> None:
        await state.clear()
        await state.set_state(Royxat.kontakt)
        await message.answer(
            "Assalomu alaykum! Asaxiy do'koniga xush kelibsiz.\nRo'yxatdan o'tish uchun telefon raqamingizni yuboring:",
            reply_markup=kontakt_tugmasi(),
        )

    @router.message(Royxat.kontakt, F.contact)
    async def kontakt_handler(message: Message, state: FSMContext) -> None:
        await state.update_data(telefon=message.contact.phone_number)
        await state.set_state(Royxat.ism)
        await message.answer("Ism va familiyangizni kiriting:", reply_markup=ReplyKeyboardRemove())

    @router.message(Royxat.ism)
    async def ism_handler(message: Message, state: FSMContext) -> None:
        await state.update_data(ism=message.text.strip())
        await state.set_state(Royxat.manzil)
        await message.answer("Yetkazib berish manzilini kiriting:")

    @router.message(Royxat.manzil)
    async def manzil_handler(message: Message, state: FSMContext) -> None:
        await state.update_data(manzil=message.text.strip())
        await state.set_state(None)
        await message.answer("Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!")
        await menyuni_korsat(message)