from tkinter import ttk

from app.config import WINDOW_BG


def configure_styles(root) -> None:
    root.configure(bg=WINDOW_BG)
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure(".", background=WINDOW_BG, foreground="#000000")
    style.configure("TFrame", background=WINDOW_BG)
    style.configure("TLabelframe", background=WINDOW_BG, foreground="#000000")
    style.configure("TLabelframe.Label", background=WINDOW_BG, foreground="#000000")
    style.configure("TLabel", background=WINDOW_BG, foreground="#000000")
    style.configure("TButton", padding=(10, 8), foreground="#000000")
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
