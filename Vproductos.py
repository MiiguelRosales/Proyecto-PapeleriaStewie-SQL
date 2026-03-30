from cProfile import label
import tkinter as tk
from turtle import st
import pyodbc
from tkinter import E, messagebox, ttk

class Productos:
    def __init__(self, ventana,puesto):
        self.ven = ventana
        self.puesto2=puesto
        self.ventanaP = tk.Tk()
        self.ventanaP.title("Papeleria Stewie")
        self.ventanaP.geometry("700x700+600+30")
        self.ventanaP.config(bg="#283747")

        try:
            self.connection = pyodbc.connect(
                'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            self.cursor = self.connection.cursor()

        except pyodbc.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: {e}")
            self.ventanaP.destroy()
            self.ven.deiconify()

        self.crear_titulo()
        self.crear_widgets()

        boton_salir = tk.Button(self.ventanaP, text="Salir", cursor="hand2", command=self.salir, bg="#E74C3C", fg="#ECF0F1", font=("Arial", 14, "bold"))
        boton_salir.place(relx=0.5, rely=0.9, anchor=tk.CENTER)



        self.ventanaP.mainloop()

    def crear_titulo(self):
        marco_titulo = tk.Frame(self.ventanaP, bg="#34495E", bd=2, relief=tk.SUNKEN)
        marco_titulo.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        titulo = tk.Label(marco_titulo, text="Productos", font=("Arial", 28, "bold"), bg="#34495E", fg="#ECF0F1")
        titulo.pack(padx=20, pady=10)
    
    def salir(self):
        self.ventanaP.destroy()
        self.ven.deiconify()
    
    def crear_widgets(self):

        label_productos = tk.Label(self.ventanaP, text="Codigo del Producto", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_productos.place(relx=0.15, rely=0.225, anchor=tk.CENTER)
        self.entry_productos = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_productos.place(relx=0.5, rely=0.225, anchor=tk.CENTER)

        label_nombre = tk.Label(self.ventanaP, text="Nombre del Producto", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_nombre.place(relx=0.15, rely=0.325, anchor=tk.CENTER)
        self.entry_nombre = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_nombre.place(relx=0.5, rely=0.325, anchor=tk.CENTER)

        label_marca = tk.Label(self.ventanaP, text="Marca", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_marca.place(relx=0.15, rely=0.425, anchor=tk.CENTER)
        self.entry_marca = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_marca.place(relx=0.5, rely=0.425, anchor=tk.CENTER)

        label_cantidad = tk.Label(self.ventanaP, text="Cantidad", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_cantidad.place(relx=0.15, rely=0.525, anchor=tk.CENTER)
        self.entry_cantidad = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_cantidad.place(relx=0.5, rely=0.525, anchor=tk.CENTER)

        label_precio = tk.Label(self.ventanaP, text="Precio", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_precio.place(relx=0.15, rely=0.625, anchor=tk.CENTER)
        self.entry_precio = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_precio.place(relx=0.5, rely=0.625, anchor=tk.CENTER)

        label_stock_minimo = tk.Label(self.ventanaP, text="Stock Minimo", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_stock_minimo.place(relx=0.15, rely=0.725, anchor=tk.CENTER)
        self.entry_stock_minimo = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_stock_minimo.place(relx=0.5, rely=0.725, anchor=tk.CENTER)

        boton_agregar = tk.Button(self.ventanaP, text="Agregar", cursor="hand2", command=self.agregar_productos, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar.place(relx=0.3, rely=0.8, anchor=tk.CENTER)

        boton_buscar = tk.Button(self.ventanaP, text="Buscar", cursor="hand2", command=self.buscar_productos, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_buscar.place(relx=0.3, rely=0.95, anchor=tk.CENTER)

        boton_mostrar = tk.Button(self.ventanaP, text="Mostrar", cursor="hand2", command=self.mostrar_productos, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_mostrar.place(relx=0.5, rely=0.8, anchor=tk.CENTER)

        boton_modificar = tk.Button(self.ventanaP, text="Modificar", cursor="hand2", command=self.modificar_productos, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_modificar.place(relx=0.7, rely=0.8, anchor=tk.CENTER)

        boton_eliminar = tk.Button(self.ventanaP, text="Eliminar", cursor="hand2", command=self.eliminar_productos, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_eliminar.place(relx=0.7, rely=0.95, anchor=tk.CENTER)

        boton_ayuda= tk.Button(self.ventanaP, text="?", cursor="hand2", command=self.ayuda, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_ayuda.place(relx=0.922, rely=0.0550, anchor=tk.CENTER)

        if self.puesto2=="Cajero":
            boton_agregar.config(state="disabled")
            boton_modificar.config(state="disabled")
            boton_eliminar.config(state="disabled")
        

    def ayuda(self):
        messagebox.showinfo("Ayuda", "Codigo de Producto:[ PROD001 ]\nNombre del Producto:[ Lapiz ] \n Marca:[ BIC ]\nCantidad:[ 10 ]\nPrecio:[ 50 ] o [ 50.00 ]\nStock Minimo:[ 10 ]\n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")

        

    def buscar_productos(self):
        try:
            self.cursor.execute("SELECT * FROM Productos")
            productos = self.cursor.fetchall()
            info_productos = ""
            for producto in productos:
                info_productos += f"Codigo_Producto: {producto[0]}\nNombre: {producto[1]}\nMarca: {producto[2]}\nCantidad: {producto[3]}\nPrecio: {producto[4]}\nStock Minimo: {producto[5]}\n\n"
            messagebox.showinfo("Información de Productos", info_productos)

        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información de los productos: {e}")


    def agregar_productos(self):
        codigo = self.entry_productos.get()
        nombre = self.entry_nombre.get()
        marca = self.entry_marca.get()
        cantidad = self.entry_cantidad.get()
        precio = self.entry_precio.get()
        stock_minimos = self.entry_stock_minimo.get()

        try:
            if not codigo or not nombre or not marca or not cantidad or not precio or not stock_minimos:
                messagebox.showerror("Error", "Por favor, rellena todos los campos.")
                return
            else:
                self.cursor.execute("INSERT INTO Productos (Codigo_Producto, Nombre, Marca, Cantidad, Precio, stok_minimo) VALUES (?, ?, ?, ?, ?, ?)", (codigo, nombre, marca, cantidad, precio, stock_minimos))
                self.connection.commit()
                messagebox.showinfo("Éxito", "Producto agregado correctamente a la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el producto a la base de datos: {e}")

    def mostrar_productos(self):
        codigo = self.entry_productos.get()
        try:
            self.cursor.execute("SELECT * FROM Productos WHERE Codigo_Producto = ?", (codigo))
            producto = self.cursor.fetchone()
            if producto:
                messagebox.showinfo("Información de Producto", f"Codigo_Producto: {producto[0]}\nNombre: {producto[1]}\nMarca: {producto[2]}\nCantidad: {producto[3]}\nPrecio: {producto[4]} Stock Minimo: {producto[5]}")
            else:
                messagebox.showinfo("Información", "No se encontró el producto con el código proporcionado.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información del producto: {e}")

    def eliminar_productos(self):
        codigo = self.entry_productos.get()
        try:
            if not codigo:
                messagebox.showerror("Error", "Por favor, ingresa el código del producto a eliminar.")
                return
            else:
                self.cursor.execute("DELETE FROM Productos WHERE Codigo_Producto = ?", (codigo,))
                self.connection.commit()
                messagebox.showinfo("Éxito", "Producto eliminado correctamente de la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo eliminar el producto de la base de datos: {e}")

    def modificar_productos(self):
        codigo = self.entry_productos.get()
        nombre = self.entry_nombre.get()
        marca = self.entry_marca.get()
        cantidad = self.entry_cantidad.get()
        precio = self.entry_precio.get()
        stock_minimo = self.entry_stock_minimo.get()

        try:
            if not codigo or not nombre or not marca or not cantidad or not precio or not stock_minimo:
                messagebox.showerror("Error", "Por favor, rellena todos los campos.")
                return
            else:
                self.cursor.execute("UPDATE Productos SET Nombre = ?, Marca = ?, Cantidad = ?, Precio = ?, stok_minimo = ? WHERE Codigo_Producto = ?", (nombre, marca, cantidad, precio, stock_minimo, codigo))
                self.connection.commit()
                messagebox.showinfo("Éxito", "Datos del producto actualizados correctamente en la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo actualizar los datos del producto en la base de datos: {e}")


