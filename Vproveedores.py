import tkinter as tk
from tkinter import messagebox, ttk
import pyodbc
from CorreoProveedor import CorreoProveedor
from TelefonoProveedor import TelefonoProveedor

class Proveedores:
    def __init__(self, ventana, puesto):
        self.ven = ventana
        self.puesto2 = puesto
        self.ventanaP = tk.Tk()
        self.ventanaP.title("Papeleria Stewie - Proveedores")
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

        boton_salir = tk.Button(self.ventanaP, text="Salir", cursor="hand2", command=self.salir, bg="RED", fg="#ECF0F1",
                                font=("Arial", 14, "bold"))
        boton_salir.place(relx=0.5, rely=0.9, anchor=tk.CENTER)

        self.ventanaP.mainloop()

    def crear_titulo(self):
        marco_titulo = tk.Frame(self.ventanaP, bg="#34495E", bd=2, relief=tk.SUNKEN)
        marco_titulo.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        titulo = tk.Label(marco_titulo, text="Proveedores", font=("Arial", 28, "bold"), bg="#34495E", fg="#ECF0F1")
        titulo.pack(padx=20, pady=10)

    def crear_widgets(self):
        # Etiquetas y Entradas
        label_proveedor = tk.Label(self.ventanaP, text="RFC", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_proveedor.place(relx=0.15, rely=0.25, anchor=tk.CENTER)
        self.entry_proveedor = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_proveedor.place(relx=0.4, rely=0.25, anchor=tk.CENTER)

        label_nombre = tk.Label(self.ventanaP, text="Nombre", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_nombre.place(relx=0.15, rely=0.35, anchor=tk.CENTER)
        self.entry_nombre = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_nombre.place(relx=0.4, rely=0.35, anchor=tk.CENTER)

        boton_agregar_correo = tk.Button(self.ventanaP, text="Agregar Correo", cursor="hand2", command=self.agregar_correo, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar_correo.place(relx=0.3, rely=0.5, anchor=tk.CENTER)

        boton_agregar_telefonoo = tk.Button(self.ventanaP, text="Agregar Teléfono", cursor="hand2", command=self.agregar_telefono, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar_telefonoo.place(relx=0.3, rely=0.65, anchor=tk.CENTER)

        # Botones
        boton_agregar = tk.Button(self.ventanaP, text="Agregar", cursor="hand2", command=self.agregar_proveedor,
                                  bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar.place(relx=0.3, rely=0.8, anchor=tk.CENTER)

        boton_buscar = tk.Button(self.ventanaP, text="Buscar", cursor="hand2", command=self.buscar_proveedor,
                                 bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_buscar.place(relx=0.3, rely=0.9, anchor=tk.CENTER)

        boton_mostrar = tk.Button(self.ventanaP, text="Mostrar", cursor="hand2", command=self.mostrar_proveedores,
                                  bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_mostrar.place(relx=0.5, rely=0.8, anchor=tk.CENTER)

        boton_modificar = tk.Button(self.ventanaP, text="Modificar", cursor="hand2", command=self.modificar_proveedor,
                                    bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_modificar.place(relx=0.7, rely=0.8, anchor=tk.CENTER)

        boton_eliminar = tk.Button(self.ventanaP, text="Eliminar", cursor="hand2", command=self.eliminar_proveedor,
                                   bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_eliminar.place(relx=0.7, rely=0.9, anchor=tk.CENTER)

        boton_ayuda= tk.Button(self.ventanaP, text="?", cursor="hand2", command=self.ayuda, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_ayuda.place(relx=0.922, rely=0.0550, anchor=tk.CENTER)



        if self.puesto2 == "Cajero":
            boton_agregar.config(state="disabled")
            boton_modificar.config(state="disabled")
            boton_eliminar.config(state="disabled")

        if self.puesto2 == "Supervisor":
            boton_eliminar.config(state="disabled")


    def ayuda(self):
        messagebox.showinfo("Ayuda", "RFC:[ RFC001 ]\nNombre:[ Pedro ] \n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")




        

    def validar_nombre(self, nombre):
        return nombre.isalpha()

    def agregar_proveedor(self):
        rfc = self.entry_proveedor.get()
        nombre = self.entry_nombre.get()

        # Validar que no haya RFC en la base de datos
        try:
            self.cursor.execute("SELECT * FROM Proveedor WHERE RFC = ?", (rfc,))
            proveedor_existente = self.cursor.fetchone()
            if proveedor_existente:
                messagebox.showerror("Error", "El RFC ya existe en la base de datos.")
                return  # Salir del método si ya existe el proveedor
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo verificar el RFC en la base de datos: {e}")
            return  # Salir del método si hay un error en la base de datos

        # Validar que no haya campos vacíos
        if not all((rfc, nombre)):
            messagebox.showerror("Error", "Por favor, complete todos los campos.")
            return  # Salir del método si hay campos vacíos

        # Validar el nombre
        if not self.validar_nombre(nombre):
            messagebox.showerror("Error", "El nombre solo debe contener letras.")
            return

        # Continuar con la inserción del proveedor si pasa todas las validaciones
        try:
            self.cursor.execute("INSERT INTO Proveedor (RFC, EMPRESA) VALUES (?, ?)", (rfc, nombre))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Proveedor agregado correctamente a la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el proveedor a la base de datos: {e}")

    def mostrar_proveedores(self):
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

    def buscar_proveedor(self):
        rfc = self.entry_proveedor.get()
        try:
            self.cursor.execute("SELECT * FROM Proveedor WHERE RFC = ?", (rfc,))
            proveedor = self.cursor.fetchone()
            if proveedor:
                messagebox.showinfo("Proveedor encontrado", f"RFC: {proveedor[0]}, Nombre: {proveedor[1]}")
            else:
                messagebox.showinfo("Información", "No se encontró el proveedor con el RFC proporcionado.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información del proveedor: {e}")

    def modificar_proveedor(self):
        rfc = self.entry_proveedor.get()
        nombre = self.entry_nombre.get()

        # Validar que no haya campos vacíos
        if not all((rfc, nombre)):
            messagebox.showerror("Error", "Por favor, complete todos los campos.")
            return  # Salir del método si hay campos vacíos

        # Validar el nombre
        if not self.validar_nombre(nombre):
            messagebox.showerror("Error", "El nombre solo debe contener letras.")
            return

        # Continuar con la modificación del proveedor si pasa todas las validaciones
        try:
            self.cursor.execute("UPDATE Proveedor SET EMPRESA = ? WHERE RFC = ?", (nombre, rfc))
            self.connection.commit()
            if self.cursor.rowcount:
                messagebox.showinfo("Éxito", "Proveedor modificado correctamente en la base de datos.")
            else:
                messagebox.showinfo("Información", "No se encontró el proveedor con el RFC proporcionado.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo actualizar el proveedor en la base de datos: {e}")

    def eliminar_proveedor(self):
        rfc = self.entry_proveedor.get()
        try:
            self.cursor.execute("DELETE FROM Proveedor WHERE RFC = ?", (rfc,))
            self.connection.commit()
            if self.cursor.rowcount:
                messagebox.showinfo("Éxito", "Proveedor eliminado correctamente de la base de datos.")
            else:
                messagebox.showinfo("Información", "No se encontró el proveedor con el RFC proporcionado.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo eliminar el proveedor de la base de datos: {e}")

    def cerrar_conexion(self):
        try:
            self.connection.close()
            messagebox.showinfo("ALERTA", "Conexión a la base de datos cerrada correctamente.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo cerrar la conexión a la base de datos: {e}")

    def salir(self):
        self.cerrar_conexion()
        self.ventanaP.destroy()
        self.ven.deiconify()

    def agregar_correo(self):
        obj = CorreoProveedor(self.puesto2)
    
    def agregar_telefono(self):
        obj = TelefonoProveedor(self.puesto2)

