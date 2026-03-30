import tkinter as tk
import pyodbc
from tkinter import messagebox


class TelefonoProveedor:
    def __init__(self,puesto):
        self.puesto2 = puesto
        self.ventana = tk.Toplevel()
        self.ventana.title("Información de Proveedor")
        self.ventana.geometry("500x300+700+20")
        self.ventana.config(bg="#283747")

        try:
            self.connection = pyodbc.connect(
                'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            self.cursor = self.connection.cursor()
        except pyodbc.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: {e}")
            self.ventana.destroy()

        self.crear_widgets()

        self.ventana.mainloop()

    def crear_widgets(self):
        label_rfc = tk.Label(self.ventana, text="RFC", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_rfc.place(relx=0.1, rely=0.15, anchor=tk.W)
        self.entry_rfc = tk.Entry(self.ventana, font=("Arial", 12))
        self.entry_rfc.place(relx=0.5, rely=0.15, anchor=tk.CENTER)

        label_telefono = tk.Label(self.ventana, text="Teléfono", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_telefono.place(relx=0.1, rely=0.3, anchor=tk.W)
        self.entry_telefono = tk.Entry(self.ventana, font=("Arial", 12))
        self.entry_telefono.place(relx=0.5, rely=0.3, anchor=tk.CENTER)

        boton_aceptar = tk.Button(self.ventana, text="Aceptar", cursor="hand2", command=self.aceptar, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_aceptar.place(relx=0.2, rely=0.6, anchor=tk.CENTER)

        boton_salir = tk.Button(self.ventana, text="Salir", cursor="hand2", command=self.salir, bg="Red", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_salir.place(relx=0.8, rely=0.6, anchor=tk.CENTER)

        boton_mostrar = tk.Button(self.ventana, text="Mostrar", cursor="hand2", command=self.mostrar, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_mostrar.place(relx=0.6, rely=0.6, anchor=tk.CENTER)

        boton_eliminar = tk.Button(self.ventana, text="Eliminar", cursor="hand2", command=self.eliminar, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_eliminar.place(relx=0.4, rely=0.6, anchor=tk.CENTER)

        boton_ayuda= tk.Button(self.ventana, text="?", cursor="hand2", command=self.ayuda, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_ayuda.place(relx=0.922, rely=0.0550, anchor=tk.CENTER)

        if self.puesto2 == "Cajero":	
            boton_aceptar.config(state="disable")
            boton_eliminar.config(state="disable")

        if self.puesto2 == "Supervisor":
            boton_eliminar.config(state="disable")


    def ayuda(self):
        messagebox.showinfo("Ayuda", "RFC:[ RFC001 ]\nTelefono:[ 4371009999 ] \n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")

 
    def aceptar(self):
        rfc = self.entry_rfc.get()
        telefono = self.entry_telefono.get()

        if not rfc or not telefono:
            messagebox.showerror("Error", "Por favor, complete todos los campos.")
            return

        try:
            self.cursor.execute("INSERT INTO Telefonos_Proveedor (RFC, Telefono) VALUES (?, ?)", (rfc, telefono))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Teléfono del proveedor agregado correctamente.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el teléfono del proveedor a la base de datos: {e}")

    def mostrar(self):
        rfc = self.entry_rfc.get()
        if not rfc:
            messagebox.showerror("Error", "Por favor, ingrese el RFC del proveedor.")
            return

        try:
            self.cursor.execute("SELECT * FROM Telefonos_Proveedor WHERE RFC = ?", (rfc,))
            telefonos = self.cursor.fetchall()
            if telefonos:
                info_telefonos = "\n".join([f"Teléfono: {telefono[1]}" for telefono in telefonos])
                messagebox.showinfo("Teléfonos del Proveedor", info_telefonos)
            else:
                messagebox.showinfo("Información", "No se encontraron teléfonos para el RFC proporcionado.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información de los teléfonos del proveedor: {e}")

    def eliminar(self):
        rfc = self.entry_rfc.get()
        telefono = self.entry_telefono.get()

        if not rfc or not telefono:
            messagebox.showerror("Error", "Por favor, complete todos los campos.")
            return

        try:
            self.cursor.execute("DELETE FROM Telefonos_Proveedor WHERE RFC = ? AND Telefono = ?", (rfc, telefono))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Teléfono del proveedor eliminado correctamente.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo eliminar el teléfono del proveedor: {e}")

    def salir(self):
        self.ventana.destroy()
        self.cerrar_conexion()

    def cerrar_conexion(self):
        try:
            self.connection.close()
            messagebox.showinfo("ALERTA", "Conexión a la base de datos cerrada correctamente.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo cerrar la conexión a la base de datos: {e}")


