"""
Servicio de Lógica de Negocio Financiero (SmartSpend)
Cálculos de balance multi-usuario, multi-moneda (PEN/USD), desglose por categorías,
control de gastos hormiga y coordinación con modelos de Machine Learning.
"""

from datetime import datetime
from typing import Optional
from ..database import get_connection
from .external_api import convertir_pen_a_usd, convertir_usd_a_pen
from .ml_service import (
    auto_categorizar_gasto,
    verificar_anomalia_gasto,
    predecir_balance_cierre,
    obtener_perfil_cluster
)

def registrar_transaccion(data: dict, usuario_id: int = 1) -> dict:
    """Registra una transacción aplicando enriquecimiento por Machine Learning y conversión de moneda"""
    conn = get_connection()
    cursor = conn.cursor()
    
    uid = data.get("usuario_id") or usuario_id
    tipo = data.get("tipo", "Gasto")
    descripcion = data.get("descripcion", "").strip()
    moneda = data.get("moneda", "PEN").upper()
    
    # Manejo dinámico de moneda (Soles / Dólares)
    monto_raw = float(data.get("monto") if data.get("monto") is not None else data.get("monto_pen", 0.0))
    if moneda == "USD":
        monto_usd = round(monto_raw, 2)
        monto_pen = convertir_usd_a_pen(monto_usd)
    else:
        monto_pen = round(monto_raw, 2)
        monto_usd = convertir_pen_a_usd(monto_pen)
        
    categoria = data.get("categoria")
    metodo = data.get("metodo_pago", "Yape")
    fecha_str = data.get("fecha") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 1. Si es gasto y no especificó categoría, el modelo NLP predice automáticamente
    if tipo == "Gasto" and not categoria:
        pred_res = auto_categorizar_gasto(descripcion)
        categoria = pred_res["categoria_predicha"]
    elif tipo == "Ingreso":
        categoria = "Ingreso"
        
    # 2. Detectar anomalía financiera mediante Machine Learning (Isolation Forest)
    try:
        dt = datetime.strptime(fecha_str[:10], "%Y-%m-%d")
        es_fin_de_semana = 1 if dt.weekday() >= 5 else 0
        dia_mes = dt.day
    except Exception:
        es_fin_de_semana = 0
        dia_mes = 15
        
    if tipo == "Gasto":
        anom_res = verificar_anomalia_gasto(monto_pen, categoria, es_fin_de_semana, dia_mes)
        es_anomalia = 1 if anom_res["es_anomalia"] else 0
    else:
        es_anomalia = 0
        
    creado_en = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute("""
    INSERT INTO transacciones (usuario_id, fecha, tipo, descripcion, categoria, monto_pen, monto_usd, metodo_pago, es_anomalia, creado_en)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (uid, fecha_str, tipo, descripcion, categoria, monto_pen, monto_usd, metodo, es_anomalia, creado_en))
    
    nuevo_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return {
        "id": nuevo_id,
        "usuario_id": uid,
        "fecha": fecha_str,
        "tipo": tipo,
        "descripcion": descripcion,
        "categoria": categoria,
        "monto_pen": monto_pen,
        "monto_usd": monto_usd,
        "metodo_pago": metodo,
        "es_anomalia": es_anomalia,
        "creado_en": creado_en
    }

def listar_transacciones(usuario_id: int = 1, limit: int = 50, tipo: str = None, categoria: str = None) -> list:
    """Retorna el listado de transacciones recientes filtrado por usuario con opciones adicionales"""
    conn = get_connection()
    cursor = conn.cursor()
    
    query = "SELECT * FROM transacciones WHERE usuario_id = ?"
    params = [usuario_id]
    
    if tipo:
        query += " AND tipo = ?"
        params.append(tipo)
    if categoria:
        query += " AND categoria = ?"
        params.append(categoria)
        
    query += " ORDER BY fecha DESC LIMIT ?"
    params.append(limit)
    
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(r) for r in rows]

def eliminar_transaccion(transaccion_id: int, usuario_id: Optional[int] = None) -> bool:
    """Elimina una transacción por su ID (garantizando aislamiento de usuario si se especifica)"""
    conn = get_connection()
    cursor = conn.cursor()
    if usuario_id is not None:
        cursor.execute("DELETE FROM transacciones WHERE id = ? AND usuario_id = ?", (transaccion_id, usuario_id))
    else:
        cursor.execute("DELETE FROM transacciones WHERE id = ?", (transaccion_id,))
    afectados = cursor.rowcount
    conn.commit()
    conn.close()
    return afectados > 0

def actualizar_transaccion(transaccion_id: int, data: dict, usuario_id: Optional[int] = None) -> Optional[dict]:
    """Actualiza una transacción existente recalculando conversión de moneda y anomalías por ML"""
    conn = get_connection()
    cursor = conn.cursor()
    
    if usuario_id is not None:
        cursor.execute("SELECT * FROM transacciones WHERE id = ? AND usuario_id = ?", (transaccion_id, usuario_id))
    else:
        cursor.execute("SELECT * FROM transacciones WHERE id = ?", (transaccion_id,))
        
    row = cursor.fetchone()
    if not row:
        conn.close()
        return None
        
    actual = dict(row)
    tipo = data.get("tipo") or actual["tipo"]
    descripcion = (data.get("descripcion") or actual["descripcion"]).strip()
    categoria = data.get("categoria") or actual["categoria"]
    metodo = data.get("metodo_pago") or actual["metodo_pago"]
    fecha_str = data.get("fecha") or actual["fecha"]
    
    if tipo == "Ingreso":
        categoria = "Ingreso"
        
    # Recálculo de monto y moneda
    moneda = data.get("moneda")
    if moneda == "USD" and data.get("monto") is not None:
        monto_usd = round(float(data["monto"]), 2)
        monto_pen = convertir_usd_a_pen(monto_usd)
    elif data.get("monto") is not None:
        monto_pen = round(float(data["monto"]), 2)
        monto_usd = convertir_pen_a_usd(monto_pen)
    elif data.get("monto_pen") is not None:
        monto_pen = round(float(data["monto_pen"]), 2)
        monto_usd = convertir_pen_a_usd(monto_pen)
    else:
        monto_pen = actual["monto_pen"]
        monto_usd = actual["monto_usd"]
    
    try:
        dt = datetime.strptime(fecha_str[:10], "%Y-%m-%d")
        es_fin_de_semana = 1 if dt.weekday() >= 5 else 0
        dia_mes = dt.day
    except Exception:
        es_fin_de_semana = 0
        dia_mes = 15
        
    if tipo == "Gasto":
        anom_res = verificar_anomalia_gasto(monto_pen, categoria, es_fin_de_semana, dia_mes)
        es_anomalia = 1 if anom_res["es_anomalia"] else 0
    else:
        es_anomalia = 0
        
    cursor.execute("""
    UPDATE transacciones
    SET tipo = ?, descripcion = ?, categoria = ?, monto_pen = ?, monto_usd = ?, metodo_pago = ?, fecha = ?, es_anomalia = ?
    WHERE id = ?
    """, (tipo, descripcion, categoria, monto_pen, monto_usd, metodo, fecha_str, es_anomalia, transaccion_id))
    
    conn.commit()
    conn.close()
    
    return {
        "id": transaccion_id,
        "usuario_id": actual["usuario_id"],
        "fecha": fecha_str,
        "tipo": tipo,
        "descripcion": descripcion,
        "categoria": categoria,
        "monto_pen": monto_pen,
        "monto_usd": monto_usd,
        "metodo_pago": metodo,
        "es_anomalia": es_anomalia,
        "creado_en": actual["creado_en"]
    }

def obtener_resumen_financiero_completo(usuario_id: int = 1) -> dict:
    """
    Calcula el balance actual, presupuesto, gastos hormiga,
    proyección a fin de mes por ML y perfil de cluster para un usuario específico.
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # 1. Totales de ingresos y gastos del usuario
    cursor.execute("""
    SELECT tipo, SUM(monto_pen) as total_pen, SUM(monto_usd) as total_usd, COUNT(*) as cantidad 
    FROM transacciones 
    WHERE usuario_id = ? 
    GROUP BY tipo
    """, (usuario_id,))
    
    totales_tipo = {r["tipo"]: {"pen": r["total_pen"] or 0.0, "usd": r["total_usd"] or 0.0, "cant": r["cantidad"]} for r in cursor.fetchall()}
    
    ingresos_pen = totales_tipo.get("Ingreso", {}).get("pen", 0.0)
    ingresos_usd = totales_tipo.get("Ingreso", {}).get("usd", 0.0)
    gastos_pen = totales_tipo.get("Gasto", {}).get("pen", 0.0)
    gastos_usd = totales_tipo.get("Gasto", {}).get("usd", 0.0)
    balance_pen = round(ingresos_pen - gastos_pen, 2)
    balance_usd = round(ingresos_usd - gastos_usd, 2)
    
    # 2. Desglose por categoría de gastos y presupuesto
    cursor.execute("""
    SELECT t.categoria, SUM(t.monto_pen) as total_gastado, COUNT(*) as transacciones,
           COALESCE(p.monto_limite_pen, 100.0) as presupuesto_limite
    FROM transacciones t
    LEFT JOIN presupuestos_categoria p ON t.categoria = p.categoria
    WHERE t.usuario_id = ? AND t.tipo = 'Gasto'
    GROUP BY t.categoria
    ORDER BY total_gastado DESC
    """, (usuario_id,))
    cat_rows = cursor.fetchall()
    
    categorias_resumen = []
    gasto_hormiga_total = 0.0
    
    for r in cat_rows:
        cat_nom = r["categoria"]
        tot = round(r["total_gastado"], 2)
        pct = round((tot / gastos_pen * 100), 1) if gastos_pen > 0 else 0.0
        presupuesto = r["presupuesto_limite"]
        excedido = tot > presupuesto
        
        if cat_nom == "Gastos Hormiga":
            gasto_hormiga_total = tot
            
        categorias_resumen.append({
            "categoria": cat_nom,
            "total_pen": tot,
            "porcentaje": pct,
            "presupuesto_limite": presupuesto,
            "excedido": excedido,
            "transacciones_count": r["transacciones"]
        })
        
    pct_hormiga = round(gasto_hormiga_total / gastos_pen, 3) if gastos_pen > 0 else 0.0
    ratio_ahorro = round(balance_pen / ingresos_pen, 3) if ingresos_pen > 0 else 0.0
    
    # 3. Inferencia de Proyección Fin de Mes (Modelo 3 ML)
    dia_actual = datetime.now().day
    proyeccion_ml = predecir_balance_cierre(dia_actual, ingresos_pen, gastos_pen)
    
    # 4. Inferencia de Perfil Financiero (Modelo 4 Clustering ML)
    perfil_ml = obtener_perfil_cluster(
        gasto_mensual=gastos_pen,
        pct_hormiga=pct_hormiga,
        ratio_ahorro=ratio_ahorro,
        variabilidad=15.0 if gastos_pen > 0 else 0.0
    )
    
    # 5. Obtener transacciones anómalas recientes del usuario
    cursor.execute("SELECT * FROM transacciones WHERE usuario_id = ? AND es_anomalia = 1 ORDER BY fecha DESC LIMIT 5", (usuario_id,))
    anomalias_recientes = [dict(r) for r in cursor.fetchall()]
    
    conn.close()
    
    return {
        "kpis": {
            "balance_neto_pen": balance_pen,
            "balance_neto_usd": balance_usd,
            "total_ingresos_pen": round(ingresos_pen, 2),
            "total_ingresos_usd": round(ingresos_usd, 2),
            "total_gastos_pen": round(gastos_pen, 2),
            "total_gastos_usd": round(gastos_usd, 2),
            "gastos_hormiga_total_pen": round(gasto_hormiga_total, 2),
            "porcentaje_gastos_hormiga": round(pct_hormiga * 100, 1)
        },
        "desglose_categorias": categorias_resumen,
        "proyeccion_fin_de_mes": proyeccion_ml,
        "perfil_financiero": perfil_ml,
        "anomalias_detectadas": anomalias_recientes
    }
