"""
=============================================================================
SmartSpend - Backend API de Minería de Datos y Finanzas Universitarias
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
from .routers import auth, transactions, analytics, ml_endpoints

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("smartspend")

app = FastAPI(
    title="SmartSpend - API de Minería de Datos Financiera",
    description="""
    ## Sistema Inteligente de Administración de Finanzas para Universitarios
    
    Proyecto Final de Minería de Datos desarrollado íntegramente bajo el ciclo **CRISP-DM**:
    
    * **Fase 01 - Entendimiento del Negocio:** Control de gastos universitarios, detección de gastos hormiga y prevención de quiebra.
    * **Fase 02 - Entendimiento de los Datos:** Dataset transaccional con montos, fechas, categorías, métodos y descripciones.
    * **Fase 03 - Preparación de los Datos:** Pipeline de vectorización TF-IDF, limpieza y escalado de variables.
    * **Fase 04 - Modelado:** 4 Modelos ML (NLP Random Forest, Isolation Forest, Predictor Balance RF y K-Means Clustering).
    * **Fase 05 - Evaluación:** Métricas de Accuracy (97.56%), R² (0.9836), MAE (S/. 35.13) y Silueta.
    * **Fase 06 - Despliegue:** API REST en FastAPI + Consumo de API Externa de Tipo de Cambio en vivo + Auth + Dashboard Web.
    """,
    version="2.0.0",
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
    expose_headers=["*"]
)

# Incluir Routers
app.include_router(auth.router)
app.include_router(transactions.router)
app.include_router(analytics.router)
app.include_router(ml_endpoints.router)

# Montar archivos estáticos para el Dashboard Web y la Presentación
STATIC_DIR = os.path.join(os.path.dirname(__file__), "..", "static")
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.on_event("startup")
def startup_event():
    logger.info("Iniciando SmartSpend...")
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
        "sistema": "SmartSpend",
        "estado": "Operativo",
        "documentacion_swagger": "/docs",
        "dashboard": "/static/index.html",
        "presentacion": "/presentacion"
    }

@app.get("/presentacion", tags=["Presentación Académica"], summary="Servir Presentación Interactiva CRISP-DM")
def presentacion_web():
    """Sirve las diapositivas interactivas en HTML para la sustentación del proyecto final."""
    pres_file = os.path.join(STATIC_DIR, "presentacion.html")
    if os.path.exists(pres_file):
        return FileResponse(pres_file)
    return {
        "error": "Archivo presentacion.html no encontrado en el directorio estático."
    }

@app.get("/api/health", tags=["Sistema"], summary="Chequeo de salud del servicio")
def health_check():
    return {
        "status": "online",
        "sistema": "SmartSpend",
        "entorno": "Producción en la Nube (Render)",
        "metodologia": "CRISP-DM",
        "framework": "FastAPI",
        "modelos_cargados": 4,
        "consumo_api_externa": "Open Exchange Rates (USD/PEN)"
    }
