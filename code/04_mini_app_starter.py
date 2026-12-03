import tkinter as tk
from tkinter import messagebox, ttk


# TODO 1: Tạo class App(tk.Tk):
# - Đặt title "Simple Task App", geometry "500x340"
# - Khởi tạo self.tasks = ["Read lecture notes", "Practice Tkinter"] và self.current_frame = None
# - Viết các method switch_frame(self, frame), show_welcome(self), show_tasks(self)
# - Gọi self.show_welcome() khi khởi tạo

# TODO 2: Tạo class WelcomeScreen(ttk.Frame):
# - Hiển thị Label chào mừng, nút "Open Tasks" (gọi master.show_tasks) và nút "Exit" (gọi master.destroy)

# TODO 3: Tạo class TaskScreen(ttk.Frame):
# - Tạo thanh nhập task gồm Entry + nút "Add", nút "Remove Last" (dùng .pop() và báo messagebox nếu rỗng), nút "Back"
# - Tạo self.result_frame và các method render_tasks(self), add_task(self), remove_last(self)


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
