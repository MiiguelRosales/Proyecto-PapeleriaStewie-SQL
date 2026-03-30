import tkinter as tk
import pyodbc
from tkinter import messagebox, ttk
from MostrarProuctosParaVenta import Mostrar
from MostrarClientesVenta import MostrarC
from Vpagar import VentanaDePago

class Ventas:
    def __init__(self, ventana, usuario):
        self.usuario = usuario
        self.ven = ventana
        self.ventanaP = tk.Tk()
        self.ventanaP.title("Papelería Stewie")
        self.ventanaP.geometry("1050x600+500+30")
        self.ventanaP.config(bg="#283747")

        self.crear_titulo()
        self.crear_formulario()
        self.crear_tabla()
        self.crear_botones()
        self.coas_extra()

        try:
            self.connection = pyodbc.connect('DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            self.cursor = self.connection.cursor()
        except pyodbc.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: {e}")
            self.ventanaP.destroy()
            self.ven.deiconify()

        boton_salir = tk.Button(self.ventanaP, text="Salir", cursor="hand2", command=self.salirme, bg="#E74C3C", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_salir.place(relx=0.9, rely=0.95, anchor=tk.CENTER)

        self.ventanaP.mainloop()

    def crear_titulo(self):
        marco_titulo = tk.Frame(self.ventanaP, bg="#34495E", bd=2, relief=tk.SUNKEN)
        marco_titulo.place(relx=0.1, rely=0.075, anchor=tk.CENTER)

        titulo = tk.Label(marco_titulo, text="Venta", font=("Arial", 24, "bold"), bg="#34495E", fg="#ECF0F1")
        titulo.pack(padx=20, pady=10)

    def crear_formulario(self):
        formulario_frame = tk.Frame(self.ventanaP, bg="#283747")
        formulario_frame.place(relx=0.05, rely=0.3, anchor=tk.W)

        label_Codigo = tk.Label(formulario_frame, text="Codigo del Producto", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_Codigo.grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.entry_codigo = tk.Entry(formulario_frame)
        self.entry_codigo.grid(row=0, column=1, padx=10, pady=5)

        label_cantidad = tk.Label(formulario_frame, text="Cantidad", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_cantidad.grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.entry_cantidad = tk.Entry(formulario_frame)
        self.entry_cantidad.grid(row=1, column=1, padx=10, pady=5)

        label_cliente = tk.Label(formulario_frame, text="Cliente", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_cliente.grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.entry_cliente = tk.Entry(formulario_frame)
        self.entry_cliente.grid(row=2, column=1, padx=10, pady=5)

    def crear_tabla(self):
        tabla_frame = tk.Frame(self.ventanaP, bg="#283747")
        tabla_frame.place(relx=0.65, rely=0.4, anchor=tk.CENTER)

        self.tree = ttk.Treeview(tabla_frame, columns=('Codigo', 'Nombre', 'Marca', 'Cantidad', 'Precio Unitario', 'Importe'), show='headings', height=10)
        self.tree.heading('Codigo', text='Código')
        self.tree.heading('Nombre', text='Nombre')
        self.tree.heading('Marca', text='Marca')
        self.tree.heading('Cantidad', text='Cantidad')
        self.tree.heading('Precio Unitario', text='Precio Unitario')
        self.tree.heading('Importe', text='Importe')
        self.tree.grid(row=0, column=0, padx=10, pady=5)

        for col in self.tree['columns']:
            self.tree.column(col, width=100)

    def crear_botones(self):
        botones_frame = tk.Frame(self.ventanaP, bg="#283747")
        botones_frame.place(relx=0.1, rely=0.7, anchor=tk.W)

        btn_agregar = tk.Button(botones_frame, text="AGREGAR", command=self.agregar_producto, bg='#3498DB', fg="#ECF0F1", font=("Arial", 12, "bold"))
        btn_agregar.grid(row=0, column=0, padx=10, pady=5, sticky='ew')

        btn_eliminar = tk.Button(botones_frame, text="ELIMINAR", command=self.eliminar_producto, bg='#3498DB', fg="#ECF0F1", font=("Arial", 12, "bold"))
        btn_eliminar.grid(row=2, column=0, padx=10, pady=5, sticky='ew')

        btn_modificar = tk.Button(botones_frame, text="MODIFICAR", command=self.modificar, bg='#3498DB', fg="#ECF0F1", font=("Arial", 12, "bold"))
        btn_modificar.grid(row=1, column=0, padx=10, pady=5, sticky='ew')

        btn_calcular_total = tk.Button(self.ventanaP, text="CONTINUAR", command=self.continuara, bg='#3498DB', fg="#ECF0F1", font=("Arial", 12, "bold"))
        btn_calcular_total.place(relx=0.5, rely=0.95, anchor=tk.CENTER)

        btn_cancelar = tk.Button(botones_frame, text="REVISAR CLIENTES", command=self.revisar_cliente, bg='#3498DB', fg="#ECF0F1", font=("Arial", 12, "bold"))
        btn_cancelar.grid(row=3, column=0, padx=10, pady=5, sticky='ew')

        btn_revisar_inventario = tk.Button(botones_frame, text="REVISAR INVENTARIO", command=self.revisar_inventario, bg='#3498DB', fg="#ECF0F1", font=("Arial", 12, "bold"))
        btn_revisar_inventario.grid(row=4, column=0, padx=10, pady=5, sticky='ew')

    def coas_extra(self):
        label_total = tk.Label(self.ventanaP, text="Total: ", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        label_total.place(relx=0.8, rely=0.65, anchor=tk.CENTER)

        self.mensaje_total = tk.Message(self.ventanaP, text="0.0", bg="#283747", fg="#ECF0F1", font=("Arial", 12))
        self.mensaje_total.place(relx=0.9, rely=0.65, anchor=tk.CENTER)

    def salirme(self):
        self.ventanaP.destroy()
        self.ven.deiconify()

    def agregar_producto(self):
        id_producto = self.entry_codigo.get()
        cantidad = self.entry_cantidad.get()

        if not id_producto or not cantidad:
            messagebox.showerror("Error", "Todos los campos son requeridos")
            return

        try:
            self.cursor.execute("SELECT Codigo_Producto, Nombre, Marca, Precio, Cantidad FROM Productos WHERE Codigo_Producto = ?", id_producto)
            producto = self.cursor.fetchone()

            if producto:
                codigo, nombre, marca, precio_unitario, cantidade = producto

                if cantidade < int(cantidad):
                    messagebox.showerror("Error", "No hay suficiente stock del producto")
                elif int(cantidad) <= 0:
                    messagebox.showerror("Error", "La cantidad debe ser un número entero positivo")
                else:
                    # Verificar si el producto ya está en el Treeview
                    producto_ya_agregado = False
                    for item in self.tree.get_children():
                        item_values = self.tree.item(item, "values")
                        if item_values[0] == codigo:
                            producto_ya_agregado = True
                            nueva_cantidad = int(item_values[3]) + int(cantidad)
                            if nueva_cantidad > cantidade:
                                messagebox.showerror("Error", "No hay suficiente stock del producto para aumentar la cantidad")
                            else:
                                importe = nueva_cantidad * float(precio_unitario)
                                self.tree.item(item, values=(codigo, nombre, marca, nueva_cantidad, precio_unitario, importe))
                            break
                    
                    if not producto_ya_agregado:
                        importe = float(cantidad) * float(precio_unitario)
                        self.tree.insert("", "end", values=(codigo, nombre, marca, cantidad, precio_unitario, importe))

                    self.entry_codigo.delete(0, tk.END)
                    self.entry_cantidad.delete(0, tk.END)
                    self.calcular_total()
            else:
                messagebox.showerror("Error", "Producto no encontrado")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información del producto: {e}")

    def eliminar_producto(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Seleccione un producto para eliminar")
            return
        self.tree.delete(selected_item)
        self.calcular_total()

    def calcular_total(self):
        self.total = 0
        for child in self.tree.get_children():
            self.total += float(self.tree.item(child)["values"][5])
        self.mensaje_total.config(text=str(self.total))

    def revisar_cliente(self):
        MostrarC()

    def revisar_inventario(self):
        Mostrar()

    def continuara(self):
        if not self.tree.get_children():
            messagebox.showerror("Error", "No hay productos en la lista")
            return
        selected_items = []
        for item in self.tree.get_children():
            selected_items.append(self.tree.item(item, "values"))
        cliente = self.entry_cliente.get()
        if not cliente:
            cliente = "Cliente Anónimo"
        selected_items.append(cliente)
        VentanaDePago(self.ventanaP, self.total, selected_items, self.ven, self.usuario)

    def modificar(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Seleccione un producto para modificar")
            return

        # Obtener los valores del producto seleccionado
        item_values = self.tree.item(selected_item, "values")
        codigo = item_values[0]
        nombre = item_values[1]
        marca = item_values[2]
        cantidad = item_values[3]
        precio_unitario = item_values[4]

        # Crear una ventana de diálogo para la modificación
        ventana_modificar = tk.Toplevel()
        ventana_modificar.title("Modificar Cantidad")
        ventana_modificar.geometry("300x150")
        ventana_modificar.config(bg="#283747")

        label_actual = tk.Label(ventana_modificar, text=f"Cantidad actual de {nombre}: {cantidad}", bg="#283747", fg="#ECF0F1")
        label_actual.pack(pady=5)

        label_nueva = tk.Label(ventana_modificar, text="Nueva cantidad:", bg="#283747", fg="#ECF0F1")
        label_nueva.pack(pady=5)

        entry_nueva_cantidad = tk.Entry(ventana_modificar)
        entry_nueva_cantidad.pack(pady=5)

        def guardar_modificacion():
            nueva_cantidad = entry_nueva_cantidad.get()

            # Validar que la cantidad sea un número válido
            try:
                nueva_cantidad = int(nueva_cantidad)
                if nueva_cantidad <= 0:
                    messagebox.showerror("Error", "La cantidad debe ser un número entero positivo")
                    return
            except ValueError:
                messagebox.showerror("Error", "La cantidad debe ser un número entero positivo")
                return

            # Obtener la cantidad disponible en el inventario
            try:
                self.cursor.execute("SELECT Cantidad FROM Productos WHERE Codigo_Producto = ?", codigo)
                cantidad_disponible = self.cursor.fetchone()[0]
            except pyodbc.Error as e:
                messagebox.showerror("Error", f"No se pudo obtener la cantidad disponible del producto: {e}")
                ventana_modificar.destroy()
                return

            # Verificar si la nueva cantidad supera la cantidad disponible en el inventario
            if nueva_cantidad > cantidad_disponible:
                messagebox.showerror("Error", "No hay suficiente stock del producto para la nueva cantidad")
                return

            # Actualizar la cantidad en el Treeview
            importe = float(nueva_cantidad) * float(precio_unitario)
            self.tree.item(selected_item, values=(codigo, nombre, marca, nueva_cantidad, precio_unitario, importe))
            self.calcular_total()
            ventana_modificar.destroy()

        btn_guardar = tk.Button(ventana_modificar, text="Guardar", command=guardar_modificacion, bg='#3498DB', fg="#ECF0F1", font=("Arial", 12, "bold"))
        btn_guardar.pack(pady=5)
