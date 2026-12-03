import tkinter as tk
from tkinter import ttk


# TODO 1: Tạo class App(tk.Tk):
# - Đặt title "Profile Form", geometry "420x260"
# - Khởi tạo ProfileScreen(self) và gọi .pack()

# TODO 2: Tạo class ProfileScreen(ttk.Frame):
# - Trong __init__(self, master), gọi super().__init__(master)
# - Thêm tiêu đề "Student Profile" dùng .pack() trực tiếp lên self
# - Tạo form_frame = ttk.Frame(self), dùng .grid() xếp 3 dòng:
#   "Full Name:", "Email:", "Major:" (mỗi dòng gồm Label ở cột 0 và Entry ở cột 1)
# - Tạo action_frame = ttk.Frame(self), xếp 2 nút "Save" và "Clear" nằm ngang (side="left")


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
