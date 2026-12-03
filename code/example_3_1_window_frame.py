import tkinter as tk
from tkinter import ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Window and Frame")
        self.geometry("400x250")

        box = ttk.Frame(self)
        ttk.Label(box, text="Inside a ttk.Frame").pack()
        box.pack()


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
