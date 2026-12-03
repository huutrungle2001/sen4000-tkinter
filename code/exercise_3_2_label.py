import tkinter as tk
from tkinter import ttk


# TODO 1: Tạo class App(tk.Tk):
# - Trong __init__(self), đặt title "Counter Label", geometry "360x200"
# - Tạo self.count = 0 và self.count_label hiển thị "Count: 0"
# - Tạo 2 nút "+1" (gọi self.increase) và "Reset" (gọi self.reset)
# TODO 2: Viết method increase(self) tăng self.count lên 1 và cập nhật self.count_label bằng .config(...)
# TODO 3: Viết method reset(self) đưa self.count về 0 và cập nhật lại self.count_label


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
