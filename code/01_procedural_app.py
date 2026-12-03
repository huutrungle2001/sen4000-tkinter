import tkinter as tk
from tkinter import ttk


def switch_frame(state, new_frame):
    if state["current_frame"] is not None:
        state["current_frame"].destroy()
    state["current_frame"] = new_frame
    state["current_frame"].pack()


def show_home(root, state):
    frame = ttk.Frame(root)
    ttk.Label(frame, text=f"Home Screen - Hello {state['username']}").pack()
    ttk.Button(
        frame, text="Go to Settings", command=lambda: show_settings(root, state)
    ).pack()
    ttk.Button(frame, text="Exit", command=root.destroy).pack()
    switch_frame(state, frame)


def save_name(root, state, name_entry):
    new_name = name_entry.get().strip()
    if new_name:
        state["username"] = new_name
    show_home(root, state)


def show_settings(root, state):
    frame = ttk.Frame(root)
    ttk.Label(frame, text="Settings Screen").pack()
    name_entry = ttk.Entry(frame)
    name_entry.insert(0, state["username"])
    name_entry.pack()

    ttk.Button(
        frame, text="Save & Back", command=lambda: save_name(root, state, name_entry)
    ).pack()
    ttk.Button(frame, text="Cancel", command=lambda: show_home(root, state)).pack()
    switch_frame(state, frame)


def main():
    root = tk.Tk()
    root.title("Procedure")
    root.geometry("480x300")

    state = {"current_frame": None, "username": "Student"}
    show_home(root, state)
    root.mainloop()


if __name__ == "__main__":
    main()
