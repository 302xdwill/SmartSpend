"""
Router de Minería de Datos y Machine Learning (SmartSpend)
Endpoints que exponen los 4 modelos entrenados bajo la metodología CRISP-DM.
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import os
import json
from ..models import (
    CategorizeRequest,
    CategorizeResponse,
    AnomalyCheckRequest,
    AnomalyCheckResponse,
    ProjectionResponse,
    FinancialProfileResponse
)
from ..services.ml_service import (
    auto_categorizar_gasto,
    verificar_anomalia_gasto,
    predecir_balance_cierre,
    obtener_perfil_cluster
)
from ..services.finance_service import obtener_resumen_financiero_completo

router = APIRouter(prefix="/api/ml", tags=["Minería de Datos / Machine Learning"])

@router.post("/categorize", response_model=CategorizeResponse, summary="[Modelo 1] Auto-categorización NLP de gastos")
def clasificar_gasto_texto(payload: CategorizeRequest):
    """
    Recibe la descripción en lenguaje natural de un gasto y utiliza un pipeline
    de TF-IDF + Random Forest Classifier (Accuracy 97.5%) para predecir
    la categoría correspondiente entre las 8 clases universitarias.
    """
    try:
        resultado = auto_categorizar_gasto(payload.descripcion)
        return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en categorización ML: {str(e)}")

@router.post("/check-anomaly", response_model=AnomalyCheckResponse, summary="[Modelo 2] Detección de gastos anómalos (Isolation Forest)")
def evaluar_anomalia(payload: AnomalyCheckRequest):
    """
    Evalúa si un monto en Soles es estadísticamente inusual o desmedido
    para la categoría seleccionada mediante un ensamble de Isolation Forest.
    """
    try:
        resultado = verificar_anomalia_gasto(
            monto_pen=payload.monto_pen,
            categoria=payload.categoria
        )
        return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error evaluando anomalía: {str(e)}")

@router.get("/projection", response_model=ProjectionResponse, summary="[Modelo 3] Proyección de Balance Fin de Mes y Riesgo")
def proyectar_balance(
    usuario_id: int = Query(1, description="ID del usuario activo"),
    dia: Optional[int] = Query(None, ge=1, le=30, description="Día del mes actual (1-30)")
):
    """
    Utiliza el regresor Random Forest para proyectar el balance del estudiante
    al cierre del día 30, alertando sobre déficit financiero anticipado.
    """
    try:
        resumen = obtener_resumen_financiero_completo(usuario_id=usuario_id)
        kpis = resumen["kpis"]
        from datetime import datetime
        dia_eval = dia or datetime.now().day
        
        proj = predecir_balance_cierre(
            dia_actual=dia_eval,
            ingresos_totales=kpis["total_ingresos_pen"],
            gastos_acumulados=kpis["total_gastos_pen"]
        )
        return proj
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en proyección ML: {str(e)}")

@router.get("/profile", response_model=FinancialProfileResponse, summary="[Modelo 4] Segmentación de Hábitos Financieros (K-Means)")
def clasificar_perfil_cluster(
    usuario_id: int = Query(1, description="ID del usuario activo")
):
    """
    Aplica clustering no supervisado K-Means para clasificar al estudiante
    en uno de los 4 perfiles arquetípicos y emitir recomendaciones personalizadas.
    """
    try:
        resumen = obtener_resumen_financiero_completo(usuario_id=usuario_id)
        kpis = resumen["kpis"]
        
        gasto = kpis["total_gastos_pen"]
        ingreso = kpis["total_ingresos_pen"]
        pct_h = kpis["porcentaje_gastos_hormiga"] / 100.0
        ratio_ahorro = (ingreso - gasto) / ingreso if ingreso > 0 else 0.0
        
        perfil = obtener_perfil_cluster(
            gasto_mensual=gasto,
            pct_hormiga=pct_h,
            ratio_ahorro=ratio_ahorro,
            variabilidad=15.0 if gasto > 0 else 0.0
        )
        return perfil
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en clustering de perfiles: {str(e)}")

@router.get("/metrics", summary="Métricas de Evaluación CRISP-DM de los Modelos")
def ver_metricas_evaluacion():
    """Retorna las métricas cuantitativas generadas durante la fase 05 de CRISP-DM."""
    metrics_path = os.path.join(os.path.dirname(__file__), "..", "..", "ml_models", "metricas_evaluacion.json")
    if os.path.exists(metrics_path):
        with open(metrics_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"mensaje": "Métricas no encontradas. Ejecute train_models.py para generarlas."}
