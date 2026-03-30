from cProfile import label
import tkinter as tk
import pyodbc
from tkinter import messagebox, ttk
from menuPrincipal import PrincipalPapeleria

class LoginPape:

    def __init__(self):
        self.ventanaL = tk.Tk()
        self.ventanaL.title("Login")
        self.ventanaL.geometry("400x350+600+30")
        self.ventanaL.config(bg="#283747")

        self.crear_titulo()
        self.crear_campos()
        self.crear_botones()

        self.ventanaL.mainloop()

    def crear_titulo(self):
        marco_titulo = tk.Frame(self.ventanaL, bg="#34495E", bd=2, relief=tk.SUNKEN)
        marco_titulo.place(relx=0.5, rely=0.15, anchor=tk.CENTER)

        titulo = tk.Label(marco_titulo, text="Login", font=("Arial", 20, "bold"), bg="#34495E", fg="#ECF0F1")
        titulo.pack(padx=20, pady=10)

    def crear_campos(self):
        marco_campos = tk.Frame(self.ventanaL, bg="#283747")
        marco_campos.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        label_usuario = tk.Label(marco_campos, text="No. de control", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_usuario.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.entry_usuario = tk.Entry(marco_campos, font=("Arial", 12))
        self.entry_usuario.grid(row=0, column=1, padx=10, pady=10)

        label_contrasena = tk.Label(marco_campos, text="Contraseña", font=("Arial", 12), bg="#283747", fg="#ECF0F1")
        label_contrasena.grid(row=1, column=0, padx=10, pady=10, sticky="w")

        self.entry_contrasena = tk.Entry(marco_campos, font=("Arial", 12), show="*")
        self.entry_contrasena.grid(row=1, column=1, padx=10, pady=10)

    def crear_botones(self):
        marco_botones = tk.Frame(self.ventanaL, bg="#283747")
        marco_botones.place(relx=0.5, rely=0.8, anchor=tk.CENTER)

        boton_ingresar = tk.Button(marco_botones, text="Ingresar", cursor="hand2", command=self.ingresar, bg="#3F90B7", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_ingresar.grid(row=0, column=0, padx=10, pady=10)

        boton_salir = tk.Button(marco_botones, text="Salir", cursor="hand2", command=self.salir, bg="Red", fg="#ECF0F1", font=("Arial", 12, "bold"))
        boton_salir.grid(row=0, column=1, padx=10, pady=10)

    def ingresar(self):
        self.connection = pyodbc.connect(
                'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
        self.cursor = self.connection.cursor()
        
        try:
            usuario = self.entry_usuario.get()
            contrasena = self.entry_contrasena.get()

            self.cursor.execute("SELECT * FROM Empleados")
            empleados = self.cursor.fetchall()
            band = True
            if empleados:
                info_empleados = ""
                for empleado in empleados:

                    usa = empleado[0]
                    contra = empleado[2]
                    puesto = empleado[3]
                    if str(usuario) == str(usa) and contrasena == contra:
                        band = False
                        self.ventanaL.destroy()
                        p=PrincipalPapeleria(puesto, empleado[0])
                if band:
                    messagebox.showerror("Error", "Usuario o contraseña incorrectos.")
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información de los empleados: {e}")
            
        
    def salir(self):
        self.ventanaL.destroy()

obj = LoginPape()

"""
Gerente:

Empleados: Acceso completo para crear, modificar y eliminar empleados.
Proveedores: Acceso completo para gestionar proveedores.
Ventas: Acceso completo para ver y gestionar las ventas.
Clientes: Acceso completo para gestionar clientes.
Productos: Acceso completo para gestionar inventario y productos.
Surtir: Acceso completo para realizar pedidos a proveedores.

Supervisor:

Empleados: Acceso para ver y modificar empleados, pero no eliminar.
Proveedores: Acceso para ver y gestionar proveedores.
Ventas: Acceso completo para ver y gestionar las ventas.
Clientes: Acceso para ver y gestionar clientes.
Productos: Acceso completo para ver y gestionar inventario y productos.
Surtir: Acceso completo para realizar pedidos a proveedores.

Empleado:

Empleados: Acceso limitado para ver o modificar su propio perfil, no eliminar.
Proveedores: Acceso para ver proveedores, pero no gestionarlos.
Ventas: Acceso completo para realizar ventas.
Clientes: Acceso para ver y gestionar clientes, no eliminar.
Productos: Acceso para ver productos e inventario.
Surtir: No tiene acceso para realizar pedidos a proveedores.
"""