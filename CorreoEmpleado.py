import tkinter as tk
import pyodbc
from tkinter import messagebox

class VentanaEmpleado:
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

        label_correo = tk.Label(self.ventana, text="Correo electrónico", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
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
        messagebox.showinfo("Ayuda", "No. de Empleado:[ EMP-001 ]\nTelefono:[ 4371009999 ] \n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")

    def agregar_correo(self):
        no_empleado = self.entry_empleado.get()
        correo = self.entry_correo.get()
        try:
            self.cursor.execute("INSERT INTO Correos_Empleados (No_De_Control, Correo) VALUES (?, ?)", (no_empleado, correo))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Correo agregado correctamente")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el correo: {e}")

    def mostrar(self):
        no_empleado = self.entry_empleado.get()
        try:
            # Verificar si el número de empleado existe en la base de datos
            self.cursor.execute("SELECT COUNT(*) FROM Correos_Empleados WHERE No_De_Control = ?", (no_empleado,))
            empleado_existente = self.cursor.fetchone()[0]
            
            if empleado_existente:
                # Si el empleado existe, obtener y mostrar los correos asociados
                self.cursor.execute("SELECT Correo FROM Correos_Empleados WHERE No_De_Control = ?", (no_empleado,))
                correos = self.cursor.fetchall()
                if correos:
                    # Si existen correos registrados, mostrarlos en un messagebox
                    messagebox.showinfo("Correos", "\n".join(correo[0] for correo in correos))
                else:
                    # Si no hay correos registrados, enviar un mensaje indicándolo
                    messagebox.showinfo("Correos", "No hay correos registrados para este empleado.")
            else:
                # Si el empleado no existe, enviar un mensaje indicándolo
                messagebox.showinfo("Empleado", "El número de empleado no existe.")
        except pyodbc.Error as e:
            # Si ocurre un error al obtener los correos, mostrar un messagebox de error
            messagebox.showerror("Error", f"No se pudo obtener los correos: {e}")

    def eliminar(self):
        no_empleado = self.entry_empleado.get()
        try:
            # Verificar si el número de empleado existe en la base de datos
            self.cursor.execute("SELECT COUNT(*) FROM Correos_Empleados WHERE No_De_Control = ?", (no_empleado,))
            existencia = self.cursor.fetchone()[0]
            
            if existencia:
                # Si el número de empleado existe, proceder a eliminar los registros asociados
                self.cursor.execute("DELETE FROM Correos_Empleados WHERE No_De_Control = ?", (no_empleado,))
                self.connection.commit()
                messagebox.showinfo("Éxito", "Correos del empleado eliminados correctamente")
            else:
                # Si el número de empleado no existe, enviar un mensaje indicándolo
                messagebox.showinfo("Eliminar Correos", "El número de empleado especificado no existe en la base de datos.")
        except pyodbc.Error as e:
            # Si ocurre un error al eliminar los correos, mostrar un messagebox de error
            messagebox.showerror("Error", f"No se pudo eliminar los correos: {e}")


    def salir(self):
        self.connection.close()
        self.ventana.destroy()
