from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from .data import savat_mazmuni
from .ui import menyu_tugmalari

def register_cart_handlers(router: Router) -> None:
    @router.callback_query(F.data == "savat")
    async def savat_handler(callback: CallbackQuery, state: FSMContext) -> None:
        data = await state.get_data()
        savat: dict[str, int] = dict(data.get("savat", {}))
        if not savat:
            await callback.message.edit_text("Savatingiz bo'sh.", reply_markup=menyu_tugmalari())
            await callback.answer()
            return
        qatorlar, jami = savat_mazmuni(savat)
        tugmalar = InlineKeyboardBuilder()
        tugmalar.button(text="Buyurtma berish", callback_data="checkout")
        tugmalar.button(text="Savatni tozalash", callback_data="savat_tozala")
        tugmalar.button(text="Kategoriyalar", callback_data="kategoriyalar")
        tugmalar.adjust(1)
        matn = "Savatingiz:\n" + "\n".join(qatorlar) + f"\n\nTaxminiy jami: {jami:,} so'm"
        await callback.message.edit_text(matn, reply_markup=tugmalar.as_markup())
        await callback.answer()

    @router.callback_query(F.data == "savat_tozala")
    async def savat_tozala_handler(callback: CallbackQuery, state: FSMContext) -> None:
        await state.update_data(savat={})
        await callback.message.edit_text("Savat tozalandi.", reply_markup=menyu_tugmalari())
        await callback.answer()

    @router.callback_query(F.data == "checkout")
    async def checkout_handler(callback: CallbackQuery, state: FSMContext) -> None:
        data = await state.get_data()
        savat: dict[str, int] = dict(data.get("savat", {}))
        if not savat:
            await callback.answer("Savatingiz bo'sh", show_alert=True)
            return
        _, jami = savat_mazmuni(savat)
        ism = data.get("ism", "Mijoz")
        manzil = data.get("manzil", "Ko'rsatilmagan")
        await state.update_data(savat={})
        await callback.message.edit_text(
            f"Buyurtma qabul qilindi!\nXaridor: {ism}\nManzil: {manzil}\nJami summa: {jami:,} so'm",
            reply_markup=menyu_tugmalari(),
        )
        await callback.answer()