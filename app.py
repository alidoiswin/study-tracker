import sqlite3

VALID_SUBJECTS = ["Math", "English", "Science", "History", "Computer Science"]

conn = sqlite3.connect("study.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT,
    hours REAL,
    difficulty INTEGER
)
""")  # ✅ THIS LINE WAS MISSING

while True:
    print("\n=== Study Tracker ===")
    print("1. Add Study Session")
    print("2. View Summary")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        while True:
            subject = input(f"Subject {VALID_SUBJECTS}: ").title()
            if subject in VALID_SUBJECTS:
                break
            else:
                print("Invalid subject. Please choose from the list.")

        hours = float(input("Hours studied: "))
        difficulty = int(input("Difficulty (1-5): "))

        cursor.execute(
            "INSERT INTO sessions (subject, hours, difficulty) VALUES (?, ?, ?)",
            (subject, hours, difficulty)
        )
        conn.commit()

        print("Session saved!")

    elif choice == "2":
        cursor.execute("""
        SELECT subject, SUM(hours), AVG(difficulty)
        FROM sessions
        GROUP BY subject
        """)

        data = cursor.fetchall()

        print("\n--- Study Summary ---")
        for row in data:
            print(f"{row[0]}: {row[1]} hours, avg difficulty {round(row[2],2)}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")