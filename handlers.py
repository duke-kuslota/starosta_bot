import datetime
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.filters import Command
from database import init_db, list_students, add_absence, fetch_month
from keyboards import students_kb, reasons_kb, months_kb
from export import make_excel

router = Router()

@router.message(Command("start"))
async def cmd_start(m: Message):
    await init_db()
    await m.answer(
        "👋 Привет, староста!\n\n"
        "/add – отметить отсутствующего\n"
        "/list – посмотреть за месяц\n"
        "/export – выгрузить Excel"
    )

@router.message(Command("add"))
async def cmd_add(m: Message):
    studs = await list_students()
    await m.answer("Выберите студента:", reply_markup=students_kb(studs))

@router.callback_query(F.data.startswith("stu_"))
async def pick_student(c: CallbackQuery):
    name = c.data[4:]
    await c.message.edit_text(
        f"Укажите причину отсутствия:\n<b>{name}</b>",
        reply_markup=reasons_kb(name)
    )
    await c.answer()

@router.callback_query(F.data.startswith("rsn_"))
async def save_abs(c: CallbackQuery):
    _, name, reason = c.data.split("_", 2)
    today = datetime.date.today().isoformat()
    await add_absence(name, today, reason)
    await c.message.edit_text(
        f"✅ {name} отмечён отсутствующим ({reason}) за {today}"
    )
    await c.answer()

@router.message(Command("list"))
async def cmd_list(m: Message):
    await m.answer("Выберите месяц:", reply_markup=months_kb())

@router.callback_query(F.data.startswith("mon_"))
async def show_month(c: CallbackQuery):
    month = c.data[4:]
    rows = await fetch_month(month)
    if not rows:
        txt = f"📊 За {month} пропусков нет."
    else:
        txt = f"📊 Пропуски за {month}:\n\n"
        for name, date, reason in rows:
            txt += f"{date} — <b>{name}</b> ({reason})\n"
    await c.message.edit_text(txt, parse_mode="HTML")
    await c.answer()

@router.message(Command("export"))
async def cmd_export(m: Message):
    file = await make_excel()
    await m.reply_document(FSInputFile(file), caption="📎 Отчёт по посещаемости")