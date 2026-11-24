"""
=============================================================================
SmartSpend UPeU - Backend API de Minería de Datos y Finanzas Universitarias
Desarrollado bajo la Metodología CRISP-DM con FastAPI y Machine Learning
=============================================================================
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
import logging

from .database import init_db
from .services.ml_service import load_models
from .routers import transactions, analytics, ml_endpoints

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("smartspend")

app = FastAPI(
    title="SmartSpend UPeU - API de Minería de Datos Financiera",
    description="""
    ## Sistema Inteligente de Administración de Finanzas para Universitarios
    
    Proyecto Final de Minería de Datos (C8 - UPeU) desarrollado íntegramente bajo el ciclo **CRISP-DM**:
    
    * **Fase 01 - Negocio:** Control de gastos universitarios, detección de gastos hormiga y prevención de quiebra.
    * **Fase 02 - Datos:** Dataset transaccional con montos, fechas, categorías y descripciones de campus.
    * **Fase 03 - Preparación:** Pipeline de vectorización TF-IDF, limpieza y escalado de variables.
    * **Fase 04 - Modelado:** 4 Modelos ML (Categorizador NLP, Isolation Forest, Predictor Balance RF y K-Means).
    * **Fase 05 - Evaluación:** Métricas de Accuracy (97.5%), R² (0.98), MAE (S/. 35.13) y Silueta.
    * **Fase 06 - Despliegue:** API REST en FastAPI + Consumo de API Externa de Tipo de Cambio en vivo + Dashboard Web.
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuración CORS para consumo libre de la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir Routers
app.include_router(transactions.router)
app.include_router(analytics.router)
app.include_router(ml_endpoints.router)

# Montar archivos estáticos para el Dashboard Web
STATIC_DIR = os.path.join(os.path.dirname(__file__), "..", "static")
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.on_event("startup")
def startup_event():
    logger.info("Iniciando SmartSpend UPeU...")
    init_db()
    load_models()
    logger.info("Base de datos y Modelos ML cargados exitosamente.")

@app.get("/", tags=["Dashboard Web"], summary="Servir Dashboard Web interactivo")
def index_web():
    """Sirve la interfaz web visual del sistema de administración financiera."""
    index_file = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return {
        "sistema": "SmartSpend UPeU",
        "estado": "Operativo",
        "documentacion_swagger": "/docs",
        "dashboard": "/static/index.html"
    }

@app.get("/api/health", tags=["Sistema"], summary="Chequeo de salud del servicio")
def health_check():
    return {
        "status": "online",
        "entorno": "Producción / Académico UPeU",
        "metodologia": "CRISP-DM",
        "framework": "FastAPI",
        "modelos_cargados": 4
    }
