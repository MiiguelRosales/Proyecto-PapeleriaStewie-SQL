import pyodbc
import tkinter as tk
from tkinter import ttk, messagebox
import decimal

class MostrarVenta:
    
    def __init__(self, ventana):
        self.vent = ventana
        self.ventana = tk.Toplevel()
        self.ventana.title("Mostrar Ventas")
        self.ventana.geometry("800x400")
        self.ventana.config(bg="#F4F6F7")

        self.crear_interfaz()
        self.cargar_datos()

    def crear_interfaz(self):
        self.tree = ttk.Treeview(self.ventana, columns=("No_Venta", "No_de_Control", "Clave_cliente", "Codigo_Producto", "Fecha_Venta", "Cantidad", "Precio_Unitario", "Total_Venta"), show='headings')
        self.tree.heading("No_Venta", text="No Venta")
        self.tree.heading("No_de_Control", text="No de Control")
        self.tree.heading("Clave_cliente", text="Clave cliente")
        self.tree.heading("Codigo_Producto", text="Codigo Producto")
        self.tree.heading("Fecha_Venta", text="Fecha Venta")
        self.tree.heading("Cantidad", text="Cantidad")
        self.tree.heading("Precio_Unitario", text="Precio Unitario")
        self.tree.heading("Total_Venta", text="Total Venta")

        self.tree.column("No_Venta", width=100, anchor='center')
        self.tree.column("No_de_Control", width=100, anchor='center')
        self.tree.column("Clave_cliente", width=100, anchor='center')
        self.tree.column("Codigo_Producto", width=100, anchor='center')
        self.tree.column("Fecha_Venta", width=100, anchor='center')
        self.tree.column("Cantidad", width=100, anchor='center')
        self.tree.column("Precio_Unitario", width=100, anchor='center')
        self.tree.column("Total_Venta", width=100, anchor='center')

        self.tree.pack(fill=tk.BOTH, expand=True)

        salir_button = tk.Button(self.ventana, text="Salir", command=self.salir, bg="#E74C3C", fg="#ECF0F1", font=("Arial", 12, "bold"))
        salir_button.pack(pady=10)

    def cargar_datos(self):
        try:
            conector = pyodbc.connect('DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            cursor = conector.cursor()
            cursor.execute("SELECT * FROM Venta")
            rows = cursor.fetchall()

            for i in rows:
                row_data = [str(item).strip("'") if isinstance(item, str) else float(item) if isinstance(item, decimal.Decimal) else item for item in i]
                self.tree.insert("", tk.END, values=row_data)

            conector.close()
        except pyodbc.Error as e:
            messagebox.showerror("Error de Base de Datos", f"No se pudo recuperar los datos de la base de datos: {e}")

    def salir(self):
        self.ventana.destroy()

