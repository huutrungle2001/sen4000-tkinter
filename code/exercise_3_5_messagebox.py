import tkinter as tk
from tkinter import messagebox, ttk


# TODO 1: Tạo class App(tk.Tk):
# - Đặt title "Age Validator", geometry "360x200"
# - Tạo Label "Enter your age:", self.age_entry (ttk.Entry), và nút "Check"
# TODO 2: Viết method check_age(self):
# - Lấy self.age_entry.get().strip(), ép int trong try/except ValueError
# - Nếu không phải số hoặc age < 0 -> gọi messagebox.showerror(...)
# - Nếu hợp lệ -> gọi messagebox.showinfo(...)


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
