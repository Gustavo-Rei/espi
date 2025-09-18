import tkinter as tk
from tkinter import ttk
from controllers.area_controller import AreaController
from view_helper import ViewHelper

class MainApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("ESPI")
        self.root.geometry("720x720")
        self.bg_color = "#f0f8ff"

        # Controller
        self.area_controller = AreaController(ViewHelper)

        # Notebook
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Abas
        self.create_area_tab()

    def create_area_tab(self):
        tab = ttk.Frame(self.notebook)
        tab.configure(style='Card.TFrame')
        self.notebook.add(tab, text="Áreas")

        tk.Label(tab, text="Nome da Área:", bg=self.bg_color).grid(row=0, column=0, padx=10, pady=10)
        self.area_entry = tk.Entry(tab, width=30)
        self.area_entry.grid(row=0, column=1, padx=10, pady=10)

        cadastro_btn = tk.Button(
            tab,
            text="Cadastrar Área",
            command=self.cadastrar_area,
            bg="#4CAF50", fg="white"
        )
        cadastro_btn.grid(row=0, column=2, padx=10, pady=10)

        columns = ("ID", "Nome")
        self.area_tree = ttk.Treeview(tab, columns=columns, show='headings')
        self.area_tree.heading("ID", text="ID")
        self.area_tree.heading("Nome", text="Nome")
        self.area_tree.column("ID", width=50)
        self.area_tree.column("Nome", width=200)
        self.area_tree.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky='nsew')

        self.update_area_list()

    def cadastrar_area(self):
        nome = self.area_entry.get()
        if self.area_controller.cadastrar_area(nome):
            self.area_entry.delete(0, tk.END)
            self.update_area_list()

    def update_area_list(self):
        for item in self.area_tree.get_children():
            self.area_tree.delete(item)

        areas = self.area_controller.listar_areas()
        for area in areas:
            self.area_tree.insert("", tk.END, values=(area['id_area'], area['nome_area']))

if __name__ == "__main__":
    root = tk.Tk()
    app = MainApplication(root)
    root.mainloop()
