import tkinter as tk
from tkinter import ttk
from view_helper import ViewHelper

# Importando os controllers
from controllers.area_controller import AreaController
from controllers.cargo_controller import CargoController
from controllers.tipo_epi_controller import TipoEpiController
from controllers.epi_controller import EpiController
from controllers.funcionario_controller import FuncionarioController
from controllers.coleta_dados_controller import ColetaDadosController


class MainApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Controle de EPIs")
        self.root.geometry("800x600")

        self.view = ViewHelper(self.root)

        # Criando as abas
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True)

        # Instanciando os controllers
        self.area_controller = AreaController(self.view)
        self.cargo_controller = CargoController(self.view)
        self.tipo_epi_controller = TipoEpiController(self.view)
        self.epi_controller = EpiController(self.view)
        self.funcionario_controller = FuncionarioController(self.view)
        self.coleta_controller = ColetaDadosController(self.view)

        # Criando as abas
        self.create_area_tab()
        self.create_cargo_tab()
        self.create_tipo_epi_tab()
        self.create_epi_tab()
        self.create_funcionario_tab()
        self.create_coleta_tab()

    # ---------------------------
    # Abas
    # ---------------------------
    def create_area_tab(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Áreas")

        entry = ttk.Entry(frame)
        entry.pack(pady=5)

        btn = ttk.Button(
            frame, text="Cadastrar",
            command=lambda: self.area_controller.cadastrar_area(entry.get())
        )
        btn.pack(pady=5)

        listbox = tk.Listbox(frame, width=50)
        listbox.pack(pady=5)

        def atualizar():
            listbox.delete(0, tk.END)
            for area in self.area_controller.listar_areas():
                listbox.insert(tk.END, str(area))

        btn_atualizar = ttk.Button(frame, text="Atualizar Lista", command=atualizar)
        btn_atualizar.pack(pady=5)

    def create_cargo_tab(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Cargos")

        entry = ttk.Entry(frame)
        entry.pack(pady=5)

        btn = ttk.Button(
            frame, text="Cadastrar",
            command=lambda: self.cargo_controller.cadastrar_cargo(entry.get())
        )
        btn.pack(pady=5)

        listbox = tk.Listbox(frame, width=50)
        listbox.pack(pady=5)

        def atualizar():
            listbox.delete(0, tk.END)
            for cargo in self.cargo_controller.listar_cargos():
                listbox.insert(tk.END, str(cargo))

        btn_atualizar = ttk.Button(frame, text="Atualizar Lista", command=atualizar)
        btn_atualizar.pack(pady=5)

    def create_tipo_epi_tab(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Tipos de EPI")

        entry = ttk.Entry(frame)
        entry.pack(pady=5)

        btn = ttk.Button(
            frame, text="Cadastrar",
            command=lambda: self.tipo_epi_controller.cadastrar_tipo_epi(entry.get())
        )
        btn.pack(pady=5)

        listbox = tk.Listbox(frame, width=50)
        listbox.pack(pady=5)

        def atualizar():
            listbox.delete(0, tk.END)
            for tipo in self.tipo_epi_controller.listar_tipos_epi():
                listbox.insert(tk.END, str(tipo))

        btn_atualizar = ttk.Button(frame, text="Atualizar Lista", command=atualizar)
        btn_atualizar.pack(pady=5)

    def create_epi_tab(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="EPIs")

        entry_nome = ttk.Entry(frame)
        entry_nome.insert(0, "Nome do EPI")
        entry_nome.pack(pady=5)

        entry_ca = ttk.Entry(frame)
        entry_ca.insert(0, "CA")
        entry_ca.pack(pady=5)

        entry_validade = ttk.Entry(frame)
        entry_validade.insert(0, "Validade (YYYY-MM-DD)")
        entry_validade.pack(pady=5)

        entry_tipo_id = ttk.Entry(frame)
        entry_tipo_id.insert(0, "ID do Tipo de EPI")
        entry_tipo_id.pack(pady=5)

        btn = ttk.Button(
            frame, text="Cadastrar",
            command=lambda: self.epi_controller.cadastrar_epi(
                entry_nome.get(), entry_ca.get(), entry_validade.get()
            )
        )
        btn.pack(pady=5)

        listbox = tk.Listbox(frame, width=70)
        listbox.pack(pady=5)

        def atualizar():
            listbox.delete(0, tk.END)
            for epi in self.epi_controller.listar_epis():
                listbox.insert(tk.END, str(epi))

        btn_atualizar = ttk.Button(frame, text="Atualizar Lista", command=atualizar)
        btn_atualizar.pack(pady=5)

    def create_funcionario_tab(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Funcionários")

        entry_nome = ttk.Entry(frame)
        entry_nome.insert(0, "Nome do Funcionário")
        entry_nome.pack(pady=5)

        entry_cargo = ttk.Entry(frame)
        entry_cargo.insert(0, "ID do Cargo")
        entry_cargo.pack(pady=5)

        entry_area = ttk.Entry(frame)
        entry_area.insert(0, "ID da Área")
        entry_area.pack(pady=5)

        btn = ttk.Button(
            frame, text="Cadastrar",
            command=lambda: self.funcionario_controller.cadastrar_funcionario(
                entry_nome.get(), entry_cargo.get(), entry_area.get()
            )
        )
        btn.pack(pady=5)

        listbox = tk.Listbox(frame, width=70)
        listbox.pack(pady=5)

        def atualizar():
            listbox.delete(0, tk.END)
            for f in self.funcionario_controller.listar_funcionarios():
                listbox.insert(tk.END, str(f))

        btn_atualizar = ttk.Button(frame, text="Atualizar Lista", command=atualizar)
        btn_atualizar.pack(pady=5)

    def create_coleta_tab(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Coletas")

        entry_func = ttk.Entry(frame)
        entry_func.insert(0, "ID do Funcionário")
        entry_func.pack(pady=5)

        entry_epi = ttk.Entry(frame)
        entry_epi.insert(0, "ID do EPI")
        entry_epi.pack(pady=5)

        entry_data_entrega = ttk.Entry(frame)
        entry_data_entrega.insert(0, "Data de Entrega (YYYY-MM-DD)")
        entry_data_entrega.pack(pady=5)

        entry_data_devolucao = ttk.Entry(frame)
        entry_data_devolucao.insert(0, "Data de Devolução (opcional)")
        entry_data_devolucao.pack(pady=5)

        btn = ttk.Button(
            frame, text="Cadastrar",
            command=lambda: self.coleta_controller.cadastrar_coleta(
                entry_func.get(), entry_epi.get(), entry_data_entrega.get(), entry_data_devolucao.get()
            )
        )
        btn.pack(pady=5)

        listbox = tk.Listbox(frame, width=80)
        listbox.pack(pady=5)

        def atualizar():
            listbox.delete(0, tk.END)
            for c in self.coleta_controller.listar_coletas():
                listbox.insert(tk.END, str(c))

        btn_atualizar = ttk.Button(frame, text="Atualizar Lista", command=atualizar)
        btn_atualizar.pack(pady=5)


if __name__ == "__main__":
    root = tk.Tk()
    app = MainApplication(root)
    root.mainloop()
