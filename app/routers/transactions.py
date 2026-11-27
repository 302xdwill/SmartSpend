"""
Router de Transacciones Financieras (SmartSpend UPeU)
Endpoints REST para el registro, consulta y eliminación de ingresos/gastos.
"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from ..models import TransactionCreate, TransactionUpdate, TransactionResponse
from ..services.finance_service import (
    registrar_transaccion,
    listar_transacciones,
    eliminar_transaccion,
    actualizar_transaccion
)

router = APIRouter(prefix="/api/transactions", tags=["Transacciones"])

@router.post("/", response_model=TransactionResponse, status_code=201, summary="Registrar nueva transacción con enriquecimiento ML")
def crear_transaccion(payload: TransactionCreate):
    """
    Registra un ingreso o gasto.
    Si no se envía la categoría en un gasto, el modelo de Minería de Datos (NLP)
    la predice automáticamente a partir de la descripción textual.
    Asimismo, evalúa si el monto representa una anomalía (Isolation Forest).
    """
    try:
        res = registrar_transaccion(payload.model_dump())
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error registrando transacción: {str(e)}")

@router.get("/", response_model=List[TransactionResponse], summary="Listar transacciones recientes")
def obtener_transacciones(
    limit: int = Query(50, ge=1, le=500, description="Cantidad máxima a retornar"),
    tipo: Optional[str] = Query(None, description="Filtrar por 'Gasto' o 'Ingreso'"),
    categoria: Optional[str] = Query(None, description="Filtrar por nombre de categoría")
):
    """Retorna el historial de movimientos financieros con filtros opcionales."""
    return listar_transacciones(limit=limit, tipo=tipo, categoria=categoria)

@router.put("/{transaccion_id}", response_model=TransactionResponse, summary="Actualizar/Editar una transacción existente")
def modificar_transaccion(transaccion_id: int, payload: TransactionUpdate):
    """
    Actualiza los datos de un gasto o ingreso.
    Recalcula automáticamente la equivalencia en USD según el tipo de cambio en vivo
    y re-evalúa la detección de anomalías por Machine Learning (Isolation Forest).
    """
    res = actualizar_transaccion(transaccion_id, payload.model_dump(exclude_unset=True))
    if not res:
        raise HTTPException(status_code=404, detail="Transacción no encontrada.")
    return res

@router.delete("/{transaccion_id}", summary="Eliminar una transacción por ID")
def borrar_transaccion(transaccion_id: int):
    """Elimina permanentemente una transacción del registro."""
    exito = eliminar_transaccion(transaccion_id)
    if not exito:
        raise HTTPException(status_code=404, detail="Transacción no encontrada.")
    return {"mensaje": f"Transacción #{transaccion_id} eliminada correctamente."}
