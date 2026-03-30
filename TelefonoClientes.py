import tkinter as tk
import pyodbc
from tkinter import messagebox, ttk


class VentanaClientes2:
    def __init__(self, no_empleado, puesto):
        
        self.puesto = puesto
        self.no_empleado = no_empleado
        self.ventana = tk.Toplevel()
        self.ventana.title("Información de Cliente")
        self.ventana.geometry("500x300+700+20")
        self.ventana.config(bg="#283747")

        self.crear_widgets()

        self.connection = pyodbc.connect(
                'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
        self.cursor = self.connection.cursor()

        self.ventana.mainloop()

    def crear_widgets(self):
        label_cliente = tk.Label(self.ventana, text="No. Cliente", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_cliente.place(relx=0.1, rely=0.15, anchor=tk.W)
        self.entry_cliente = tk.Entry(self.ventana, font=("Arial", 12))
        self.entry_cliente.place(relx=0.65, rely=0.15, anchor=tk.CENTER)

        label_telefono = tk.Label(self.ventana, text="Telefono", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_telefono.place(relx=0.1, rely=0.3, anchor=tk.W)
        self.entry_telefono = tk.Entry(self.ventana, font=("Arial", 12))
        self.entry_telefono.place(relx=0.65, rely=0.3, anchor=tk.CENTER)

        boton_aceptar = tk.Button(self.ventana, text="Aceptar", cursor="hand2", command=self.agregar_telefono, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_aceptar.place(relx=0.2, rely=0.6, anchor=tk.CENTER)

        boton_salir = tk.Button(self.ventana, text="Salir", cursor="hand2", command=self.salir, bg="Red", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_salir.place(relx=0.8, rely=0.6, anchor=tk.CENTER)

        boton_mostrar = tk.Button(self.ventana, text="Mostrar", cursor="hand2", command=self.mostrar, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_mostrar.place(relx=0.6, rely=0.6, anchor=tk.CENTER)

        boton_eliminar = tk.Button(self.ventana, text="Eliminar", cursor="hand2", command=self.eliminar, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_eliminar.place(relx=0.4, rely=0.6, anchor=tk.CENTER)

        boton_ayuda= tk.Button(self.ventana, text="?", cursor="hand2", command=self.ayuda, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_ayuda.place(relx=0.922, rely=0.0550, anchor=tk.CENTER)

        if self.puesto2=="Cajero":
            boton_aceptar.config(state="disabled")
            boton_eliminar.config(state="disabled")
            self.entry_empleado.insert(0, self.no_empleado)
            self.entry_empleado.config(state="disabled")

        if self.puesto2=="Supervisor":
            boton_eliminar.config(state="disabled")

    def ayuda(self):
        messagebox.showinfo("Ayuda", "No. de Cliente:[ CLI001 ]\nTelefono:[ 4371009999 ] \n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")


    def agregar_telefono(self):
        clave_cliente = self.entry_cliente.get()
        telefono = self.entry_telefono.get()
        try:
            self.cursor.execute("INSERT INTO Telefonos_Clientes (Clave_Cliente, Telefono) VALUES (?, ?)", (clave_cliente, telefono))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Teléfono agregado correctamente")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el teléfono: {e}")

    def mostrar(self):
        clave_cliente = self.entry_cliente.get()
        try:
            # Verificar si el cliente existe en la tabla Clientes
            self.cursor.execute("SELECT * FROM Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
            cliente = self.cursor.fetchone()
            if cliente:
                # El cliente existe, ahora intentamos obtener sus teléfonos
                self.cursor.execute("SELECT Telefono FROM Telefonos_Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
                telefonos = self.cursor.fetchall()
                if telefonos:
                    # Mostrar los teléfonos del cliente si existen
                    messagebox.showinfo("Teléfonos", "\n".join(telefono[0] for telefono in telefonos))
                else:
                    # Mostrar mensaje si no hay teléfonos registrados para el cliente
                    messagebox.showinfo("Teléfonos", "No hay teléfonos registrados para este cliente.")
            else:
                # Mostrar mensaje si la clave de cliente no existe
                messagebox.showinfo("Información", "No existe ningún cliente con la clave proporcionada.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información: {e}")

    def eliminar(self):
        clave_cliente = self.entry_cliente.get()
        try:
            # Verificar si la clave de cliente existe en la base de datos
            self.cursor.execute("SELECT COUNT(*) FROM Telefonos_Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
            existencia = self.cursor.fetchone()[0]
            
            if existencia:
                # Si la clave de cliente existe, proceder a eliminar los registros asociados a ella
                self.cursor.execute("DELETE FROM Telefonos_Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
                self.connection.commit()
                messagebox.showinfo("Éxito", "Teléfonos del cliente eliminados correctamente")
            else:
                # Si la clave de cliente no existe, enviar un mensaje indicándolo
                messagebox.showinfo("Eliminar Teléfonos", "La clave de cliente especificada no existe en la base de datos.")
        except pyodbc.Error as e:
            # Si ocurre un error al eliminar los registros, mostrar un messagebox de error
            messagebox.showerror("Error", f"No se pudo eliminar los teléfonos: {e}")

    def salir(self):
        self.connection.close()
        self.ventana.destroy()