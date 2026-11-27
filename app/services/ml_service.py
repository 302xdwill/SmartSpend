"""
Servicio de Inferencia de Modelos de Minería de Datos (SmartSpend UPeU)
Carga y ejecución de los 4 modelos de Machine Learning desarrollados bajo CRISP-DM.
"""

import os
import pickle
import numpy as np
import pandas as pd
import warnings
import logging

warnings.filterwarnings("ignore")
logger = logging.getLogger(__name__)

MODELS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "ml_models")

_models = {}

def load_models():
    """Carga perezosa de los modelos serializados en memoria"""
    global _models
    if _models:
        return _models
        
    filenames = {
        "vectorizer": "vectorizer.pkl",
        "categorizador": "categorizador_rf.pkl",
        "le_categoria": "le_categoria.pkl",
        "scaler_anomalia": "scaler_anomalia.pkl",
        "detector_anomalias": "detector_anomalias.pkl",
        "predictor_balance": "predictor_balance.pkl",
        "scaler_cluster": "scaler_cluster.pkl",
        "segmentador_kmeans": "segmentador_kmeans.pkl"
    }
    
    for key, fname in filenames.items():
        path = os.path.join(MODELS_DIR, fname)
        if os.path.exists(path):
            with open(path, "rb") as f:
                _models[key] = pickle.load(f)
        else:
            logger.warning(f"Artefacto ML no encontrado: {path}")
            
    return _models

def auto_categorizar_gasto(descripcion: str) -> dict:
    """
    Modelo 1 (NLP + Random Forest):
    Predice la categoría de gasto a partir del texto ingresado por el universitario.
    """
    models = load_models()
    vec = models.get("vectorizer")
    clf = models.get("categorizador")
    
    if not vec or not clf:
        return {
            "categoria_predicha": "Gastos Hormiga",
            "confianza": 0.50,
            "probabilidades": {}
        }
        
    X_vec = vec.transform([descripcion.lower()])
    probas = clf.predict_proba(X_vec)[0]
    classes = clf.classes_
    
    max_idx = np.argmax(probas)
    cat_pred = classes[max_idx]
    confianza = float(probas[max_idx])
    
    prob_dict = {cls: round(float(p), 4) for cls, p in zip(classes, probas)}
    # Ordenar por probabilidad descendente
    prob_sorted = dict(sorted(prob_dict.items(), key=lambda item: item[1], reverse=True)[:4])
    
    return {
        "categoria_predicha": cat_pred,
        "confianza": round(confianza, 4),
        "probabilidades": prob_sorted
    }

def verificar_anomalia_gasto(monto_pen: float, categoria: str, es_fin_de_semana: int = 0, dia_mes: int = 15) -> dict:
    """
    Modelo 2 (Isolation Forest):
    Detecta si una transacción representa un gasto atípico o desmedido.
    """
    models = load_models()
    iso = models.get("detector_anomalias")
    le = models.get("le_categoria")
    scaler = models.get("scaler_anomalia")
    
    # Heurística base de protección si faltan modelos
    if not iso or not le or not scaler:
        es_anomalia = monto_pen > 150.0 and categoria not in ["Vivienda/Pensión", "Educación/Materiales"]
        return {
            "es_anomalia": bool(es_anomalia),
            "score": -0.1 if es_anomalia else 0.1,
            "advertencia": "Gasto inusualmente alto para el presupuesto promedio universitario" if es_anomalia else "Transacción dentro de los rangos normales"
        }
        
    try:
        if categoria in le.classes_:
            cat_enc = le.transform([categoria])[0]
        else:
            cat_enc = 0
            
        vector = np.array([[monto_pen, cat_enc, es_fin_de_semana, dia_mes]])
        vector_scaled = scaler.transform(vector)
        pred = iso.predict(vector_scaled)[0] # -1 = anomalia, 1 = normal
        score = iso.decision_function(vector_scaled)[0]
        
        # Considerar anomalía si IsolationForest lo marca O si excede los límites sensatos de la categoría
        es_anomalo = (pred == -1) or (monto_pen > 180.0 and categoria not in ["Vivienda/Pensión", "Educación/Materiales"])
        
        advertencia = (
            f"¡Alerta de Minería de Datos! Este monto (S/. {monto_pen:.2f}) es atípico para la categoría '{categoria}'. Podría desestabilizar tu presupuesto mensual."
            if es_anomalo else "Gasto habitual dentro de los patrones históricos de estudiantes universitarios."
        )
        
        return {
            "es_anomalia": bool(es_anomalo),
            "score": round(float(score), 4),
            "advertencia": advertencia
        }
    except Exception as e:
        logger.error(f"Error evaluando anomalía: {e}")
        return {"es_anomalia": False, "score": 0.0, "advertencia": "No se pudo evaluar anomalía."}

