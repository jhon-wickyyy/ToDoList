import psycopg2

class TodoModel:
    def __init__(self):
        self.conn = psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password="www123456",
            host="127.0.0.1",
            port="5432")
        self.cur = self.conn.cursor()
        self.cur.execute(
            "CREATE TABLE IF NOT EXISTS Todolist(id SERIAL PRIMARY KEY, task varchar(100),is_complated BOOLEAN)")
        self.conn.commit()

    def add_task(self,task):
        self.cur.execute(f"INSERT INTO Todolist(task,is_complated) VALUES('{task}',False)")
        self.conn.commit()

    def del_task(self,task):
        self.cur.execute("DELETE FROM Todolist WHERE task = %s", (task,))
        self.conn.commit()

    def change_task(self,tasks):
        task = self.select_one_task(tasks)
        self.cur.execute("UPDATE Todolist SET is_complated = %s WHERE task = %s", (not task[2], task[1]))
        self.conn.commit()

    def select_task(self):
        self.cur.execute("SELECT * FROM Todolist ORDER BY id DESC")
        result = self.cur.fetchall()
        return result


    def select_one_task(self,task):
        self.cur.execute("SELECT * FROM Todolist WHERE task = %s", (task,))
        return self.cur.fetchone()
