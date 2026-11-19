
import sqlite3


def init_db():
    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            deadline TEXT NOT NULL,
            difficulty TEXT NOT NULL DEFAULT 'Medium',
            estimated_time REAL NOT NULL DEFAULT 1,
            priority TEXT NOT NULL DEFAULT 'Medium'
        )
    """)

    cursor.execute("PRAGMA table_info(tasks)")
    columns = [column[1] for column in cursor.fetchall()]

    if "difficulty" not in columns:
        cursor.execute("""
            ALTER TABLE tasks
            ADD COLUMN difficulty TEXT NOT NULL DEFAULT 'Medium'
        """)

    if "estimated_time" not in columns:
        cursor.execute("""
            ALTER TABLE tasks
            ADD COLUMN estimated_time REAL NOT NULL DEFAULT 1
        """)

    if "priority" not in columns:
        cursor.execute("""
            ALTER TABLE tasks
            ADD COLUMN priority TEXT NOT NULL DEFAULT 'Medium'
        """)

    conn.commit()
    conn.close()

    print("Database updated successfully!")


if __name__ == "__main__":
    init_db()
