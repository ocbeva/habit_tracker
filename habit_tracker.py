import sqlite3
from datetime import date

#подключаюсь к бд
conn = sqlite3.connect("habits.db")
cur = conn.cursor() #создание курсора

# 2. Создаём таблицы (один раз при запуске программы)
cur.executescript("""
CREATE TABLE IF NOT EXISTS habits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    created_at DATE DEFAULT CURRENT_DATE
);

CREATE TABLE IF NOT EXISTS habit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    habit_id INTEGER,
    date DATE,
    status BOOLEAN,
    FOREIGN KEY(habit_id) REFERENCES habits(id)
);
""")
conn.commit()

#добавление привычек

def add_habit(title: str):
    cur.execute("INSERT INTO habits (title) VALUES (?)", (title,))
    conn.commit()
    print(f"Привычка '{title}' добавлена!")

def list_habits():
    cur.execute("SELECT id,title,created_at FROM habits")
    habits = cur.fetchall()
    if not habits:
        print("Привычки пока нет")
    else:
        for h in habits:
            print(f"[{h[0]}] {h[1]} (создана {h[2]})")

def mark_done(habit_id: int):
    today = date.today().isformat()
    cur.execute("INSERT INTO habit_logs (habit_id,date,status) VALUES (?, ?, ?)",
                (habit_id, today, True))
    conn.commit()
    print("Выполнено!")

# меню

def main():
    while True:
        print("\n Habit Tracker ")
        print("1. Добавить привычку")
        print("2. Отметить выполнение")
        print("3. Список привычек")
        print("4. Статистика по привычке")
        print("0. Выход")

        choice = input("Выбор: ")

        if choice == "1":
            title = input("Название привычки: ")
            add_habit(title)
        elif choice == "2":
            list_habits()
            hid = int(input("Номер привычки: "))
            mark_done(hid)
        elif choice == "3":
            list_habits()
        elif choice == "4":
            list_habits()
            hid = int(input("Номер привычки: "))
            show_stats(hid)
        elif choice == "0":
            print("Выход из программы")
            break
        else:
            print("Выберите правильный вариант!")

if __name__ == "__main__":
    main()
            
