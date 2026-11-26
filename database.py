import sqlite3
class database:
    def connect(self):
        conn=sqlite3.connect("students.db")
        conn.row_factory=sqlite3.Row
        return conn
    def create_table(self):
        with self.connect() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS students(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                name TEXT NOT NULL,
                                age INTEGER NOT NULL)""")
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