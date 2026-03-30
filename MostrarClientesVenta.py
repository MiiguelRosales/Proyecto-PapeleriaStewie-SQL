import tkinter as tk
from tkinter import ttk, messagebox
import pyodbc

class MostrarC:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Clientes")

        self.tree = ttk.Treeview(self.ventana, columns=("Codigo", "Cliente", "Apellido"), show='headings')
        self.tree.heading("Codigo", text="Codigo")
        self.tree.heading("Cliente", text="Cliente")
        self.tree.heading("Apellido", text="Apellido")

        self.tree.column("Codigo", width=150)
        self.tree.column("Cliente", width=200)
        self.tree.column("Apellido", width=100)

        self.tree.pack(fill=tk.BOTH, expand=True)

        boton_acpetar = tk.Button(self.ventana, text="Aceptar", command=self.ventana.destroy)
        boton_acpetar.pack()

        try:
            self.connection = pyodbc.connect(
                'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            self.cursor = self.connection.cursor()
        except pyodbc.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: {e}")
            self.ventanaP.destroy()
            self.ven.deiconify()

        self.cargar_clientes()

        self.ventana.mainloop()

    def cargar_clientes(self):
        try:
            self.cursor.execute("SELECT * FROM Clientes")
            clientes = self.cursor.fetchall()
            if clientes:
                for producto in clientes:
                    self.tree.insert("", "end", text="", values=(producto[0], producto[1], producto[2]))
            else:
                messagebox.showinfo("Información", "No hay clientes registrados en la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información de los clientes: {e}")

