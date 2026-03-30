import tkinter as tk
import pyodbc
from tkinter import messagebox, ttk

class VentanaClientes:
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

        label_correo = tk.Label(self.ventana, text="Correo", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_correo.place(relx=0.1, rely=0.3, anchor=tk.W)
        self.entry_correo = tk.Entry(self.ventana, font=("Arial", 12))
        self.entry_correo.place(relx=0.65, rely=0.3, anchor=tk.CENTER)

        boton_aceptar = tk.Button(self.ventana, text="Aceptar", cursor="hand2", command=self.agregar_correo, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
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
        messagebox.showinfo("Ayuda", "No. Cliente:[ CLI001 ]\nCorreo:[ micorreo_21@hotmail.com ] \n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")


    def agregar_correo(self):
        clave_cliente = self.entry_cliente.get()
        correo = self.entry_correo.get()
        try:
            self.cursor.execute("INSERT INTO Correos_Clientes (Clave_Cliente, Correo) VALUES (?, ?)", (clave_cliente, correo))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Correo agregado correctamente")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el correo: {e}")

    def mostrar(self):
        clave_cliente = self.entry_cliente.get()
        try:
            # Verificar si el cliente existe en la tabla Clientes
            self.cursor.execute("SELECT * FROM Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
            cliente = self.cursor.fetchone()
            if cliente:
                # El cliente existe, ahora intentamos obtener sus correos
                self.cursor.execute("SELECT Correo FROM Correos_Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
                correos = self.cursor.fetchall()
                if correos:
                    # Mostrar los correos del cliente si existen
                    messagebox.showinfo("Correos", "\n".join(correo[0] for correo in correos))
                else:
                    # Mostrar mensaje si no hay correos registrados para el cliente
                    messagebox.showinfo("Correos", "No hay correos registrados para este cliente.")
            else:
                # Mostrar mensaje si la clave de cliente no existe
                messagebox.showinfo("Información", "No existe ningún cliente con la clave proporcionada.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información: {e}")

    def eliminar(self):
        clave_cliente = self.entry_cliente.get()
        try:
            # Verificar si la clave de cliente existe en la base de datos
            self.cursor.execute("SELECT COUNT(*) FROM Correos_Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
            existencia = self.cursor.fetchone()[0]
            
            if existencia:
                # Si la clave de cliente existe, proceder a eliminar los registros asociados a ella
                self.cursor.execute("DELETE FROM Correos_Clientes WHERE Clave_Cliente = ?", (clave_cliente,))
                self.connection.commit()
                messagebox.showinfo("Éxito", "Correos del cliente eliminados correctamente")
            else:
                # Si la clave de cliente no existe, enviar un mensaje indicándolo
                messagebox.showinfo("Eliminar Correos", "La clave de cliente especificada no existe en la base de datos.")
        except pyodbc.Error as e:
            # Si ocurre un error al eliminar los registros, mostrar un messagebox de error
            messagebox.showerror("Error", f"No se pudo eliminar los correos: {e}")

    def salir(self):
        self.connection.close()
        self.ventana.destroy()