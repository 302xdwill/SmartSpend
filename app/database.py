"""
Gestión de Base de Datos SQLite (SmartSpend UPeU)
Módulo ligero, portable y sin dependencias externas pesadas.
"""

import sqlite3
import os
from datetime import datetime, timedelta
import random

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "finanzas.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    # Tabla de transacciones
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transacciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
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
    
    # Tabla de presupuestos mensuales por categoría
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS presupuestos_categoria (
        categoria TEXT PRIMARY KEY,
        monto_limite_pen REAL NOT NULL
    );
    """)
    
    # Tabla de caché de tipo de cambio externo
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cache_tipo_cambio (
        moneda TEXT PRIMARY KEY,
        tasa_pen REAL NOT NULL,
        actualizado_en TEXT NOT NULL
    );
    """)
    
    conn.commit()
    
    # Poblar presupuestos por defecto si está vacía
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
        
    # Poblar datos semilla de demostración si transacciones está vacía
    cursor.execute("SELECT COUNT(*) as count FROM transacciones")
    if cursor.fetchone()["count"] == 0:
        seed_data = [
            # Ingresos
            (datetime.now() - timedelta(days=24), "Ingreso", "Remesa mensual de mis padres para pension y comida", "Ingreso", 950.0, "Yape"),
            (datetime.now() - timedelta(days=15), "Ingreso", "Pago de ayudantía de laboratorio de cómputo UPeU", "Ingreso", 200.0, "Tarjeta Débito"),
            (datetime.now() - timedelta(days=8), "Ingreso", "Propina de fin de semana abuelita", "Ingreso", 50.0, "Efectivo"),
            
            # Gastos Vivienda y Educación
            (datetime.now() - timedelta(days=23), "Gasto", "Pago cuota mensual de habitacion alquiler frente upeu", "Vivienda/Pensión", 320.0, "Yape"),
            (datetime.now() - timedelta(days=20), "Gasto", "Separata y fotocopias curso Minería de Datos", "Educación/Materiales", 14.5, "Efectivo"),
            (datetime.now() - timedelta(days=16), "Gasto", "Cuaderno espiral a4 y resaltadores para parciales", "Educación/Materiales", 16.0, "Efectivo"),
            (datetime.now() - timedelta(days=12), "Gasto", "Anillado e impresion de proyecto final de sistemas", "Educación/Materiales", 22.0, "Yape"),
            
            # Gastos Alimentación
            (datetime.now() - timedelta(days=22), "Gasto", "Almuerzo menú comedor universitario UPeU", "Alimentación", 10.0, "Plin"),
            (datetime.now() - timedelta(days=21), "Gasto", "Desayuno pan con palta y avena cafeteria upeu", "Alimentación", 4.5, "Efectivo"),
            (datetime.now() - timedelta(days=19), "Gasto", "Almuerzo menu vegetariano restaurante campus", "Alimentación", 11.0, "Yape"),
            (datetime.now() - timedelta(days=17), "Gasto", "Compras de viveres y frutas mercado de Chosica", "Alimentación", 45.0, "Plin"),
            (datetime.now() - timedelta(days=14), "Gasto", "Cena chifa aeropuerto con amigos de grupo", "Alimentación", 16.0, "Yape"),
            (datetime.now() - timedelta(days=10), "Gasto", "Almuerzo menu economico entrada y segundo", "Alimentación", 9.5, "Efectivo"),
            (datetime.now() - timedelta(days=5), "Gasto", "Almuerzo comedor upeu menu completo", "Alimentación", 10.0, "Plin"),
            (datetime.now() - timedelta(days=2), "Gasto", "Cena hamburguesa artesanal descanso", "Alimentación", 15.0, "Yape"),
            
            # Gastos Transporte
            (datetime.now() - timedelta(days=22), "Gasto", "Pasaje combi chosicano ida y vuelta", "Transporte", 6.0, "Efectivo"),
            (datetime.now() - timedelta(days=18), "Gasto", "Recarga tarjeta tren electrico linea 1", "Transporte", 15.0, "Efectivo"),
            (datetime.now() - timedelta(days=13), "Gasto", "Mototaxi porton upeu a cuarto con lluvia", "Transporte", 3.0, "Efectivo"),
            (datetime.now() - timedelta(days=7), "Gasto", "Pasaje corredor rojo javier prado", "Transporte", 7.0, "Efectivo"),
            
            # Gastos Hormiga
            (datetime.now() - timedelta(days=21), "Gasto", "Gaseosa inka kola chica y galleta casino", "Gastos Hormiga", 3.5, "Efectivo"),
            (datetime.now() - timedelta(days=15), "Gasto", "Cafe de maquina upeu vaso descanso", "Gastos Hormiga", 2.0, "Efectivo"),
            (datetime.now() - timedelta(days=9), "Gasto", "Bolsa de piqueos snax y chicles", "Gastos Hormiga", 3.5, "Efectivo"),
            (datetime.now() - timedelta(days=3), "Gasto", "Botella de agua mineral helada quiosco", "Gastos Hormiga", 2.0, "Efectivo"),
            
            # Servicios y Salud
            (datetime.now() - timedelta(days=18), "Gasto", "Recarga claro paquete ilimitado 30 dias", "Servicios/Tecnología", 20.0, "Yape"),
            (datetime.now() - timedelta(days=11), "Gasto", "Paracetamol y pastillas antigripales botica", "Salud", 8.5, "Efectivo"),
            (datetime.now() - timedelta(days=6), "Gasto", "Suscripcion mensual spotify plan universitario", "Entretenimiento", 11.9, "Tarjeta Débito")
        ]
        
        for dt, tip, desc, cat, m_pen, met in seed_data:
            m_usd = round(m_pen / 3.75, 2)
            cursor.execute("""
            INSERT INTO transacciones (fecha, tipo, descripcion, categoria, monto_pen, monto_usd, metodo_pago, es_anomalia, creado_en)
            VALUES (?, ?, ?, ?, ?, ?, ?, 0, ?)
            """, (dt.strftime("%Y-%m-%d %H:%M:%S"), tip, desc, cat, m_pen, m_usd, met, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Base de datos SQLite inicializada exitosamente.")
