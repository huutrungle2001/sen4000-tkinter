import tkinter as tk
from tkinter import ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Entry and Button")
        self.geometry("400x220")

        self.name_entry = ttk.Entry(self)
        self.name_entry.pack()

        self.output_label = ttk.Label(self, text="")
        self.output_label.pack()

        ttk.Button(self, text="Say Hello", command=lambda: self.greet("Hello")).pack()
        ttk.Button(
            self, text="Say Welcome", command=lambda: self.greet("Welcome")
        ).pack()

    def greet(self, prefix):
        name = self.name_entry.get().strip()
        if name:
            self.output_label.config(text=f"{prefix}, {name}!")
            self.name_entry.delete(0, tk.END)
        else:
            self.output_label.config(text="Please enter a name.")


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
