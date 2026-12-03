import tkinter as tk
from tkinter import ttk


# TODO 1: Tạo class App(tk.Tk):
# - Trong __init__(self), gọi super().__init__()
# - Đặt tiêu đề "My First App" và kích thước "450x300"
# - Tạo 2 ttk.Frame con (header_frame và body_frame) gắn vào self
# - Đặt 1 ttk.Label vào mỗi frame và gọi .pack() cho cả frame lẫn label


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
