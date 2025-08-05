from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery
from loader import dp,db
from aiogram.filters import CommandStart
from states.reg_stt import RegisterStates
from keyboard_buttons.default.user_keyboard import register_button, back_to_menu
from aiogram.fsm.context import FSMContext
from aiogram import F
from .utils import res_kb, answer

@dp.message(CommandStart())
async def start_command(message:Message, state: FSMContext):
    user = db.select_user(telegram_id=int(message.from_user.id))
    if user:
        await message.answer(text="Assalomu alykum, wikipedia botiga xush kelibsiz. O'zingizni qiziqtirgan narsa haqida yozing va biz sizga javob berishga harakat qilamiz!")
        return
    
    await state.set_state(RegisterStates.phone_number)
    await message.answer(text="Assalomu alaykum, botni ishlatish uchun siz telefon raqamingizni yuborishingi kerak!",reply_markup=register_button)
    
@dp.message(F.contact, RegisterStates.phone_number)
async def get_phone_number_from_user(message: Message, state: FSMContext):
    phone_number = message.contact.phone_number
    await state.update_data(phone_number=phone_number)
    await state.set_state(RegisterStates.full_name)
    await message.answer(text="Ajoyib! Endi esa ism familiyangizni kiriting!", reply_markup=ReplyKeyboardRemove())
    
@dp.message(F.text, RegisterStates.full_name)
async def get_full_name(message: Message, state: FSMContext):
    full_name = message.text
    await state.update_data(full_name=full_name)
    data = await state.get_data()
    db.add_user(telegram_id=message.from_user.id, full_name=data["full_name"], phone_number=data["phone_number"])
    await message.answer(text="Assalomu alykum, wikipedia botiga xush kelibsiz. O'zingizni qiziqtirgan narsa haqida yozing va biz sizga javob berishga harakat qilamiz!")

@dp.message(F.text)
async def wiki_answer(message: Message):
    buttons = res_kb(message.text)
    
    await message.answer(text="Topilgan narsalar ro'xati:", reply_markup=buttons)
        
@dp.callback_query(F.data != "back_to_menu")
async def callback_answer(callback: CallbackQuery):
    res = answer(callback.data)
    
    await callback.message.edit_text(text=res, reply_markup=back_to_menu)
    
@dp.callback_query(F.data == "back_to_menu")
async def back_to_menu_handler(callback: CallbackQuery):
    await callback.message.edit_text("Assalomu alykum, wikipedia botiga xush kelibsiz. O'zingizni qiziqtirgan narsa haqida yozing va biz sizga javob berishga harakat qilamiz!")