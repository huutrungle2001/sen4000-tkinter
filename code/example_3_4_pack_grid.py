import tkinter as tk
from tkinter import ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Combining pack and grid")
        self.geometry("420x240")

        screen = FormScreen(self)
        screen.pack()


class FormScreen(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        ttk.Label(self, text="Login Form").pack()

        form_frame = ttk.Frame(self)
        form_frame.pack()

        ttk.Label(form_frame, text="Username:").grid(row=0, column=0)
        ttk.Entry(form_frame).grid(row=0, column=1)

        ttk.Label(form_frame, text="Password:").grid(row=1, column=0)
        ttk.Entry(form_frame).grid(row=1, column=1)

        ttk.Button(form_frame, text="Submit").grid(row=2, column=0, columnspan=2)

        bar_frame = ttk.Frame(self)
        bar_frame.pack()
        ttk.Button(bar_frame, text="Back").pack(side="left")
        ttk.Button(bar_frame, text="Exit", command=master.destroy).pack(side="left")


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
