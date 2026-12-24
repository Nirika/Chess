
import sqlite3

def connect_db():
    conn = sqlite3.connect("chess_analysis.db")
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS games (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            white_player TEXT,
            black_player TEXT,
            result TEXT,
            total_moves INTEGER,
            game_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()
    print("Chess database created successfully!")
