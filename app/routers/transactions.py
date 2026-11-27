"""
Router de Transacciones Financieras (SmartSpend)
Endpoints REST para el registro, consulta, edición y eliminación de ingresos/gastos.
Soporte multi-usuario y multi-moneda (PEN/USD).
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

@router.post("/", response_model=TransactionResponse, status_code=201, summary="Registrar nueva transacción con enriquecimiento ML y multi-moneda")
def crear_transaccion(payload: TransactionCreate):
    """
    Registra un ingreso o gasto para el usuario activo.
    - Soporta montos en Soles (PEN) o Dólares (USD) con conversión automática vía API externa.
    - Si no se envía la categoría en un gasto, el modelo de Minería de Datos (NLP)
      la predice automáticamente a partir de la descripción textual.
    - Evalúa en tiempo real si el monto representa una anomalía (Isolation Forest).
    """
    try:
        res = registrar_transaccion(payload.model_dump(), usuario_id=payload.usuario_id or 1)
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error registrando transacción: {str(e)}")

@router.get("/", response_model=List[TransactionResponse], summary="Listar transacciones del usuario")
def obtener_transacciones(
    usuario_id: int = Query(1, description="ID del usuario activo"),
    limit: int = Query(50, ge=1, le=500, description="Cantidad máxima a retornar"),
    tipo: Optional[str] = Query(None, description="Filtrar por 'Gasto' o 'Ingreso'"),
    categoria: Optional[str] = Query(None, description="Filtrar por nombre de categoría")
):
    """Retorna el historial de movimientos financieros del usuario con filtros opcionales."""
    return listar_transacciones(usuario_id=usuario_id, limit=limit, tipo=tipo, categoria=categoria)

@router.put("/{transaccion_id}", response_model=TransactionResponse, summary="Actualizar/Editar una transacción existente")
def modificar_transaccion(
    transaccion_id: int, 
    payload: TransactionUpdate,
    usuario_id: Optional[int] = Query(None, description="ID del usuario para verificar pertenencia")
):
    """
    Actualiza los datos de un gasto o ingreso.
    Recalcula automáticamente la equivalencia en USD/PEN según el tipo de cambio en vivo
    y re-evalúa la detección de anomalías por Machine Learning (Isolation Forest).
    """
    res = actualizar_transaccion(transaccion_id, payload.model_dump(exclude_unset=True), usuario_id=usuario_id)
    if not res:
        raise HTTPException(status_code=404, detail="Transacción no encontrada o no pertenece al usuario.")
    return res

@router.delete("/{transaccion_id}", summary="Eliminar una transacción por ID")
def borrar_transaccion(
    transaccion_id: int,
    usuario_id: Optional[int] = Query(None, description="ID del usuario para verificar pertenencia")
):
    """Elimina permanentemente una transacción del registro del usuario."""
    exito = eliminar_transaccion(transaccion_id, usuario_id=usuario_id)
    if not exito:
        raise HTTPException(status_code=404, detail="Transacción no encontrada.")
    return {"mensaje": f"Transacción #{transaccion_id} eliminada correctamente."}
