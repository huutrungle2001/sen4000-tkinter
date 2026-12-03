import tkinter as tk
from tkinter import messagebox, ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Messagebox Demo")
        self.geometry("360x200")

        ttk.Button(self, text="Info", command=self.show_info).pack()
        ttk.Button(self, text="Error", command=self.show_error).pack()
        ttk.Button(self, text="Quit", command=self.ask_quit).pack()

    def show_info(self):
        messagebox.showinfo("Info", "Saved successfully!")

    def show_error(self):
        messagebox.showerror("Error", "Invalid input value.")

    def ask_quit(self):
        if messagebox.askyesno("Confirm", "Do you want to exit?"):
            self.destroy()


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
