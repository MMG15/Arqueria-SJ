import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS reservas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    fecha TEXT NOT NULL
                )''')
    c.execute('''CREATE TABLE IF NOT EXISTS productos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    precio REAL NOT NULL
                )''')
    conn.commit()
    conn.close()

def agregar_reserva(nombre, fecha):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO reservas (nombre, fecha) VALUES (?, ?)", (nombre, fecha))
    conn.commit()
    conn.close()

def obtener_productos():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT nombre, precio FROM productos")
    productos = c.fetchall()
    conn.close()
    return productos

def obtener_reservas():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT nombre, fecha FROM reservas")
    reservas = c.fetchall()
    conn.close()
    return reservas
