"""
Gestión de Base de Datos SQLite (SmartSpend)
Módulo ligero, portable y multi-usuario con autenticación integrada.
"""

import sqlite3
import os
import hashlib
from datetime import datetime, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "finanzas.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password: str) -> str:
    """Hashea la contraseña con SHA-256 y salting para almacenamiento seguro"""
    salt = "smartspend_salt_2026"
    return hashlib.sha256((password + salt).encode("utf-8")).hexdigest()

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    # 1. Tabla de Usuarios
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombres TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        correo TEXT UNIQUE NOT NULL,
        edad INTEGER NOT NULL,
        password_hash TEXT NOT NULL,
        creado_en TEXT NOT NULL
    );
    """)
    
    # 2. Tabla de Transacciones (con usuario_id)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transacciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario_id INTEGER DEFAULT 1,
        fecha TEXT NOT NULL,
        tipo TEXT NOT NULL,
        descripcion TEXT NOT NULL,
        categoria TEXT NOT NULL,
        monto_pen REAL NOT NULL,
        monto_usd REAL DEFAULT 0.0,
        metodo_pago TEXT NOT NULL,
        es_anomalia INTEGER DEFAULT 0,
        creado_en TEXT NOT NULL
    );
    """)
    
    # Migración defensiva: asegurar que exista columna usuario_id si la tabla ya existía
    cursor.execute("PRAGMA table_info(transacciones);")
    columnas = [col["name"] for col in cursor.fetchall()]
    if "usuario_id" not in columnas:
        cursor.execute("ALTER TABLE transacciones ADD COLUMN usuario_id INTEGER DEFAULT 1;")
    
    # 3. Tabla de Presupuestos mensuales por categoría
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS presupuestos_categoria (
        categoria TEXT PRIMARY KEY,
        monto_limite_pen REAL NOT NULL
    );
    """)
    
    # 4. Tabla de Caché de Tipo de Cambio Externo
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cache_tipo_cambio (
        moneda TEXT PRIMARY KEY,
        tasa_pen REAL NOT NULL,
        actualizado_en TEXT NOT NULL
    );
    """)
    
    conn.commit()
    
    # 5. Crear usuario Demo por defecto si no hay usuarios
    cursor.execute("SELECT COUNT(*) as count FROM usuarios")
    if cursor.fetchone()["count"] == 0:
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("""
        INSERT INTO usuarios (nombres, apellidos, correo, edad, password_hash, creado_en)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "David",
            "Ortiz Mamani",
            "demo@smartspend.com",
            22,
            hash_password("demo123"),
            now_str
        ))
        conn.commit()
    
    # 6. Presupuestos por defecto
    cursor.execute("SELECT COUNT(*) as count FROM presupuestos_categoria")
    if cursor.fetchone()["count"] == 0:
        presupuestos_default = [
            ("Alimentación", 350.0),
            ("Transporte", 120.0),
            ("Educación/Materiales", 150.0),
            ("Vivienda/Pensión", 350.0),
            ("Salud", 50.0),
            ("Entretenimiento", 80.0),
            ("Gastos Hormiga", 45.0),
            ("Servicios/Tecnología", 60.0)
        ]
        cursor.executemany(
            "INSERT INTO presupuestos_categoria (categoria, monto_limite_pen) VALUES (?, ?)",
            presupuestos_default
        )
        conn.commit()
        
    # 7. Asignar transacciones de prueba existentes al usuario demo (id=1)
    cursor.execute("UPDATE transacciones SET usuario_id = 1 WHERE usuario_id IS NULL OR usuario_id = 0")
    conn.commit()
    
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Base de datos SQLite multi-usuario inicializada correctamente.")
