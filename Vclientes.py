import tkinter as tk
from tkinter import messagebox, ttk
from tkinter import *
from CorreoClientes import VentanaClientes
from TelefonoClientes import VentanaClientes2
import pyodbc

class Clientes:
    def __init__(self, ventana, puesto):
        self.ven = ventana
        self.puesto2 = puesto
        self.ventanaC = tk.Tk()
        self.ventanaC.title("Papeleria Stewie")
        self.ventanaC.geometry("700x700+600+30")
        self.ventanaC.config(bg="#283747")
        
        try:
            self.connection = pyodbc.connect(
                'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            self.cursor = self.connection.cursor()

        except pyodbc.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: {e}")
            self.ventanaC.destroy()

        self.crear_titulo()
        self.crear_widgets()
        
        boton_salir = tk.Button(self.ventanaC, text="Salir", cursor="hand2", command=self.salir, bg="#E74C3C", fg="#ECF0F1", font=("Arial", 14, "bold"))
        boton_salir.place(relx=0.5, rely=0.9, anchor=tk.CENTER)

        self.ventanaC.mainloop()

    def crear_titulo(self):
        marco_titulo = tk.Frame(self.ventanaC, bg="#34495E", bd=2, relief=tk.SUNKEN)
        marco_titulo.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        titulo = tk.Label(marco_titulo, text="Clientes", font=("Arial", 28, "bold"), bg="#34495E", fg="#ECF0F1")
        titulo.pack(padx=20, pady=10)
    
    def crear_widgets(self):
        # Etiquetas y Entradas
        label_cliente = tk.Label(self.ventanaC, text="No. de Cliente", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_cliente.place(relx=0.15, rely=0.3, anchor=tk.CENTER)
        self.entry_cliente = tk.Entry(self.ventanaC, font=("Arial", 12))
        self.entry_cliente.place(relx=0.4, rely=0.3, anchor=tk.CENTER)

        label_nombre = tk.Label(self.ventanaC, text="Nombre", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_nombre.place(relx=0.15, rely=0.4, anchor=tk.CENTER)
        self.entry_nombre = tk.Entry(self.ventanaC, font=("Arial", 12))
        self.entry_nombre.place(relx=0.4, rely=0.4, anchor=tk.CENTER)

        label_apellido = tk.Label(self.ventanaC, text="Apellido", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_apellido.place(relx=0.15, rely=0.5, anchor=tk.CENTER)
        self.entry_apellido = tk.Entry(self.ventanaC, font=("Arial", 12))
        self.entry_apellido.place(relx=0.4, rely=0.5, anchor=tk.CENTER)

        # Botones

        boton_agregar_telefono = tk.Button(self.ventanaC, text="Agregar Teléfono", cursor="hand2", command=self.agregar_telefono, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar_telefono.place(relx=0.7, rely=0.35, anchor=tk.CENTER)

        boton_agregar_correo = tk.Button(self.ventanaC, text="Agregar Correo", cursor="hand2", command=self.agregar_correo, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar_correo.place(relx=0.7, rely=0.45, anchor=tk.CENTER)

        boton_agregar = tk.Button(self.ventanaC, text="Agregar", cursor="hand2", command=self.agregar_cliente, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar.place(relx=0.3, rely=0.65, anchor=tk.CENTER)

        boton_buscar = tk.Button(self.ventanaC, text="Buscar", cursor="hand2", command=self.buscar_cliente, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_buscar.place(relx=0.3, rely=0.75, anchor=tk.CENTER)

        boton_mostrar = tk.Button(self.ventanaC, text="Mostrar", cursor="hand2", command=self.mostrar_clientes, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_mostrar.place(relx=0.5, rely=0.65, anchor=tk.CENTER)

        boton_modificar = tk.Button(self.ventanaC, text="Modificar", cursor="hand2", command=self.modificar_cliente, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_modificar.place(relx=0.7, rely=0.65, anchor=tk.CENTER)

        boton_eliminar = tk.Button(self.ventanaC, text="Eliminar", cursor="hand2", command=self.eliminar_cliente, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_eliminar.place(relx=0.7, rely=0.75, anchor=tk.CENTER)

        boton_ayuda= tk.Button(self.ventanaC, text="?", cursor="hand2", command=self.ayuda, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_ayuda.place(relx=0.922, rely=0.0550, anchor=tk.CENTER)

        if self.puesto2 == "Cajero":
            boton_eliminar.config(state="disabled")

    def validar_nombre_apellido(self, texto):
        if any(char.isdigit() for char in texto):
            return False
        return True
    
    def ayuda(self):
        messagebox.showinfo("Ayuda", "No. de Cliente:[ CLI001 ]\nNombre: [ JUAN ][ Juan ]\nApellido: [ PEREZ ][ Perez ]\n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")

    def agregar_cliente(self):
        Clave_cliente = self.entry_cliente.get()
        nombre = self.entry_nombre.get()
        apellido = self.entry_apellido.get()

        if not self.validar_nombre_apellido(nombre) or not self.validar_nombre_apellido(apellido):
            messagebox.showerror("Error", "El nombre y el apellido no deben contener números.")
            return

        try:
            self.cursor.execute("INSERT INTO Clientes (Clave_cliente, Nombre, Apellido) VALUES (?, ?, ?)", (Clave_cliente, nombre, apellido))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Cliente agregado correctamente a la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el cliente a la base de datos: {e}")

    def mostrar_clientes(self):
        try:
            self.cursor.execute("SELECT * FROM Clientes")
            clientes = self.cursor.fetchall()
            if clientes:
                info_clientes = ""
                for cliente in clientes:
                    info_clientes += f"No. de Cliente: {cliente[0]}\nNombre: {cliente[1]}\nApellido: {cliente[2]}\n\n"
                messagebox.showinfo("Clientes", info_clientes)
            else:
                messagebox.showinfo("Clientes", "No hay clientes registrados en la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la lista de clientes: {e}")

    def eliminar_cliente(self):
        clave_cliente = self.entry_cliente.get()
        try:
            # Verificar si el cliente existe
            self.cursor.execute("SELECT * FROM Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
            cliente = self.cursor.fetchone()

            if cliente:
                # Eliminar los registros de teléfonos asociados al cliente
                self.cursor.execute("DELETE FROM Telefonos_Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
                
                # Eliminar los registros de correos asociados al cliente
                self.cursor.execute("DELETE FROM Correos_Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
                
                # Finalmente, eliminar al cliente de la tabla Clientes
                self.cursor.execute("DELETE FROM Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
                self.connection.commit()
                
                messagebox.showinfo("Éxito", "Cliente y sus registros asociados eliminados correctamente.")
            else:
                messagebox.showinfo("Información", "No existe ningún cliente con la clave proporcionada.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo eliminar el cliente: {e}")

    def modificar_cliente(self):
        Clave_cliente = self.entry_cliente.get()
        nombre = self.entry_nombre.get()
        apellido = self.entry_apellido.get()

        if not self.validar_nombre_apellido(nombre) or not self.validar_nombre_apellido(apellido):
            messagebox.showerror("Error", "El nombre y el apellido no deben contener números.")
            return

        try:
            self.cursor.execute("UPDATE Clientes SET Nombre = ?, Apellido = ? WHERE Clave_cliente = ?", (nombre, apellido, Clave_cliente))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Información del cliente actualizada correctamente.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo modificar la información del cliente: {e}")

    def buscar_cliente(self):
        Clave_cliente = self.entry_cliente.get()
        try:
            self.cursor.execute("SELECT * FROM Clientes WHERE Clave_cliente = ?", (Clave_cliente,))
            cliente = self.cursor.fetchone()
            if cliente:
                messagebox.showinfo("Cliente encontrado", f"No. de Cliente: {cliente[0]}\nNombre: {cliente[1]}\nApellido: {cliente[2]}")
            else:
                messagebox.showinfo("Cliente no encontrado", f"No se encontró el cliente con No. de Cliente {Clave_cliente}.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo buscar el cliente: {e}")

    def agregar_telefono(self):
        Clave_cliente = self.entry_cliente.get()
        v = VentanaClientes2(self, Clave_cliente)

    def agregar_correo(self):
        Clave_cliente = self.entry_cliente.get()
        v = VentanaClientes(self, Clave_cliente)

    def cerrar_conexion(self):
        try:
            self.connection.close()
            messagebox.showinfo("ALERTA", "Conexión a la base de datos cerrada correctamente.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo cerrar la conexión a la base de datos: {e}")

    def salir(self):
        self.cerrar_conexion()
        self.ventanaC.destroy()
        self.ven.deiconify()

    def create_tables(self):
        try:
            # Creación de la tabla Clientes
            self.cursor.execute(
                """
                IF NOT EXISTS (SELECT * FROM sys.objects WHERE object_id = OBJECT_ID(N'[dbo].[Clientes]') AND type in (N'U'))
                BEGIN
                    CREATE TABLE Clientes (
                        Clave_cliente INT PRIMARY KEY,
                        Nombre NVARCHAR(50),
                        Apellido NVARCHAR(50)
                    )
                END
                """
            )

            # Creación de la tabla TelefonosClientes
            self.cursor.execute(
                """
                IF NOT EXISTS (SELECT * FROM sys.objects WHERE object_id = OBJECT_ID(N'[dbo].[Telefonos_Clientes]') AND type in (N'U'))
                BEGIN
                    CREATE TABLE Telefonos_Clientes (
                        Clave_cliente INT,
                        Telefono NVARCHAR(20),
                        FOREIGN KEY (Clave_cliente) REFERENCES Clientes(Clave_cliente)
                    )
                END
                """
            )

            # Creación de la tabla CorreosClientes
            self.cursor.execute(
                """
                IF NOT EXISTS (SELECT * FROM sys.objects WHERE object_id = OBJECT_ID(N'[dbo].[Correos_Clientes]') AND type in (N'U'))
                BEGIN
                    CREATE TABLE Correos_Clientes (
                        Clave_cliente INT,
                        Correo NVARCHAR(50),
                        FOREIGN KEY (Clave_cliente) REFERENCES Clientes(Clave_cliente)
                    )
                END
                """
            )

            self.connection.commit()
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo crear la tabla: {e}")

