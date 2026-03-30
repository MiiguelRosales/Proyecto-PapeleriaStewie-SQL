import tkinter as tk
import pyodbc
from tkinter import messagebox

class VentanaEmpleado2:
    def __init__(self, no_empleado, puesto):
        self.no_empleado = no_empleado
        self.puesto2 = puesto
        self.ventana = tk.Toplevel()
        self.ventana.title("Información de Empleado")
        self.ventana.geometry("500x300+700+20")
        self.ventana.config(bg="#283747")

        self.crear_widgets()

        self.connection = pyodbc.connect(
                'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
        self.cursor = self.connection.cursor()

        self.ventana.mainloop()

    def crear_widgets(self):
        label_empleado = tk.Label(self.ventana, text="No. Empleado", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_empleado.place(relx=0.1, rely=0.15, anchor=tk.W)
        self.entry_empleado = tk.Entry(self.ventana, font=("Arial", 12))
        self.entry_empleado.place(relx=0.65, rely=0.15, anchor=tk.CENTER)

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
        messagebox.showinfo("Ayuda", "No. de Empleado:[ EMP-001 ]\nTelefono:[ 4371009999 ] \n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")

    def agregar_telefono(self):
        no_empleado = self.entry_empleado.get()
        telefono = self.entry_telefono.get()
        try:
            self.cursor.execute("INSERT INTO Telefonos_Empleados (No_De_Control, Telefono) VALUES (?, ?)", (no_empleado, telefono))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Teléfono agregado correctamente")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el teléfono: {e}")

    def mostrar(self):
        no_empleado = self.entry_empleado.get()
        try:
            # Verificar si el empleado existe en la tabla Empleados
            self.cursor.execute("SELECT * FROM Empleados WHERE No_De_Control = ?", (no_empleado,))
            empleado = self.cursor.fetchone()
            if empleado:
                # El empleado existe, ahora intentamos obtener sus teléfonos
                self.cursor.execute("SELECT Telefono FROM Telefonos_Empleados WHERE No_De_Control = ?", (no_empleado,))
                telefonos = self.cursor.fetchall()
                if telefonos:
                    # Mostrar los teléfonos del empleado si existen
                    messagebox.showinfo("Teléfonos", "\n".join(telefono[0] for telefono in telefonos))
                else:
                    # Mostrar mensaje si no hay teléfonos registrados para el empleado
                    messagebox.showinfo("Teléfonos", "No hay teléfonos registrados para este empleado.")
            else:
                # Mostrar mensaje si el número de empleado no existe
                messagebox.showinfo("Información", "No existe ningún empleado con el número proporcionado.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información: {e}")

    def eliminar(self):
        no_empleado = self.entry_empleado.get()
        try:
            # Verificar si el número de empleado existe en la base de datos
            self.cursor.execute("SELECT COUNT(*) FROM Telefonos_Empleados WHERE No_De_Control = ?", (no_empleado,))
            existencia = self.cursor.fetchone()[0]
            
            if existencia:
                # Si el número de empleado existe, proceder a eliminar los registros asociados a él
                self.cursor.execute("DELETE FROM Telefonos_Empleados WHERE No_De_Control = ?", (no_empleado,))
                self.connection.commit()
                messagebox.showinfo("Éxito", "Teléfonos del empleado eliminados correctamente")
            else:
                # Si el número de empleado no existe, enviar un mensaje indicándolo
                messagebox.showinfo("Eliminar Teléfonos", "El número de empleado especificado no existe en la base de datos.")
        except pyodbc.Error as e:
            # Si ocurre un error al eliminar los registros, mostrar un messagebox de error
            messagebox.showerror("Error", f"No se pudo eliminar los teléfonos: {e}")

    def salir(self):
        self.connection.close()
        self.ventana.destroy()
