"""
Router de Analítica Financiera y Consumo de APIs (SmartSpend)
Endpoints para resumen ejecutivo personalizado, presupuestos y consulta de tipo de cambio externo.
"""

from fastapi import APIRouter, HTTPException, Query
from ..services.finance_service import obtener_resumen_financiero_completo
from ..services.external_api import obtener_tipo_cambio
from ..models import ExchangeRateResponse, BudgetUpdate
from ..database import get_connection

router = APIRouter(prefix="/api/analytics", tags=["Analítica y APIs Externas"])

@router.get("/summary", summary="Resumen Financiero Integral Universitario por Usuario")
def obtener_resumen(usuario_id: int = Query(1, description="ID del usuario activo")):
    """
    Retorna el estado completo del presupuesto del estudiante:
    - Balance neto en Soles (PEN) y Dólares (USD).
    - Desglose y cumplimiento de presupuestos por categoría.
    - Diagnóstico de Gastos Hormiga.
    - Proyección predictiva de fin de mes (Modelo 3 ML).
    - Perfil financiero de cluster (Modelo 4 ML).
    - Listado de anomalías detectadas.
    """
    try:
        return obtener_resumen_financiero_completo(usuario_id=usuario_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generando resumen: {str(e)}")

@router.get("/exchange-rate", response_model=ExchangeRateResponse, summary="Consumo en tiempo real de API Externa de Tipo de Cambio")
def consultar_tipo_cambio():
    """
    Consume la API financiera internacional de tipo de cambio (USD / PEN / EUR).
    Muestra la tasa de conversión actualizada en vivo para transacciones y conversiones automáticas.
    """
    try:
        data = obtener_tipo_cambio()
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error consultando API externa: {str(e)}")

@router.post("/budgets", summary="Actualizar límite presupuestario por categoría")
def actualizar_presupuesto(payload: BudgetUpdate):
    """Permite al estudiante ajustar el techo de gasto de una categoría mensual."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT OR REPLACE INTO presupuestos_categoria (categoria, monto_limite_pen)
    VALUES (?, ?)
    """, (payload.categoria, payload.monto_limite_pen))
    conn.commit()
    conn.close()
    return {"mensaje": f"Presupuesto para '{payload.categoria}' fijado en S/. {payload.monto_limite_pen:.2f}"}
