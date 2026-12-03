import tkinter as tk
from tkinter import messagebox, ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Task App")
        self.geometry("500x340")
        self.tasks = ["Read lecture notes", "Practice Tkinter"]

        self.current_frame = None
        self.show_welcome()

    def switch_frame(self, frame):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = frame
        self.current_frame.pack()

    def show_welcome(self):
        self.switch_frame(WelcomeScreen(self))

    def show_tasks(self):
        self.switch_frame(TaskScreen(self))


class WelcomeScreen(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        box = ttk.Frame(self)
        box.pack()
        ttk.Label(box, text="Welcome to Task Manager").pack()
        ttk.Label(box, text=f"Current tasks: {len(master.tasks)}").pack()
        ttk.Button(box, text="Open Tasks", command=master.show_tasks).pack()
        ttk.Button(box, text="Exit", command=master.destroy).pack()


class TaskScreen(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        ttk.Label(self, text="Your Tasks").pack()

        bar = ttk.Frame(self)
        bar.pack()
        self.task_entry = ttk.Entry(bar)
        self.task_entry.pack(side="left")
        ttk.Button(bar, text="Add", command=self.add_task).pack(side="left")
        ttk.Button(bar, text="Remove Last", command=self.remove_last).pack(side="left")
        ttk.Button(bar, text="Back", command=master.show_welcome).pack(side="left")

        self.result_frame = ttk.Frame(self)
        self.result_frame.pack()
        self.render_tasks()

    def render_tasks(self):
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        if not self.master.tasks:
            ttk.Label(self.result_frame, text="No tasks remaining.").pack(anchor="w")
            return
        for idx, task in enumerate(self.master.tasks, start=1):
            ttk.Label(self.result_frame, text=f"{idx}. {task}").pack(anchor="w")

    def add_task(self):
        text = self.task_entry.get().strip()
        if not text:
            messagebox.showerror("Error", "Task name cannot be empty.")
            return
        self.master.tasks.append(text)
        self.task_entry.delete(0, tk.END)
        self.render_tasks()

    def remove_last(self):
        if not self.master.tasks:
            messagebox.showinfo("Info", "Task list is already empty.")
            return
        self.master.tasks.pop()
        self.render_tasks()


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
