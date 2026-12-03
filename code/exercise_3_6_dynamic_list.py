import tkinter as tk
from tkinter import ttk


# TODO 1: Tạo class App(tk.Tk):
# - Đặt title "Searchable Notes", geometry "440x320"
# - Khởi tạo self.notes = ["Learn pack and grid", "Build HomeScreen", "Practice Python loops"]
# - Tạo top_frame gồm self.search_entry, nút "Search" (gọi self.search_notes), nút "Show All"
# - Tạo self.result_frame và gọi self.render_list(self.notes)
# TODO 2: Viết method render_list(self, items):
# - Xóa widget cũ trong self.result_frame bằng winfo_children()
# - Nếu items rỗng thì in "No match found.", ngược lại in từng dòng bằng ttk.Label
# TODO 3: Viết method search_notes(self):
# - Lấy keyword từ self.search_entry.get().strip().lower()
# - Lọc các phần tử trong self.notes chứa keyword rồi gọi self.render_list(filtered)


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
