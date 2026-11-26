import sqlite3
def querry():
    conn = sqlite3.connect("students.db")
    conn.row_factory=sqlite3.Row
    return conn
if __name__ == "__main__":
    conn = querry()
    #cursor = conn.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("HIEU NGU", 20))
    #conn.commit()
    cursor = conn.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(dict(row))
    conn.close()