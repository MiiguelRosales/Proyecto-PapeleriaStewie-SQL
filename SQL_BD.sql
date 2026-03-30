create database PapeleriaStewie

use PapeleriaStewie


CREATE TABLE Empleados (
    No_De_Control VARCHAR(20) PRIMARY KEY,
    Nombre VARCHAR(100),
    Contraseña VARCHAR(50)
);

CREATE TABLE Telefonos_Empleados (
    No_De_Control VARCHAR(20),
    Telefono VARCHAR(15),
    PRIMARY KEY (No_De_Control, Telefono),
    FOREIGN KEY (No_De_Control) REFERENCES Empleados(No_De_Control)
);

CREATE TABLE Correos_Empleados (
    No_De_Control VARCHAR(20),
    Correo VARCHAR(100),
    PRIMARY KEY (No_De_Control, Correo),
    FOREIGN KEY (No_De_Control) REFERENCES Empleados(No_De_Control)
);


CREATE TABLE Clientes (
    Clave_cliente VARCHAR(20) PRIMARY KEY,
    Nombre VARCHAR(50),
    Apellido VARCHAR(50),
    Estado VARCHAR(20)
);

CREATE TABLE Telefonos_Clientes (
    Clave_cliente VARCHAR(20),
    Telefono VARCHAR(15),
    PRIMARY KEY (Clave_cliente, Telefono),
    FOREIGN KEY (Clave_cliente) REFERENCES Clientes(Clave_cliente)
);

CREATE TABLE Correos_Clientes (
    Clave_cliente VARCHAR(20),
    Correo VARCHAR(100),
    PRIMARY KEY (Clave_cliente, Correo),
    FOREIGN KEY (Clave_cliente) REFERENCES Clientes(Clave_cliente)
);

CREATE TABLE Proveedor (
    RFC VARCHAR(20) PRIMARY KEY,
    EMPRESA VARCHAR(50)
);
CREATE TABLE Telefonos_Proveedor (
    RFC VARCHAR(20),
    Telefono VARCHAR(20),
    PRIMARY KEY (RFC, Telefono),
    FOREIGN KEY (RFC) REFERENCES Proveedor(RFC)
);

CREATE TABLE Correos_Proveedor (
    RFC VARCHAR(20),
    Correo VARCHAR(50),
    PRIMARY KEY (RFC, Correo),
    FOREIGN KEY (RFC) REFERENCES Proveedor(RFC)
);


CREATE TABLE Productos (
    Codigo_Producto VARCHAR(10) PRIMARY KEY,
    Nombre VARCHAR(100),
    Marca VARCHAR(50),
    Cantidad INT,
    Precio DECIMAL(10, 2),
    Tipo VARCHAR(50)
);

CREATE TABLE Venta (
    No_Venta CHAR(8) PRIMARY KEY,
    No_de_Control VARCHAR(20),
    Clave_cliente VARCHAR(20),
    Codigo_Producto VARCHAR(10),
    Fecha_Venta DATE,
    Cantidad INT,
    Precio_Unitario MONEY,
    Total_Venta MONEY,
    FOREIGN KEY (No_de_Control) REFERENCES Empleados(No_De_Control),
    FOREIGN KEY (Clave_cliente) REFERENCES Clientes(Clave_cliente),
    FOREIGN KEY (Codigo_Producto) REFERENCES Productos(Codigo_Producto)
);


CREATE TABLE Surte (
	RFC VARCHAR(20),
	Codigo_Producto  VARCHAR(10),
	PRIMARY KEY (RFC, Codigo_Producto),
	FOREIGN KEY (RFC) REFERENCES Proveedor(RFC),
	FOREIGN KEY (Codigo_Producto) REFERENCES Productos(Codigo_Producto)
);

ALTER TABLE Empleados
ADD puesto VARCHAR(25);

ALTER TABLE Clientes
DROP COLUMN Estado;

ALTER TABLE Productos
ADD stok_minimo INT;