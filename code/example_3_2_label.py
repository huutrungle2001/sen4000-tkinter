import tkinter as tk
from tkinter import ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Label Example")
        self.geometry("360x200")

        self.status_label = ttk.Label(self, text="Status: Ready")
        self.status_label.pack()

        ttk.Button(self, text="Start", command=self.set_running).pack()

    def set_running(self):
        self.status_label.config(text="Status: Running...")


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
