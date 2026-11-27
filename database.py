import sqlite3
import hashlib
import secrets
import time
import hmac

class database:
    def __init__(self):
        self.create_users_table()
        self.create_sessions_table()

    def connect(self):
        conn=sqlite3.connect("students.db")
        conn.row_factory=sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def create_users_table(self):
        with self.connect() as conn:
            conn.execute("""
            CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL)""")

    def create_sessions_table(self):
        with self.connect() as conn :
            conn.execute("""CREATE TABLE IF NOT EXISTS sessions(
                            token_hash TEXT PRIMARY KEY,
                            user_id INTEGER NOT NULL,
                            created_at INTEGER NOT NULL,
                            expires_at INTEGER NOT NULL,
                            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE) """)
    
    def create_table(self):
        with self.connect() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS students(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                name TEXT NOT NULL,
                                age INTEGER NOT NULL)""")
    
    def create_user(self,username,password):
        password_hash = hashlib.sha256(password.encode("utf-8")).hexdigest()
        with self.connect() as conn:
            cursor = conn.execute(""" INSERT INTO users (username, password_hash)
                                      VALUES (?,?)""",(username,password_hash))
            return cursor.lastrowid

    def verify_pwd(self,password,stored_hash):
        password_hash =hashlib.sha256(password.encode("utf-8")).hexdigest()
        return hmac.compare_digest(password_hash,stored_hash)

    def get_user(self,username):
        with self.connect() as conn:
            cursor = conn.execute("SELECT * FROM users WHERE username = ?",(username,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def create_session(self,user_id):
        token = secrets.token_urlsafe(32)
        token_hash= hashlib.sha256(token.encode("utf-8")).hexdigest()
        creat_at=int(time.time())
        expires_at = creat_at + 1800
        with self.connect() as conn:
            conn.execute("""INSERT INTO sessions
                            (token_hash, user_id, created_at, expires_at)
                            VALUES (?,?,?,?)""",(token_hash,user_id,creat_at,expires_at))
        return token

    def get_user_by_session(self,token):
        if not token:
            return None
        token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
        current_time = int (time.time())
        with self.connect() as conn:
            cursor =conn.execute("""SELECT users.id ,users.username
                                    FROM sessions
                                    JOIN users ON users.id = sessions.user_id
                                    WHERE sessions.token_hash= ?
                                    AND sessions.expires_at > ?""",(token_hash,current_time))
            row =cursor.fetchone()
            return dict(row) if row else None

    def delete_session(self,token):
        if not token:
            return False
        token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
        with self.connect() as conn :
            cursor = conn.execute("""DELETE FROM sessions
                                     WHERE token_hash = ?""",(token_hash,))
            return cursor.rowcount > 0

    def getall(self):
        with self.connect() as conn:
            cursor = conn.execute("SELECT * FROM students")
            return [dict(row)for row in cursor.fetchall()]        
    def get_id(self,std_id):
        with self.connect() as conn:
            
           #sql =f"SELECT * FROM students Where id = '{std_id}'"
            #cusor = conn.execute(sql)
            #row = cusor.fetchone()


            cusor=conn.execute("SELECT * FROM students WHERE id = ?",(std_id,))
            row = cusor.fetchone()

            return dict(row) if row else None  
    def create(self,name,age):
        with self.connect() as conn:
            cursor=conn.execute("INSERT INTO students (name,age) VALUES (?,?)",(name,age))
            conn.commit()
            new_id = cursor.lastrowid
            return self.get_id(new_id)
    def update(self,std_id,name,age):
        with self.connect() as conn:
            cursor = conn.execute(""" UPDATE students
                                      SET name =?, age = ?
                                      WHERE id =?""",(name,age,std_id))
            if cursor.rowcount == 0 :
                return None
            return self.get_id(std_id)
    def patch(self,std_id,data):
        allowed_fields={"name","age"}
        if not data or not set(data).issubset(allowed_fields):
            raise ValueError("Invalid fields")
        if self.get_id(std_id) is None:
            return None
        fields = []
        values = []
        for key, value in data.items():
            fields.append(f"{key}=?")
            values.append(value)
        values.append(std_id)
        sql=f""" UPDATE students
                 SET {",".join(fields)}
                 WHERE id = ?"""
        with self.connect() as conn:
            conn.execute(sql,values)
        return self.get_id(std_id)
    def delete(self, std_id):
        with self.connect() as conn:
            cursor = conn.execute("DELETE FROM students WHERE id =?",(std_id,))
            return cursor.rowcount > 0

def main():
    db1 = database()

    if db1.get_user("admin") is None:
        user_id = db1.create_user("admin", "123456")
        print("Tạo user thành công!")
        print("User ID:", user_id)
    else:
        print("User admin đã tồn tại!")

if __name__ == "__main__":
    main()