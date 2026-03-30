import tkinter as tk
from tkinter import messagebox
from Vclientes import Clientes
from Vempleados import Empleados
from Vproductos import Productos
from Vproveedores import Proveedores
from Vventas import Ventas
from Vsurte import Surte
from MostrarVentas import MostrarVenta

import tkinter as tk
import pyodbc
from tkinter import messagebox

class PrincipalPapeleria:
    def __init__(self, puesto, usa):
        self.puesto = puesto
        self.usuario = usa
        self.ventanaP = tk.Tk()
        self.ventanaP.title("Papeleria Stewie")
        self.ventanaP.geometry("700x850+600+30")
        self.ventanaP.config(bg="#283747")

        self.crear_titulo()
        self.crear_botones()

        if self.puesto == "Cajero":
            self.boton6.config(state="disabled")
            self.boton7.config(state="disabled")
        
        boton_salir = tk.Button(self.ventanaP, text="Salir", cursor="hand2", command=self.salir, bg="#E74C3C", fg="#ECF0F1", font=("Arial", 14, "bold"))
        boton_salir.place(relx=0.5, rely=0.9, anchor=tk.CENTER)

        try:
            self.connection = pyodbc.connect('DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
            self.cursor = self.connection.cursor()
        except pyodbc.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos: {e}")
            self.ventanaP.destroy()
            self.ven.deiconify()

        self.mostrar_inventario_bajo()

        self.ventanaP.mainloop()

    def crear_titulo(self):
        marco_titulo = tk.Frame(self.ventanaP, bg="#34495E", bd=2, relief=tk.SUNKEN)
        marco_titulo.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        titulo = tk.Label(marco_titulo, text="Papeleria Stewie", font=("Arial", 28, "bold"), bg="#34495E", fg="#ECF0F1")
        titulo.pack(padx=20, pady=10)


    def crear_botones(self):
        botones_frame = tk.Frame(self.ventanaP, bg="#283747")
        botones_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.boton1 = tk.Button(botones_frame, text="Ventas", cursor="hand2", bg="#2B6690", fg="#ECF0F1",
                                activebackground="#2980B9", activeforeground="#ECF0F1", width=15, height=2,
                                font=("Arial", 14, "bold"), command=self.ventas)
        self.boton1.grid(row=0, column=0, pady=10)

        self.boton2 = tk.Button(botones_frame, text="Productos", cursor="hand2", bg="#2B6690", fg="#ECF0F1",
                                activebackground="#2980B9", activeforeground="#ECF0F1", width=15, height=2,
                                font=("Arial", 14, "bold"), command=self.productos)
        self.boton2.grid(row=1, column=0, pady=10)

        self.boton3 = tk.Button(botones_frame, text="Empleados", cursor="hand2", bg="#2B6690", fg="#ECF0F1",
                                activebackground="#2980B9", activeforeground="#ECF0F1", width=15, height=2,
                                font=("Arial", 14, "bold"), command=self.empleados)
        self.boton3.grid(row=2, column=0, pady=10)

        self.boton4 = tk.Button(botones_frame, text="Clientes", cursor="hand2", bg="#2B6690", fg="#ECF0F1",
                                activebackground="#2980B9", activeforeground="#ECF0F1", width=15, height=2,
                                font=("Arial", 14, "bold"), command=self.clientes)
        self.boton4.grid(row=3, column=0, pady=10)

        self.boton5 = tk.Button(botones_frame, text="Proveedores", cursor="hand2", bg="#2B6690", fg="#ECF0F1",
                                activebackground="#2980B9", activeforeground="#ECF0F1", width=15, height=2,
                                font=("Arial", 14, "bold"), command=self.proveedores)
        self.boton5.grid(row=4, column=0, pady=10)

        self.boton6 = tk.Button(botones_frame, text="Surte", cursor="hand2", bg="#2B6690", fg="#ECF0F1",
                                activebackground="#2980B9", activeforeground="#ECF0F1", width=15, height=2,
                                font=("Arial", 14, "bold"), command=self.surte)
        self.boton6.grid(row=5, column=0, pady=10)
        
        self.boton7 = tk.Button(botones_frame, text="Mostar ventas", cursor="hand2", bg="#2B6690", fg="#ECF0F1",
                                activebackground="#2980B9", activeforeground="#ECF0F1", width=15, height=2,
                                font=("Arial", 14, "bold"), command=self.mostrar_ventas)
        self.boton7.grid(row=6, column=0, pady=10)

    def salir(self):
        self.ventanaP.destroy()

    def ventas(self):
        self.ventanaP.iconify()
        p=Ventas(self.ventanaP, self.usuario) 

    def productos(self):
        self.ventanaP.iconify()
        p=Productos(self.ventanaP,self.puesto)
    
    def empleados(self):
        self.ventanaP.iconify()
        p=Empleados(self.ventanaP,self.puesto,self.usuario)
    
    def clientes(self):
        self.ventanaP.iconify()
        p=Clientes(self.ventanaP,self.puesto)
    
    def proveedores(self):      
        self.ventanaP.iconify()
        p=Proveedores(self.ventanaP,self.puesto)
        
    def surte(self):
        self.ventanaP.iconify()
        p=Surte(self.ventanaP)
    
    def mostrar_ventas(self):
        self.ventanaP.iconify()
        p=MostrarVenta(self.ventanaP)
    
    def mostrar_inventario_bajo(self):
        try:
            self.cursor.execute("SELECT Nombre FROM Productos WHERE Cantidad < stok_minimo")
            productos_bajos = self.cursor.fetchall()
            if productos_bajos:
                mensaje = "Productos con inventario bajo:\n"
                for producto in productos_bajos:
                    mensaje += f"- {producto[0]}\n"
                messagebox.showinfo("Inventario Bajo", mensaje)
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"No se pudo obtener la información de productos con inventario bajo: {e}")



if __name__ == "__main__":
    p=PrincipalPapeleria("Supervisor", "EMP-001")