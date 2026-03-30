from cProfile import label
import tkinter as tk
import pyodbc
from tkinter import E, messagebox, ttk
from CorreoEmpleado import VentanaEmpleado
from TelefonoEmpleado import VentanaEmpleado2


class Empleados:
    def __init__(self, ventana, puesto, usa):
        self.ven = ventana
        self.puesto2 = puesto
        self.usuario2 = usa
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
            self.root.destroy()

        self.crear_titulo()
        self.crear_widgets()

        boton_salir = tk.Button(self.ventanaP, text="Salir", cursor="hand2", command=self.salir, bg="RED", fg="#ECF0F1",
                                font=("Arial", 14, "bold"))
        boton_salir.place(relx=0.5, rely=0.9, anchor=tk.CENTER)

        self.ventanaP.mainloop()

    def crear_titulo(self):
        marco_titulo = tk.Frame(self.ventanaP, bg="#34495E", bd=2, relief=tk.SUNKEN)
        marco_titulo.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        titulo = tk.Label(marco_titulo, text="Empleados", font=("Arial", 28, "bold"), bg="#34495E", fg="#ECF0F1")
        titulo.pack(padx=20, pady=10)

    def crear_widgets(self):
        # Etiquetas y Entradas
        label_empleado = tk.Label(self.ventanaP, text="No. de Empleado", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_empleado.place(relx=0.15, rely=0.2, anchor=tk.CENTER)
        self.entry_empleado = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_empleado.place(relx=0.4, rely=0.2, anchor=tk.CENTER)

        label_nombre = tk.Label(self.ventanaP, text="Nombre", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_nombre.place(relx=0.15, rely=0.3, anchor=tk.CENTER)
        self.entry_nombre = tk.Entry(self.ventanaP, font=("Arial", 12))
        self.entry_nombre.place(relx=0.4, rely=0.3, anchor=tk.CENTER)

        label_contrasena = tk.Label(self.ventanaP, text="Contraseña", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_contrasena.place(relx=0.15, rely=0.4, anchor=tk.CENTER)
        self.entry_contrasena = tk.Entry(self.ventanaP, font=("Arial", 12), show="*")
        self.entry_contrasena.place(relx=0.4, rely=0.4, anchor=tk.CENTER)

        label_puesto = tk.Label(self.ventanaP, text="Puesto", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_puesto.place(relx=0.15, rely=0.5, anchor=tk.CENTER)
        self.puesto = tk.StringVar()
        self.entry_puesto = tk.OptionMenu(self.ventanaP, self.puesto, "Gerente", "Supervisor", "Cajero")
        self.entry_puesto.place(relx=0.3, rely=0.5, anchor=tk.CENTER)

        # Botones
        boton_agregar_telefono = tk.Button(self.ventanaP, text="Agregar Teléfono", cursor="hand2",
                                           command=self.agregar_telefono, bg="#3F90B7", fg="#ECF0F1",
                                           font=("Arial", 12, "bold"))
        boton_agregar_telefono.place(relx=0.7, rely=0.35, anchor=tk.CENTER)

        boton_agregar_correo = tk.Button(self.ventanaP, text="Agregar Correo", cursor="hand2",
                                         command=self.agregar_correo, bg="#3F90B7", fg="#ECF0F1",
                                         font=("Arial", 12, "bold"))
        boton_agregar_correo.place(relx=0.7, rely=0.45, anchor=tk.CENTER)

        boton_agregar = tk.Button(self.ventanaP, text="Agregar", cursor="hand2", command=self.agregar_empleado,
                                  bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_agregar.place(relx=0.3, rely=0.65, anchor=tk.CENTER)

        boton_buscar = tk.Button(self.ventanaP, text="Buscar", cursor="hand2", command=self.buscar_empleados,
                                 bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_buscar.place(relx=0.3, rely=0.75, anchor=tk.CENTER)

        boton_mostrar = tk.Button(self.ventanaP, text="Mostrar", cursor="hand2", command=self.boton_mostrar_click,
                                  bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_mostrar.place(relx=0.5, rely=0.65, anchor=tk.CENTER)

        boton_modificar = tk.Button(self.ventanaP, text="Modificar", cursor="hand2", command=self.modificar_empleado,
                                    bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_modificar.place(relx=0.7, rely=0.65, anchor=tk.CENTER)

        boton_eliminar = tk.Button(self.ventanaP, text="Eliminar", cursor="hand2", command=self.eliminar_empleado,
                                   bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_eliminar.place(relx=0.7, rely=0.75, anchor=tk.CENTER)

        boton_ayuda= tk.Button(self.ventanaP, text="?", cursor="hand2", command=self.ayuda, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_ayuda.place(relx=0.922, rely=0.0550, anchor=tk.CENTER)

        
        if self.puesto2 == "Cajero":
            self.entry_empleado.insert(0, self.usuario2)
            self.entry_empleado.config(state="disabled")
            boton_eliminar.config(state="disabled")
            boton_agregar.config(state="disabled")
            boton_buscar.config(state="disabled")
            self.entry_puesto.config(state="disabled")

        if self.puesto2 == "Supervisor":
            boton_eliminar.config(state="disabled")

    def buscar_empleados(self):
        try:
            self.cursor.execute("SELECT * FROM Empleados")
            empleados = self.cursor.fetchall()
            if empleados:
                info_empleados = ""
                for empleado in empleados:
                    info_empleados += f"No. de Control: {empleado[0]}\nNombre: {empleado[1]}\nContraseña: {empleado[2]}\nPuesto: {empleado[3]}\n\n"
                messagebox.showinfo("Información de Empleados", info_empleados)
            else:
                messagebox.showinfo("Información", "No hay empleados registrados en la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información de los empleados: {e}")

    def agregar_empleado(self):
        no_de_control = self.entry_empleado.get()
        nombre = self.entry_nombre.get()
        contraseña = self.entry_contrasena.get()
        puesto = self.puesto.get()

        # Validar que no haya número de control en la base de datos
        try:
            self.cursor.execute("SELECT * FROM Empleados WHERE No_De_Control = ?", (no_de_control,))
            empleado_existente = self.cursor.fetchone()
            if empleado_existente:
                messagebox.showerror("Error", "El número de control ya existe en la base de datos.")
                return  # Salir del método si ya existe el empleado
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo verificar el número de control en la base de datos: {e}")
            return  # Salir del método si hay un error en la base de datos

        # Validar que el nombre no tenga números
        if any(char.isdigit() for char in nombre):
            messagebox.showerror("Error", "El nombre no puede contener números.")
            return  # Salir del método si el nombre tiene números

        # Convertir el nombre a título (primera letra en mayúscula y el resto en minúscula)
        nombre = nombre.title()

        # Validar que no haya campos vacíos
        if not all((no_de_control, nombre, contraseña, puesto)):
            messagebox.showerror("Error", "Por favor, complete todos los campos.")
            return  # Salir del método si hay campos vacíos

        # Continuar con la inserción del empleado si pasa todas las validaciones
        try:
            self.cursor.execute("INSERT INTO Empleados (No_De_Control, Nombre, Contraseña, puesto) VALUES (?, ?, ?, ?)",
                                (no_de_control, nombre, contraseña, puesto))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Empleado agregado correctamente a la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo agregar el empleado a la base de datos: {e}")

    def mostrar_empleados(self, no_de_control):
        try:
            self.cursor.execute("SELECT * FROM Empleados WHERE No_De_Control = ?", (no_de_control,))
            empleado = self.cursor.fetchone()
            if empleado:
                messagebox.showinfo("Información de Empleado",
                                    f"No. de Control: {empleado[0]}\nNombre: {empleado[1]}\nContraseña: {empleado[2]}\nPuesto: {empleado[3]}")
            else:
                messagebox.showinfo("Información", "No se encontró al empleado con el número de control proporcionado.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información del empleado: {e}")

    def boton_mostrar_click(self):
        no_de_control = self.entry_empleado.get()
        self.mostrar_empleados(no_de_control)

    def ayuda(self):
        messagebox.showinfo("Ayuda", "No. de Empleado:[ EMP-001 ]\nNombre: [ JUAN ][ Juan ]\nApellido: [ PEREZ ][ Perez ]\n\nTODOS LOS CAMPOS SON OBLIGATORIOS\n ")


    def eliminar_empleado(self):
        no_de_control = self.entry_empleado.get()
        try:
            # Verificar si el empleado tiene registros de teléfono
            self.cursor.execute("SELECT * FROM Telefonos_Empleados WHERE No_De_Control = ?", (no_de_control,))
            telefonos = self.cursor.fetchall()
            if telefonos:
                # Eliminar los registros de teléfono del empleado
                self.cursor.execute("DELETE FROM Telefonos_Empleados WHERE No_De_Control = ?", (no_de_control,))

            # Verificar si el empleado tiene registros de correo electrónico
            self.cursor.execute("SELECT * FROM Correos_Empleados WHERE No_De_Control = ?", (no_de_control,))
            correos = self.cursor.fetchall()
            if correos:
                # Eliminar los registros de correo electrónico del empleado
                self.cursor.execute("DELETE FROM Correos_Empleados WHERE No_De_Control = ?", (no_de_control,))

            # Eliminar al empleado de la tabla Empleados
            self.cursor.execute("DELETE FROM Empleados WHERE No_De_Control = ?", (no_de_control,))
            self.connection.commit()

            messagebox.showinfo("Éxito", "Empleado eliminado correctamente de la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo eliminar el empleado de la base de datos: {e}")

    def modificar_empleado(self):
        no_de_control = self.entry_empleado.get()
        nombre = self.entry_nombre.get()
        contraseña = self.entry_contrasena.get()
        puesto = self.puesto.get()

        # Validar que el nombre no tenga números
        if any(char.isdigit() for char in nombre):
            messagebox.showerror("Error", "El nombre no puede contener números.")
            return  # Salir del método si el nombre tiene números

        # Convertir el nombre a título (primera letra en mayúscula y el resto en minúscula)
        nombre = nombre.title()

        # Validar que no haya campos vacíos
        if not all((no_de_control, nombre, contraseña, puesto)):
            messagebox.showerror("Error", "Por favor, complete todos los campos.")
            return  # Salir del método si hay campos vacíos

        # Continuar con la modificación del empleado si pasa todas las validaciones
        try:
            self.cursor.execute("UPDATE Empleados SET Nombre = ?, Contraseña = ?, puesto = ? WHERE No_De_Control = ?",
                                (nombre, contraseña, puesto, no_de_control))
            self.connection.commit()
            messagebox.showinfo("Éxito", "Datos del empleado actualizados correctamente en la base de datos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo actualizar los datos del empleado en la base de datos: {e}")

    def agregar_telefono(self):

        v = VentanaEmpleado2(self.usuario2,self.puesto2)

    def agregar_correo(self):

        v = VentanaEmpleado(self.usuario2,self.puesto2)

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

    def create_tables(self):
        try:
            self.cursor.execute('''
                IF NOT EXISTS (SELECT * FROM sys.tables WHERE name='Empleados')
                BEGIN
                    CREATE TABLE Empleados (
                        No_De_Control VARCHAR(20) PRIMARY KEY,
                        Nombre VARCHAR(100),
                        Contraseña VARCHAR(50),
                        puesto VARCHAR(25)
                    );
                END
            ''')

            self.cursor.execute('''
                IF NOT EXISTS (SELECT * FROM sys.tables WHERE name='Telefonos_Empleados')
                BEGIN
                    CREATE TABLE Telefonos_Empleados (
                        No_De_Control VARCHAR(20),
                        Telefono VARCHAR(15),
                        FOREIGN KEY (No_De_Control) REFERENCES Empleados(No_De_Control)
                    );
                END
            ''')

            self.cursor.execute('''
                IF NOT EXISTS (SELECT * FROM sys.tables WHERE name='Correos_Empleados')
                BEGIN
                    CREATE TABLE Correos_Empleados (
                        No_De_Control VARCHAR(20),
                        Correo VARCHAR(100),
                        FOREIGN KEY (No_De_Control) REFERENCES Empleados(No_De_Control)
                    );
                END
            ''')

            self.connection.commit()
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"Error al crear las tablas: {e}")


if __name__ == "__main__":
    obj = Empleados(None, "Gerente", "EMP-001")
    obj.create_tables()