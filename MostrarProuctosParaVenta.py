import tkinter as tk
from tkinter import ttk, messagebox
import pyodbc

class Mostrar:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Productos")

        self.tree = ttk.Treeview(self.ventana, columns=("Codigo", "Nombre", "Marca", "Cantidad","Precio"), show='headings')
        self.tree.heading("Codigo", text="Codigo")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Marca", text="Marca")
        self.tree.heading("Cantidad", text="Cantidad")
        self.tree.heading("Precio", text="Precio")

        self.tree.column("Codigo", width=150)
        self.tree.column("Nombre", width=200)
        self.tree.column("Marca", width=100)
        self.tree.column("Cantidad", width=100)
        self.tree.column("Precio", width=100)
        
        self.tree.pack(fill=tk.BOTH, expand=True)

        boton_acpetar = tk.Button(self.ventana, text="Aceptar", command=self.ventana.destroy)
        boton_acpetar.pack()

        try:
            self.connection = pyodbc.connect('DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            self.cursor = self.connection.cursor()
        except pyodbc.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: {e}")
            self.ventanaP.destroy()
            self.ven.deiconify()

        self.cargar_productos()

        self.ventana.mainloop()

    def cargar_productos(self):
        try:
            self.cursor.execute("SELECT * FROM Productos")
            productos = self.cursor.fetchall()
            if productos:
                for producto in productos:
                    self.tree.insert("", "end", text="", values=(producto[0], producto[1], producto[2], producto[3], producto[4]))
            else:
                messagebox.showinfo("Información", "No hay productos registrados en la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información de los productos: {e}")



