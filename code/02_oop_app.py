import tkinter as tk
from tkinter import ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("OOP")
        self.geometry("480x300")
        self.username = "Student"

        self.current_frame = None
        self.show_home()

    def switch_frame(self, frame):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = frame
        self.current_frame.pack()

    def show_home(self):
        self.switch_frame(HomeScreen(self))

    def show_settings(self):
        self.switch_frame(SettingsScreen(self))


class HomeScreen(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        ttk.Label(self, text=f"Home Screen - Hello {master.username}").pack()
        ttk.Button(self, text="Go to Settings", command=master.show_settings).pack()
        ttk.Button(self, text="Exit", command=master.destroy).pack()


class SettingsScreen(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        ttk.Label(self, text="Settings Screen").pack()
        self.name_entry = ttk.Entry(self)
        self.name_entry.insert(0, master.username)
        self.name_entry.pack()

        ttk.Button(self, text="Save & Back", command=self.save_name).pack()
        ttk.Button(self, text="Cancel", command=master.show_home).pack()

    def save_name(self):
        new_name = self.name_entry.get().strip()
        if new_name:
            self.master.username = new_name
        self.master.show_home()


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
