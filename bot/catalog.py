from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from .data import kategoriyalarni_olish, mahsulotlarni_olish, mahsulotni_olish
from .ui import callback_id, menyu_tugmalari

def register_catalog_handlers(router: Router) -> None:
    @router.callback_query(F.data == "kategoriyalar")
    async def kategoriyalar_handler(callback: CallbackQuery) -> None:
        tugmalar = InlineKeyboardBuilder()
        for kat_id, nomi in kategoriyalarni_olish():
            tugmalar.button(text=nomi, callback_data=f"kat:{kat_id}")
        tugmalar.button(text="Orqaga", callback_data="bosh_menyu")
        tugmalar.adjust(1)
        await callback.message.edit_text("Kategoriyani tanlang:", reply_markup=tugmalar.as_markup())
        await callback.answer()

    @router.callback_query(F.data == "bosh_menyu")
    async def bosh_menyu_handler(callback: CallbackQuery) -> None:
        await callback.message.edit_text("Asaxiy do'koni bo'limini tanlang:", reply_markup=menyu_tugmalari())
        await callback.answer()

    @router.callback_query(F.data.startswith("kat:"))
    async def mahsulotlar_handler(callback: CallbackQuery) -> None:
        kat_id = callback_id(callback.data, "kat:")
        tugmalar = InlineKeyboardBuilder()
        for m_id, nomi, narxi, qoldiq in mahsulotlarni_olish(kat_id):
            tugmalar.button(text=f"{nomi} — {narxi:,} so'm ({qoldiq} dona)", callback_data=f"mah:{m_id}")
        tugmalar.button(text="Kategoriyalar", callback_data="kategoriyalar")
        tugmalar.adjust(1)
        await callback.message.edit_text("Mahsulotni tanlang:", reply_markup=tugmalar.as_markup())
        await callback.answer()

    @router.callback_query(F.data.startswith("mah:"))
    async def mahsulot_detail_handler(callback: CallbackQuery) -> None:
        m_id = callback_id(callback.data, "mah:")
        mahsulot = mahsulotni_olish(m_id)
        if mahsulot is None:
            await callback.answer("Mahsulot topilmadi", show_alert=True)
            return
        nomi, narxi, qoldiq = mahsulot
        tugmalar = InlineKeyboardBuilder()
        tugmalar.button(text="+ 1 dona savatga", callback_data=f"add:{m_id}")
        tugmalar.button(text="Savat", callback_data="savat")
        tugmalar.button(text="Kategoriyalar", callback_data="kategoriyalar")
        tugmalar.adjust(1)
        await callback.message.edit_text(
            f"{nomi}\nNarxi: {narxi:,} so'm\nOmborda: {qoldiq} dona",
            reply_markup=tugmalar.as_markup(),
        )
        await callback.answer()

    @router.callback_query(F.data.startswith("add:"))
    async def savatga_qoshish_handler(callback: CallbackQuery, state: FSMContext) -> None:
        m_id = str(callback_id(callback.data, "add:"))
        data = await state.get_data()
        savat: dict[str, int] = dict(data.get("savat", {}))
        savat[m_id] = savat.get(m_id, 0) + 1
        await state.update_data(savat=savat)
        nomi, _, _ = mahsulotni_olish(int(m_id))
        await callback.answer(f"{nomi}: savatda {savat[m_id]} dona.", show_alert=False)