import tkinter as tk
from database2 import TodoModel

class TodoView():
    def __init__(self):
        self.root = tk.Tk()
        self.model = TodoModel()

        self.frame = tk.Frame(self.root)
        self.frame.pack(side="top", fill="both", expand=True)
        self.add_entry = tk.Entry(self.frame)
        self.add_entry.pack(side=tk.LEFT,)
        self.add_btn = tk.Button(self.frame, text="添加",command = self.add_task).pack(side=tk.LEFT)

        self.canvas = tk.Canvas(self.root,bg="white")
        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.scrollable_content = tk.Frame(self.canvas)
        self.scrollable_content.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas.create_window((0, 0), window=self.scrollable_content, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.re_load()
        self.root.mainloop()


    def add_task(self):
        task = self.add_entry.get()
        if task:
            self.model.add_task(task)
            self.add_entry.delete(0, tk.END)
            self.re_load()

    def del_task(self,task):
        self.model.del_task(task)
        self.re_load()

    def change_task(self,task):
        self.model.change_task(task)
        self.re_load()

    def change_view(self,task,btn):
        if task == True:
            result = "已完成"
            btn.config(fg = "green")
        elif task == False:
            result = "未完成"
            btn.config(fg="red")
        return result

    def get_task(self):
        task = self.model.select_one(self.add_entry.get())
        return task

    def re_load(self):
        for widget in self.scrollable_content.winfo_children():
            widget.destroy()

        tasks = self.model.select_task()

        for task in tasks:
            list_frame = tk.Frame(self.scrollable_content)
            list_frame.pack()
            tk.Label(list_frame, text=f"{task[0]},{task[1]},").pack(side=tk.LEFT)
            tk.Button(list_frame, text="删除", command=lambda t=task[1]: self.del_task(t)).pack(side=tk.RIGHT)
            change_btn = tk.Button(list_frame, )
            change_btn.config(text=f"{self.change_view(task[2],change_btn)}", command=lambda t=task[1]: self.change_task(t))
            change_btn.pack(side=tk.RIGHT)

