import psycopg2
import tkinter as tk
from tkinter import messagebox


def add_item(cur,conn,btn_frame,listbox):

    item_name = tk.Entry(btn_frame)
    item_name.pack(side = tk.RIGHT)

    def add_list(item_name,cur, conn):
        add_str = f"INSERT INTO Mytable (name,is_complated) VALUES ('{item_name.get()}','False') "
        cur.execute(add_str)
        conn.commit()
        item_name.delete(0, tk.END)
        list_clean(cur, listbox)
    tk.Button(btn_frame, text="添加", command=lambda: add_list(item_name, cur,conn)).pack(side=tk.LEFT)

def list_clean(cur,listbox):
    listbox.delete(0, tk.END)
    cur.execute("SELECT * FROM Mytable")
    results = cur.fetchall()
    for row in results:
        listbox.insert(0, f"{row[0]} - {row[1]}")

def del_item(cur,conn,del_frame, listbox):

    item_name = tk.Entry(del_frame)
    item_name.pack(side=tk.RIGHT)

    def del_list(cur, conn):
        sel_str = f"SELECT * FROM Mytable WHERE name = '{item_name.get()}'"
        cur.execute(sel_str)
        result = cur.fetchone()
        if result == None:
            messagebox.showinfo("提示", "输入物品名称有误")
            item_name.delete(0, tk.END)
        else:
            del_str = f"DELETE FROM Mytable WHERE name = '{item_name.get()}'"
            cur.execute(del_str)
            conn.commit()
            item_name.delete(0, tk.END)
            list_clean(cur, listbox)
    tk.Button(del_frame, text="删除", command=lambda: del_list(cur, conn)).pack(side=tk.LEFT)

def display(cur,conn,list_frame):

    scrollbar = tk.Scrollbar(list_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    listbox = tk.Listbox(list_frame,
                         width=50,
                         height=15,
                         font=(12),
                         yscrollcommand=scrollbar.set)
    listbox.pack(side=tk.LEFT, fill=tk.BOTH)
    scrollbar.config(command=listbox.yview)

    sle_str = "SELECT * FROM Mytable"
    cur.execute(sle_str)
    result = cur.fetchall()
    for row in result:
        listbox.insert(0,f"{row[0]},{row[1]}")
    return listbox

# def change_item(cur,conn,row,root):
#
#     def update_list(cur,conn,row):
#         change_str = f"UPDATE Mytable SET is_complated = '{not row[1]}' WHERE name = '{row[0]}'"
#         cur.execute(change_str)
#         conn.commit()
#
#     tk.Checkbutton(root, text=f"{row[1]}",
#     onvalue='True', offvalue='False', height=5,width=20,command=lambda: update_list(cur,conn,row)).pack(side=tk.LEFT)
#

def change_item(cur,conn,del_frame, listbox):
    item_name = tk.Entry(del_frame)
    item_name.pack(side=tk.RIGHT)

    def del_list(cur, conn):
        sel_str = f"SELECT * FROM Mytable WHERE name = '{item_name.get()}'"
        cur.execute(sel_str)
        result = cur.fetchone()
        if result == None:
            messagebox.showinfo("提示", "输入物品名称有误")
            item_name.delete(0, tk.END)
        else:
            del_str = f"UPDATE Mytable SET is_complated = '{not result[1]}' WHERE name = '{result[0]}'"
            cur.execute(del_str)
            conn.commit()
            item_name.delete(0, tk.END)
            list_clean(cur, listbox)

    tk.Button(del_frame, text="改变状态", command=lambda: del_list(cur, conn)).pack(side=tk.LEFT)


def main():
    conn = psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="www123456",
        host="127.0.0.1",
        port="5432"
    )
    cur = conn.cursor()
    createstr = " CREATE TABLE IF NOT EXISTS Mytable(name varchar(100),is_complated boolean)"
    cur.execute(createstr)
    conn.commit()

    root = tk.Tk()
    root.title("原料库")
    root.geometry("450x300")

    btn_frame = tk.Frame(root)
    btn_frame.pack(side=tk.TOP, fill=tk.X)

    del_frame = tk.Frame(root)
    del_frame.pack(side=tk.TOP, fill=tk.X)

    chg_frame = tk.Frame(root)
    chg_frame.pack(side=tk.TOP, fill=tk.X)

    list_frame = tk.Frame(root)
    list_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True,pady=10, padx=10)

    listbox = display(cur,conn, list_frame)
    add_item(cur, conn,btn_frame , listbox)
    del_item(cur, conn, del_frame, listbox)
    change_item(cur, conn, chg_frame, listbox)

    root.mainloop()



if __name__ == "__main__":
    main()