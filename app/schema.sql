-- app/schema.sql

DROP TABLE IF EXISTS usuarios;
DROP TABLE IF EXISTS clientes;

CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    rol TEXT NOT NULL
);

CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    edad_adulto INTEGER,
    ocupacion TEXT,
    telefono TEXT,
    ciudad TEXT,
    edad_bebe INTEGER,
    correo TEXT,
    vendedor_id INTEGER,
    FOREIGN KEY (vendedor_id) REFERENCES usuarios (id)
);

CREATE TABLE recursos (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	titulo TEXT NOT NULL,
	descripcion TEXT,
	tipo TEXT,
	nombre_archivo TEXT NOT NULL
);
