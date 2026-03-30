# 🏪 Punto de Venta - Papelería Stewie

Sistema de gestión de ventas e inventarios desarrollado en **Python** con interfaz gráfica en **Tkinter** y persistencia de datos en **SQL Server**. Este proyecto fue realizado para la materia de **Fundamentos de Bases de Datos**.

## 📋 Requisitos Previos

Antes de ejecutar la aplicación, es necesario tener instalado:
* **Python 3.x**
* **Microsoft SQL Server** (Instancia local)
* Librería **pyodbc**: se instala ejecutando `pip install pyodbc`

## 👥 Equipo de Desarrollo

* Juan Daniel Correa
* Jonathan David Herrera
* Miguel Angel Rosales
  
### 🔑 Configuración del Primer Acceso (Login)
Como las tablas se crean vacías, el sistema no te permitirá entrar hasta que exista al menos un empleado registrado. Ejecuta el siguiente comando en una **New Query** de SQL Server para crear tu usuario administrador:

```sql
USE PapeleriaStewie;
INSERT INTO Empleados (No_De_Control, Nombre, Contraseña, puesto)
VALUES ('miguel', 'Miguel Rosales', '12345', 'Admin');
Ahora podrás loguearte usando el usuario miguel y la contraseña 12345.

## 🗄️ Configuración de la Base de Datos (IMPORTANTE)

El sistema requiere una base de datos activa para funcionar. Sigue estos pasos para configurarla:

1. Abre **SQL Server Management Studio (SSMS)**.
2. Conéctate a tu servidor local (ej. `ASUS-MR`).
3. Localiza y ejecuta el script **`SQL_BD.sql`** incluido en este repositorio. Esto creará la base de datos `PapeleriaStewie` y sus tablas.

⚙️ Configuración del Código
En TODOS los archivos .py, asegúrate de que la cadena de conexión coincida con tu nombre de servidor. Si tu servidor es una instancia estándar, debe verse así:

Python
'DRIVER={SQL Server};SERVER=ASUS-MR;DATABASE=PapeleriaStewie;Trusted_Connection=yes;'
