import pathlib, datetime, aiosqlite

DB_FILE = pathlib.Path(__file__).parent / "attendance.db"

INIT_SQL = """
CREATE TABLE IF NOT EXISTS students (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE
);
CREATE TABLE IF NOT EXISTS attendance (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    date       DATE,
    reason     TEXT,
    FOREIGN KEY (student_id) REFERENCES students(id)
);
"""

async def init_db() -> None:
    async with aiosqlite.connect(DB_FILE) as db:
        await db.executescript(INIT_SQL)

        cur = await db.execute("SELECT COUNT(*) FROM students")
        cnt_in_db = (await cur.fetchone())[0]

        if cnt_in_db == 0:
            with open(pathlib.Path(__file__).parent / "students.txt", encoding="utf-8") as f:
                names = [(line.strip(),) for line in f if line.strip()]
            print("Считано студентов из файла:", len(names))

            await db.executemany("INSERT INTO students(name) VALUES (?)", names)
            await db.commit()

        cur2 = await db.execute("SELECT COUNT(*) FROM students")
        total = (await cur2.fetchone())[0]
        print("В базе студентов после импорта:", total)

async def list_students() -> list[str]:
    async with aiosqlite.connect(DB_FILE) as db:
        async with db.execute("SELECT name FROM students ORDER BY name") as cur:
            return [row[0] async for row in cur]

async def add_absence(name: str, date: str, reason: str) -> None:
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute(
            "INSERT INTO attendance(student_id, date, reason) "
            "SELECT id, ?, ? FROM students WHERE name = ?",
            (date, reason, name)
        )
        await db.commit()

async def fetch_month(month: str):
    y, m = month.split("-")
    next_m = f"{y}-{int(m)+1:02}" if int(m) < 12 else f"{int(y)+1}-01"
    sql = """SELECT s.name, a.date, a.reason
             FROM attendance a
             JOIN students s ON s.id = a.student_id
             WHERE a.date >= ? AND a.date < ?
             ORDER BY a.date"""
    async with aiosqlite.connect(DB_FILE) as db:
        async with db.execute(sql, (f"{month}-01", f"{next_m}-01")) as cur:
            return await cur.fetchall()

async def fetch_all():
    sql = """SELECT s.name, a.date, a.reason
             FROM attendance a
             JOIN students s ON s.id = a.student_id
             ORDER BY a.date"""
    async with aiosqlite.connect(DB_FILE) as db:
        async with db.execute(sql) as cur:
            return await cur.fetchall()