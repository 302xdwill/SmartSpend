"""
Esquemas Pydantic para Validación y Serialización de la API (SmartSpend UPeU)
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict

class TransactionCreate(BaseModel):
    descripcion: str = Field(..., min_length=2, example="Almuerzo menu comedor upeu")
    monto_pen: float = Field(..., gt=0, example=10.50)
    tipo: str = Field(default="Gasto", pattern="^(Gasto|Ingreso)$", example="Gasto")
    categoria: Optional[str] = Field(default=None, example="Alimentación")
    metodo_pago: str = Field(default="Yape", example="Yape")
    fecha: Optional[str] = Field(default=None, example="2026-11-24 13:30:00")

class TransactionUpdate(BaseModel):
    descripcion: Optional[str] = Field(default=None, min_length=2, example="Almuerzo menu comedor upeu")
    monto_pen: Optional[float] = Field(default=None, gt=0, example=12.50)
    tipo: Optional[str] = Field(default=None, pattern="^(Gasto|Ingreso)$", example="Gasto")
    categoria: Optional[str] = Field(default=None, example="Alimentación")
    metodo_pago: Optional[str] = Field(default=None, example="Yape")
    fecha: Optional[str] = Field(default=None, example="2026-11-24 13:30:00")

class TransactionResponse(BaseModel):
    id: int
    fecha: str
    tipo: str
    descripcion: str
    categoria: str
    monto_pen: float
    monto_usd: float
    metodo_pago: str
    es_anomalia: int
    creado_en: str

class CategorizeRequest(BaseModel):
    descripcion: str = Field(..., min_length=2, example="fotocopias de separata mineria upeu")

class CategorizeResponse(BaseModel):
    categoria_predicha: str
    confianza: float
    probabilidades: Dict[str, float]

class AnomalyCheckRequest(BaseModel):
    descripcion: str
    monto_pen: float
    categoria: str

class AnomalyCheckResponse(BaseModel):
    es_anomalia: bool
    score: float
    advertencia: str

class BudgetUpdate(BaseModel):
    categoria: str
    monto_limite_pen: float

class FinancialProfileResponse(BaseModel):
    nombre_perfil: str
    descripcion: str
    cluster_id: int
    recomendaciones: List[str]

class ProjectionResponse(BaseModel):
    dia_actual: int
    dias_restantes: int
    ingresos_totales: float
    gastos_acumulados: float
    ritmo_diario_pen: float
    balance_proyectado_fin_mes: float
    estado_riesgo: str
    mensaje_alerta: str

class ExchangeRateResponse(BaseModel):
    moneda_base: str
    tasa_pen: float
    tasa_eur: float
    origen: str
    actualizado_en: str
