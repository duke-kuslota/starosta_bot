from aiogram.utils.keyboard import InlineKeyboardBuilder
import datetime

def students_kb(students):
    kb = InlineKeyboardBuilder()
    for name in students:
        kb.button(text=name, callback_data=f"stu_{name}")
    kb.adjust(2)
    return kb.as_markup()

def reasons_kb(name):
    kb = InlineKeyboardBuilder()
    for r in ("Болезнь", "Уважительная", "Неуважительная", "Опоздание"):
        kb.button(text=r, callback_data=f"rsn_{name}_{r}")
    kb.adjust(1)
    return kb.as_markup()

def months_kb():
    kb = InlineKeyboardBuilder()
    for m in range(1, 13):
        month = f"{datetime.datetime.now().year}-{m:02}"
        kb.button(text=month, callback_data=f"mon_{month}")
    kb.adjust(3)
    return kb.as_markup()