def predecir_balance_cierre(dia_actual: int, ingresos_totales: float, gastos_acumulados: float) -> dict:
    """
    Modelo 3 (Random Forest Regressor):
    Proyecta el balance de fin de mes y estima el riesgo de quiebra o déficit financiero.
    """
    dia_actual = max(1, min(30, dia_actual))
    dias_restantes = 30 - dia_actual

    if ingresos_totales == 0 and gastos_acumulados == 0:
        return {
            "dia_actual": dia_actual,
            "dias_restantes": dias_restantes,
            "ingresos_totales": 0.0,
            "gastos_acumulados": 0.0,
            "ritmo_diario_pen": 0.0,
            "balance_proyectado_fin_mes": 0.0,
            "estado_riesgo": "EN ESPERA DE MOVIMIENTOS",
            "mensaje_alerta": "Aún no has registrado transacciones este mes. Registra tus ingresos y gastos para activar la proyección predictiva de Machine Learning."
        }

    models = load_models()
    reg = models.get("predictor_balance")
    
    ritmo_diario = round(gastos_acumulados / dia_actual, 2) if dia_actual > 0 else 0.0
    
    if reg:
        vector = np.array([[dia_actual, ingresos_totales, gastos_acumulados, ritmo_diario, dias_restantes]])
        balance_proyectado = float(reg.predict(vector)[0])
    else:
        balance_proyectado = ingresos_totales - (gastos_acumulados + (ritmo_diario * dias_restantes))
        
    balance_proyectado = round(balance_proyectado, 2)
    
    # Determinar estado de riesgo
    if balance_proyectado < 0:
        estado_riesgo = "DÉFICIT / ALTO RIESGO"
        mensaje = f"Cuidado: Manteniendo tu ritmo actual de gasto (S/. {ritmo_diario:.2f}/día), terminarás el mes con un saldo negativo estimado de S/. {balance_proyectado:.2f}. Reduce salidas y gastos hormiga."
    elif balance_proyectado < 50.0:
        estado_riesgo = "ZONA VULNERABLE"
        mensaje = f"Atención: Terminarás el mes ajustado con un colchón de apenas S/. {balance_proyectado:.2f}. Evita compras imprevistas."
    else:
        estado_riesgo = "SUPERÁVIT SALUDABLE"
        mensaje = f"Excelente gestión: Tu proyección de ahorro para fin de mes es de S/. {balance_proyectado:.2f}. ¡Considera guardarlo en una cuenta de ahorros!"
        
    return {
        "dia_actual": dia_actual,
        "dias_restantes": dias_restantes,
        "ingresos_totales": ingresos_totales,
        "gastos_acumulados": gastos_acumulados,
        "ritmo_diario_pen": ritmo_diario,
        "balance_proyectado_fin_mes": balance_proyectado,
        "estado_riesgo": estado_riesgo,
        "mensaje_alerta": mensaje
    }

def obtener_perfil_cluster(gasto_mensual: float, pct_hormiga: float, ratio_ahorro: float, variabilidad: float) -> dict:
    """
    Modelo 4 (K-Means Clustering):
    Segmenta el comportamiento financiero del estudiante y sugiere planes de acción.
    """
    if gasto_mensual == 0 and pct_hormiga == 0 and ratio_ahorro == 0:
        return {
            "nombre_perfil": "Nuevo Usuario (En Inicio)",
            "descripcion": "Bienvenido a SmartSpend. Empieza a registrar tus ingresos y gastos para que el algoritmo de Clustering identifique tu patrón financiero.",
            "cluster_id": 1,
            "recomendaciones": [
                "Registra tu primer ingreso (mesada, trabajo, beca o transferencia).",
                "Anota cada gasto diario que realices para controlar tus finanzas.",
                "Mantén tus gastos hormiga por debajo del 10% para optimizar tu ahorro."
            ]
        }

    models = load_models()
    kmeans = models.get("segmentador_kmeans")
    scaler = models.get("scaler_cluster")
    
    perfiles_info = {
        0: {
            "nombre": "Ahorrador Prudente",
            "descripcion": "Estudiante con alta disciplina financiera, mantiene gastos hormiga mínimos y genera ahorro constante.",
            "recomendaciones": [
                "Mantén tu fondo de emergencia para imprevistos de matrícula o salud.",
                "Explora cuentas de ahorro a plazo fijo o fondos de inversión seguros.",
                "Felicidades por tu disciplina presupuestaria en el campus."
            ]
        },
        1: {
            "nombre": "Estudiante Equilibrado",
            "descripcion": "Gastos proporcionales a los ingresos familiares. Cumple con sus pagos sin caer en déficit frecuente.",
            "recomendaciones": [
                "Define una meta de ahorro formal de al menos el 10% mensual.",
                "Revisa suscripciones de streaming que no uses frecuentemente.",
                "Planifica compras de libros y materiales al inicio de semestre."
            ]
        },
        2: {
            "nombre": "Vulnerable por Gastos Hormiga",
            "descripcion": "Tu presupuesto se ve drenado silenciosamente por pequeñas compras diarias (snacks, café, gaseosas, mototaxis).",
            "recomendaciones": [
                "Lleva una botella de agua recargable y snacks desde casa al campus.",
                "Aplica la regla de esperar 24 horas antes de comprar caprichos.",
                "Fija un tope semanal en efectivo para compras de quiosco."
            ]
        },
        3: {
            "nombre": "En Riesgo Financiero / Sobregiro",
            "descripcion": "Tus egresos superan los ingresos mensuales disponibles. Riesgo inminente de no cubrir pensiones o alimentación.",
            "recomendaciones": [
                "URGENTE: Congela gastos no esenciales (salidas, entretenimiento, delivery).",
                "Busca oportunidades de ingresos adicionales (ayudantías, ventas en campus).",
                "Revisa de inmediato tus cuotas de pensión y conversa con tus padres o bienestar universitario."
            ]
        }
    }
    
    if kmeans and scaler:
        try:
            vec = np.array([[gasto_mensual, pct_hormiga, ratio_ahorro, variabilidad]])
            vec_s = scaler.transform(vec)
            cluster_id = int(kmeans.predict(vec_s)[0])
        except Exception:
            cluster_id = 2 if pct_hormiga > 0.15 else (3 if ratio_ahorro < 0 else 1)
    else:
        cluster_id = 2 if pct_hormiga > 0.15 else (3 if ratio_ahorro < 0 else 1)
        
    data = perfiles_info.get(cluster_id, perfiles_info[1])
    return {
        "nombre_perfil": data["nombre"],
        "descripcion": data["descripcion"],
        "cluster_id": cluster_id,
        "recomendaciones": data["recomendaciones"]
    }
