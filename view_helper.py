from tkinter import messagebox

class ViewHelper:
    @staticmethod
    def show_info(msg):
        messagebox.showinfo("Sucesso", msg)

    @staticmethod
    def show_error(msg):
        messagebox.showerror("Erro", msg)
