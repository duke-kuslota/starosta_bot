import pathlib, pandas as pd
from database import fetch_all

async def make_excel():
    rows = await fetch_all()
    df = pd.DataFrame(rows, columns=["ФИО", "Дата", "Причина"])
    file = pathlib.Path(__file__).parent / f"attendance_{pd.Timestamp.now().strftime('%Y-%m-%d')}.xlsx"
    df.to_excel(file, index=False, engine="openpyxl")
    return file