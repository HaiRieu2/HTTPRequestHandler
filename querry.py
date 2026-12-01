import sqlite3
def querry():
    conn = sqlite3.connect("students.db")
    conn.row_factory=sqlite3.Row
    return conn
def create_table(self):
        with self.connect() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS students(
                                id INTEGER PRIMARY KEY ,
                                name TEXT NOT NULL,
                                age INTEGER NOT NULL)""")
def create_sessions_table(self):
        with self.connect() as conn :
            conn.execute("""CREATE TABLE IF NOT EXISTS sessions(
                            token_hash TEXT PRIMARY KEY,
                            user_id INTEGER NOT NULL,
                            created_at INTEGER NOT NULL,
                            expires_at INTEGER NOT NULL,
                            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE) """)
def create_users_table(self):
        with self.connect() as conn:
            conn.execute("""
            CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL)""")






# Xóa bảng nếu tồn tại



if __name__ == "__main__":
    conn = querry()
    #cursor = conn.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("HIEU NGU", 20))
    #conn.commit()
    conn.execute("""CREATE TABLE IF NOT EXISTS students(
                                    id INTEGER PRIMARY KEY ,
                                    name TEXT NOT NULL,
                                    age INTEGER NOT NULL)""")
    conn.commit()
    """for row in cursor.fetchall():
        print(dict(row))"""
    conn.close()