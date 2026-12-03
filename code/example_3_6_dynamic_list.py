import tkinter as tk
from tkinter import ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Dynamic Label List")
        self.geometry("420x320")
        self.notes = ["Buy milk", "Review Tkinter Frames", "Finish homework"]

        top_frame = ttk.Frame(self)
        top_frame.pack()
        self.note_entry = ttk.Entry(top_frame)
        self.note_entry.pack(side="left")

        ttk.Button(top_frame, text="Add", command=self.add_note).pack(side="left")
        ttk.Button(top_frame, text="Clear", command=self.clear_notes).pack(side="left")

        self.result_frame = ttk.Frame(self)
        self.result_frame.pack()
        self.render_notes()

    def render_notes(self):
        for widget in self.result_frame.winfo_children():
            widget.destroy()

        if not self.notes:
            ttk.Label(self.result_frame, text="No notes yet.").pack(anchor="w")
            return

        for idx, text in enumerate(self.notes, start=1):
            ttk.Label(self.result_frame, text=f"{idx}. {text}").pack(anchor="w")

    def add_note(self):
        text = self.note_entry.get().strip()
        if text:
            self.notes.append(text)
            self.note_entry.delete(0, tk.END)
            self.render_notes()

    def clear_notes(self):
        self.notes.clear()
        self.render_notes()


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
