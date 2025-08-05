import wikipedia
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton

def res_kb(prompt: str):
    builder = InlineKeyboardBuilder()
    res = wikipedia.search(prompt)
    
    for i in res:
        builder.add(InlineKeyboardButton(text=i, callback_data=i))
        
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True)

def answer(prompt):
    return wikipedia.summary(prompt)
