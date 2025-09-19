import tkinter as tk
from tkinter import ttk

class ViewHelper:
    def __init__(self, root):
        self.root = root

    def criar_aba(self, notebook, titulo):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text=titulo)
        return frame

    def criar_label_entry(self, parent, label_text, row, column=0, **kwargs):
        label = tk.Label(parent, text=label_text)
        label.grid(row=row, column=column, padx=5, pady=5, sticky="w")
        entry = tk.Entry(parent, **kwargs)
        entry.grid(row=row, column=column + 1, padx=5, pady=5, sticky="ew")
        return entry

    def criar_botao(self, parent, text, command, row, column=0, **kwargs):
        button = tk.Button(parent, text=text, command=command, **kwargs)
        button.grid(row=row, column=column, padx=5, pady=5, sticky="ew")
        return button

    def criar_tabela(self, parent, colunas, row, column=0, **kwargs):
        tree = ttk.Treeview(parent, columns=colunas, show="headings", **kwargs)
        for col in colunas:
            tree.heading(col, text=col)
            tree.column(col, anchor="center")
        tree.grid(row=row, column=column, columnspan=len(colunas), padx=5, pady=5, sticky="nsew")
        return tree
