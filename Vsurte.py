import tkinter as tk
import pyodbc
from tkinter import messagebox, simpledialog

class Surte:
    def __init__(self, ventana):
        self.ven = ventana
        self.ventanaP = tk.Toplevel()
        self.ventanaP.title("Papelería Stewie")
        self.ventanaP.geometry("700x700+600+30")
        self.ventanaP.config(bg="#283747")

        try:
            self.connection = pyodbc.connect(
                'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            self.cursor = self.connection.cursor()

        except pyodbc.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: {e}")
            self.ventanaP.destroy()

        self.crear_titulo()
        self.crear_widgets()
        
        boton_salir = tk.Button(self.ventanaP, text="Salir", cursor="hand2", command=self.salir, bg="#E74C3C", fg="#ECF0F1", font=("Arial", 14, "bold"))
        boton_salir.place(relx=0.5, rely=0.9, anchor=tk.CENTER)

        self.ventanaP.mainloop()

    def crear_titulo(self):
        marco_titulo = tk.Frame(self.ventanaP, bg="#34495E", bd=2, relief=tk.SUNKEN)
        marco_titulo.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        titulo = tk.Label(marco_titulo, text="Surte", font=("Arial", 28, "bold"), bg="#34495E", fg="#ECF0F1")
        titulo.pack(padx=20, pady=10)
    
    def crear_widgets(self):
        frame_entradas = tk.Frame(self.ventanaP, bg="#283747")
        frame_entradas.place(relx=0.5, rely=0.3, anchor=tk.CENTER)

        label_nombre = tk.Label(frame_entradas, text="Nombre del producto", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_nombre.grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.entry_nombre = tk.Entry(frame_entradas)
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=5)

        label_cantidad = tk.Label(frame_entradas, text="Cantidad", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_cantidad.grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.entry_cantidad = tk.Entry(frame_entradas)
        self.entry_cantidad.grid(row=1, column=1, padx=10, pady=5)

        label_proveedor = tk.Label(frame_entradas, text="Proveedor", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_proveedor.grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.entry_proveedor = tk.Entry(frame_entradas)
        self.entry_proveedor.grid(row=2, column=1, padx=10, pady=5)

        boton_ayuda = tk.Button(self.ventanaP, text="?", cursor="hand2", command=self.ayuda, bg="#3498DB", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_ayuda.place(relx=0.9, rely=0.3, anchor=tk.CENTER)

        # Radiobuttons para seleccionar si el producto existe o no
        self.opcion_producto = tk.StringVar(value="existe")
        rb_existe = tk.Radiobutton(self.ventanaP, text="Ya existe el producto", variable=self.opcion_producto, value="existe", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        rb_no_existe = tk.Radiobutton(self.ventanaP, text="No existe el producto", variable=self.opcion_producto, value="no_existe", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        rb_existe.place(relx=0.4, rely=0.6, anchor=tk.CENTER)
        rb_no_existe.place(relx=0.6, rely=0.6, anchor=tk.CENTER)

        boton_agregar = tk.Button(self.ventanaP, text="Agregar", cursor="hand2", command=self.agregar, bg="#3498DB", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar.place(relx=0.5, rely=0.7, anchor=tk.CENTER)

        boton_consultar_proveedor = tk.Button(self.ventanaP, text="Consultar Proveedores", cursor="hand2", command=self.consultar_proveedor, bg="#3498DB", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_consultar_proveedor.place(relx=0.5, rely=0.8, anchor=tk.CENTER)
    
    def ayuda(self):
        messagebox.showinfo("Ayuda", "Nombre del producto: [Borradir], [Lapicero], [Cuaderno], [Borrador], [Plumón]\nCantidad: [1], [2], [3], [4], [5]\nProveedor:[RFC del proveedor]\n\nSi el producto ya existe, seleccione la opción 'Ya existe el producto' y escriba el número del producto.\nSi el producto no existe, seleccione la opción 'No existe el producto' y escriba el código del producto, el stock mínimo y el precio.")

    def salir(self):
        self.ventanaP.destroy()
        self.ven.deiconify()
        self.cerrar_conexion()

    def cerrar_conexion(self):
        try:
            self.connection.close()
            messagebox.showinfo("ALERTA", "Conexión a la base de datos cerrada correctamente.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo cerrar la conexión a la base de datos: {e}")

    def agregar(self):
        nombre = self.entry_nombre.get()
        cantidad = self.entry_cantidad.get()
        proveedor = self.entry_proveedor.get()

        if nombre == "" or cantidad == "" or proveedor == "":
            messagebox.showerror("Error", "Todos los campos son requeridos")
            return

        if self.opcion_producto.get() == "existe":
            self.pedir_numero_producto(nombre, cantidad)
        else:
            self.solicitar_info_producto(nombre, cantidad, proveedor)

    def pedir_numero_producto(self, nombre, cantidad):
        ventana_numero_producto = tk.Toplevel(self.ventanaP)
        ventana_numero_producto.title("Número de Producto")
        ventana_numero_producto.geometry("300x200+750+200")
        ventana_numero_producto.config(bg="#283747")

        label_numero_producto = tk.Label(ventana_numero_producto, text="Número del Producto", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_numero_producto.pack(pady=20)
        entry_numero_producto = tk.Entry(ventana_numero_producto)
        entry_numero_producto.pack(pady=10)

        def agregar_a_existente():
            numero_producto = entry_numero_producto.get()
            if numero_producto == "":
                messagebox.showerror("Error", "El número del producto es requerido")
                return
            self.actualizar_stock(numero_producto, cantidad)
            ventana_numero_producto.destroy()

        boton_agregar = tk.Button(ventana_numero_producto, text="Agregar", cursor="hand2", command=agregar_a_existente, bg="#3498DB", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar.pack(pady=20)

    def actualizar_stock(self, numero_producto, cantidad):
        try:
            self.cursor.execute("SELECT * FROM Productos WHERE codigo = ?", (numero_producto,))
            producto = self.cursor.fetchone()

            if producto:
                nuevo_stock = producto[2] + int(cantidad)
                self.cursor.execute("UPDATE Productos SET stok_minimo = ? WHERE codigo = ?", (nuevo_stock, numero_producto))
                self.connection.commit()
                messagebox.showinfo("Actualizado", f"El stock del producto '{producto[1]}' ha sido actualizado a {nuevo_stock}.")
            else:
                messagebox.showerror("Error", f"El producto con número '{numero_producto}' no existe en la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo actualizar el stock: {e}")

    def solicitar_info_producto(self, nombre, cantidad, proveedor):
        nueva_ventana = tk.Toplevel(self.ventanaP)
        nueva_ventana.title("Nuevo Producto")
        nueva_ventana.geometry("400x300+750+200")
        nueva_ventana.config(bg="#283747")

        label_codigo = tk.Label(nueva_ventana, text="Código del producto", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_codigo.grid(row=0, column=0, padx=10, pady=10, sticky='e')
        entry_codigo = tk.Entry(nueva_ventana)
        entry_codigo.grid(row=0, column=1, padx=10, pady=10)

        label_stock_minimo = tk.Label(nueva_ventana, text="Stock mínimo", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_stock_minimo.grid(row=1, column=0, padx=10, pady=10, sticky='e')
        entry_stock_minimo = tk.Entry(nueva_ventana)
        entry_stock_minimo.grid(row=1, column=1, padx=10, pady=10)

        label_precio = tk.Label(nueva_ventana, text="Precio", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_precio.grid(row=2, column=0, padx=10, pady=10, sticky='e')
        entry_precio = tk.Entry(nueva_ventana)
        entry_precio.grid(row=2, column=1, padx=10, pady=10)

        def guardar_producto():
            codigo = entry_codigo.get()
            stock_minimo = entry_stock_minimo.get()
            precio = entry_precio.get()

            if codigo == "" or stock_minimo == "" or precio == "":
                messagebox.showerror("Error", "Todos los campos son requeridos")
                return

            try:
                self.cursor.execute("INSERT INTO Productos (Codigo_Producto, Nombre, Marca, Cantidad, Precio, stok_minimo) VALUES (?, ?, ?, ?, ?, ?)",
                                    (codigo, nombre, cantidad, stock_minimo, precio, proveedor))
                self.connection.commit()
                messagebox.showinfo("Agregado", "Producto agregado correctamente")
                nueva_ventana.destroy()
            except pyodbc.Error as e:
                messagebox.showerror("Error", f"No se pudo agregar el producto: {e}")

        boton_guardar = tk.Button(nueva_ventana, text="Guardar", cursor="hand2", command=guardar_producto, bg="#3498DB", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_guardar.grid(row=3, column=0, columnspan=2, pady=20)

    def consultar_proveedor(self):
        try:
            self.cursor.execute("SELECT * FROM Proveedor")
            proveedores = self.cursor.fetchall()
            if proveedores:
                info_proveedores = "\n".join([f"RFC: {prov[0]}, Nombre: {prov[1]}" for prov in proveedores])
                messagebox.showinfo("Proveedores", info_proveedores)
            else:
                messagebox.showinfo("Información", "No hay proveedores registrados en la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información de los proveedores: {e}")
