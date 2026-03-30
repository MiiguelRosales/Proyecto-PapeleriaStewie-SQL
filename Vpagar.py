import pyodbc
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class VentanaDePago:
    
    def __init__(self, ventana, total, selected_items, vanda, usuario):
        self.total = total
        self.usuario = usuario
        self.van = vanda
        self.selected_items = selected_items
        self.vvv = ventana
        self.ventana = tk.Toplevel(ventana)
        self.ventana.title("Ventana de Pago")
        self.ventana.geometry("400x300")
        self.ventana.config(bg="#283747")

        self.crear_interfaz()

        self.ventana.mainloop()

    def pagar(self):
        try:
            pagar = float(self.pagar_entry.get())

            if pagar < 0:
                raise ValueError("El monto no puede ser negativo.")
            elif pagar < self.total:
                raise ValueError("El monto ingresado es menor que el total a pagar.")

            cambio = pagar - self.total

            # Obtener información del cliente y fecha actual
            cliente = self.selected_items[-1]  # Asumiendo que el cliente está en la última posición
            fecha_venta = datetime.now().strftime('%Y-%m-%d')
            
            # Actualizar la base de datos
            try:
                connection = pyodbc.connect('DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;')
                cursor = connection.cursor()

                for item in self.selected_items[:-1]:  # Excluir el último elemento que es el cliente
                    codigo_producto = item[0]
                    cantidad = item[3]
                    precio_unitario = item[4]
                    total_venta = item[5]

                    # Actualizar la cantidad de productos en la base de datos
                    cursor.execute("UPDATE Productos SET Cantidad = Cantidad - ? WHERE Codigo_Producto = ?", (cantidad, codigo_producto))
                    connection.commit()

                    # Insertar la venta en la tabla Venta si el cliente no es anónimo
                    no_venta = self.generar_no_venta(cursor)
                    cursor.execute("""
                        INSERT INTO Venta (No_Venta, No_de_COntrol, Clave_cliente, Codigo_Producto, Fecha_Venta, Cantidad, Precio_Unitario, Total_Venta)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """, (no_venta, self.usuario ,cliente, codigo_producto, fecha_venta, cantidad, precio_unitario, total_venta))
                    connection.commit()

                connection.close()
            except pyodbc.Error as e:
                messagebox.showerror("Error de Base de Datos", f"No se pudo actualizar la base de datos: {e}")
                return

            messagebox.showinfo("Pago Exitoso", f"Compra realizada exitosamente. Cambio: ${cambio:.2f}")
            self.cancelar()

        except ValueError as ve:
            messagebox.showerror("Error", str(ve))
        except Exception as e:
            messagebox.showerror("Error", f"Por favor ingrese un valor numérico válido. Error: {e}")

    def generar_no_venta(self, cursor):
        cursor.execute("SELECT COUNT(*) FROM Venta")
        count = cursor.fetchone()[0] + 1
        return f"V{count:07d}"

    def crear_interfaz(self):
        # Crear y colocar los campos de texto y etiquetas
        tk.Label(self.ventana, text="Total", bg="#283747", fg="#ECF0F1", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10)
        self.total_label = tk.Label(self.ventana, text=self.total, bg="#283747", fg="#ECF0F1", font=("Arial", 12))  # Valor fijo de ejemplo
        self.total_label.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.ventana, text="Pagar", bg="#283747", fg="#ECF0F1", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10)
        self.pagar_entry = tk.Entry(self.ventana, font=("Arial", 12))
        self.pagar_entry.grid(row=1, column=1, padx=10, pady=10)

        # Crear y colocar los botones
        pagar_button = tk.Button(self.ventana, text="Pagar", command=self.pagar, bg="#3498DB", fg="#ECF0F1", font=("Arial", 12, "bold"))
        pagar_button.grid(row=3, column=0, padx=10, pady=10)

        atras_button = tk.Button(self.ventana, text="Atrás", command=self.atras, bg="#3498DB", fg="#ECF0F1", font=("Arial", 12, "bold"))
        atras_button.grid(row=3, column=1, padx=10, pady=10)

        cancelar_button = tk.Button(self.ventana, text="Cancelar", command=self.cancelar, bg="#E74C3C", fg="#ECF0F1", font=("Arial", 12, "bold"))
        cancelar_button.grid(row=3, column=2, padx=10, pady=10)

    def atras(self):
        self.ventana.destroy()

    def cancelar(self):
        self.ventana.destroy()
        self.vvv.destroy()
        self.van.deiconify()

