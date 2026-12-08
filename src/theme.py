from tkinter import ttk

FOND = "#E8EEF9"
BLEU = "#2F5DA8"

def appliquer_theme(root):
    root.configure(bg=FOND)
    s = ttk.Style(root)
    s.theme_use("clam")
    s.configure(".", background=FOND, font=("Segoe UI", 10))
    s.configure("TLabelframe.Label", foreground=BLEU,
                font=("Segoe UI", 11, "bold"))
    s.configure("TButton", background=BLEU, foreground="white", padding=6)
    s.map("TButton", background=[("active", "#1E3F75")])
    s.configure("TEntry", fieldbackground="white")
    s.configure("Treeview", background="white",
                fieldbackground="white", rowheight=28)
    s.configure("Treeview.Heading", background=BLEU, foreground="white")
    s.map("Treeview.Heading", background=[("active", BLEU)])