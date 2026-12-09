"""Simple Tkinter app with five tabs, each showing Hello World."""

import tkinter as tk
from tkinter import ttk


class HelloWorldApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hello World Tabs")
        self.geometry("480x280")

        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill="both", padx=8, pady=8)

        for name in ("Tab 1", "Tab 2", "Tab 3", "Tab 4", "Tab 5"):
            frame = ttk.Frame(notebook)
            label = ttk.Label(frame, text="Hello World", font=("Helvetica", 22))
            label.pack(expand=True)
            notebook.add(frame, text=name)


if __name__ == "__main__":
    HelloWorldApp().mainloop()
