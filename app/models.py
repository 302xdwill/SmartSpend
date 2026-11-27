"""
Esquemas Pydantic para Validación y Serialización de la API (SmartSpend)
Soporte multi-usuario, autenticación y transacciones multi-moneda (PEN/USD).
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict

# =============================================================================
# MODELOS DE USUARIO Y AUTENTICACIÓN
# =============================================================================

class UserRegister(BaseModel):
    nombres: str = Field(..., min_length=2, example="David")
    apellidos: str = Field(..., min_length=2, example="Ortiz Mamani")
    correo: str = Field(..., example="estudiante@smartspend.com")
    edad: int = Field(..., ge=15, le=100, example=22)
    password: str = Field(..., min_length=4, example="secreto123")

class UserLogin(BaseModel):
    correo: str = Field(..., example="estudiante@smartspend.com")
    password: str = Field(..., example="secreto123")

class UserResponse(BaseModel):
    id: int
    nombres: str
    primer_nombre: str
    apellidos: str
    correo: str
    edad: int
    creado_en: str

class AuthResponse(BaseModel):
    usuario: UserResponse
    mensaje: str

# =============================================================================
# MODELOS DE TRANSACCIONES
# =============================================================================

class TransactionCreate(BaseModel):
    descripcion: str = Field(..., min_length=2, example="Almuerzo menu universitario")
    monto: float = Field(..., gt=0, example=12.50)
    moneda: str = Field(default="PEN", pattern="^(PEN|USD)$", example="PEN")
    monto_pen: Optional[float] = None
    tipo: str = Field(default="Gasto", pattern="^(Gasto|Ingreso)$", example="Gasto")
    categoria: Optional[str] = Field(default=None, example="Alimentación")
    metodo_pago: str = Field(default="Yape", example="Yape")
    fecha: Optional[str] = Field(default=None, example="2026-11-26 13:30:00")
    usuario_id: Optional[int] = Field(default=1, example=1)

class TransactionUpdate(BaseModel):
    descripcion: Optional[str] = Field(default=None, min_length=2, example="Almuerzo menu universitario")
    monto: Optional[float] = Field(default=None, gt=0, example=15.00)
    moneda: Optional[str] = Field(default=None, pattern="^(PEN|USD)$", example="PEN")
    monto_pen: Optional[float] = Field(default=None, gt=0, example=15.00)
    tipo: Optional[str] = Field(default=None, pattern="^(Gasto|Ingreso)$", example="Gasto")
    categoria: Optional[str] = Field(default=None, example="Alimentación")
    metodo_pago: Optional[str] = Field(default=None, example="Yape")
    fecha: Optional[str] = Field(default=None, example="2026-11-26 13:30:00")

class TransactionResponse(BaseModel):
    id: int
    usuario_id: Optional[int] = 1
    fecha: str
    tipo: str
    descripcion: str
    categoria: str
    monto_pen: float
    monto_usd: float
    metodo_pago: str
    es_anomalia: int
    creado_en: str

# =============================================================================
# MODELOS DE MACHINE LEARNING Y ANALÍTICA
# =============================================================================

class CategorizeRequest(BaseModel):
    descripcion: str = Field(..., min_length=2, example="fotocopias de separata mineria de datos")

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
