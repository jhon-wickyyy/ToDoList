import tkinter as tk


# from database2 import TodoModel # 假设你有这个库，为了演示我先注释掉

# 模拟一个简单的 Model 以便代码能运行
class TodoModel:
    def __init__(self):
        self.data = []

    def add_task(self, name):
        # 模拟 ID, Name, Completed
        self.data.append((len(self.data), name, False))

    def select_task(self):
        return self.data

    def del_task(self, name):
        self.data = [t for t in self.data if t[1] != name]

    def change_task(self, name):
        print(f"Update {name}")

    def select_one(self, name):
        pass


class TodoView():
    def __init__(self):
        self.root = tk.Tk()
        self.model = TodoModel()

        # 顶部添加栏
        self.top_frame = tk.Frame(self.root)
        self.top_frame.pack(side=tk.TOP, pady=5)

        self.add_entry = tk.Entry(self.top_frame)
        self.add_entry.pack(side=tk.LEFT)
        # 注意：Button.pack() 返回 None，必须分开写，否则 self.add_btn 是 None
        self.add_btn = tk.Button(self.top_frame, text="添加", command=self.add_task)
        self.add_btn.pack(side=tk.LEFT, padx=5)

        # --- 滚动区域搭建开始 ---
        self.canvas = tk.Canvas(self.root, bg="white")
        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)

        # 这个 Frame 是用来装所有待办事项的“大容器”
        self.scrollable_content = tk.Frame(self.canvas)

        # 关键修复 1：必须恢复这部分代码，用于监听容器大小变化来更新滚动范围
        self.scrollable_content.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        # 在画布上开个“窗户”显示这个 Frame
        self.canvas.create_window((0, 0), window=self.scrollable_content, anchor="nw")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        # 布局 Canvas 和 Scrollbar
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side="left", fill="both", expand=True)
        # --- 滚动区域搭建结束 ---

        self.re_load()  # 这里的参数不需要传 canvas，因为是类属性
        self.root.mainloop()

    def add_task(self):
        task_name = self.add_entry.get()
        if task_name:
            self.model.add_task(task_name)
            self.add_entry.delete(0, tk.END)
            self.re_load()  # 刷新界面

    def del_task(self, task_name):
        self.model.del_task(task_name)
        self.re_load()  # 刷新界面

    def change_task(self, task_name):
        self.model.change_task(task_name)
        self.re_load()

    # 关键修复 2：重构 re_load 方法
    def re_load(self):
        # 步骤 A: 清空旧内容
        # 遍历 scrollable_content 里的所有子组件（旧的行）并彻底销毁
        for widget in self.scrollable_content.winfo_children():
            widget.destroy()

        # 步骤 B: 读取数据
        tasks = self.model.select_task()

        # 步骤 C: 生成新内容
        for task in tasks:
            # 关键修复 3: 父容器必须是 self.scrollable_content，绝对不能是 self.canvas
            row_frame = tk.Frame(self.scrollable_content, pady=2)
            row_frame.pack(fill="x", expand=True)  # 这一行横向铺满

            # 显示内容
            tk.Label(row_frame, text=f"{task[1]}").pack(side=tk.LEFT, padx=10)

            # 按钮
            # 关键修复 4: lambda 闭包陷阱，需要 task=task 锁定变量
            tk.Button(row_frame, text="删除",
                      command=lambda t=task[1]: self.del_task(t)).pack(side=tk.RIGHT)
            tk.Button(row_frame, text="更改",
                      command=lambda t=task[1]: self.change_task(t)).pack(side=tk.RIGHT)


if __name__ == "__main__":
    app = TodoView()