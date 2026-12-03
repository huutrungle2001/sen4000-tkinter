import tkinter as tk
from tkinter import ttk


# TODO 1: Tạo class App(tk.Tk):
# - Trong __init__(self), đặt title "Double Number", geometry "380x220"
# - Tạo self.num_entry (ttk.Entry), self.result_label ("Result: -"), và nút "Calculate x2"
# TODO 2: Viết method calculate_double(self):
# - Đọc chuỗi từ self.num_entry.get(), dùng try/except ValueError để ép float()
# - Nếu hợp lệ thì nhân 2, hiện kết quả lên self.result_label và xóa ô nhập bằng .delete(0, tk.END)
# - Nếu lỗi định dạng thì hiện thông báo lỗi lên self.result_label


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
