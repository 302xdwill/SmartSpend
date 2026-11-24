# 🎓 SmartSpend UPeU - Sistema Inteligente de Gestión Financiera & Minería de Datos

[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg?style=flat&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.4+-F7931E.svg?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![CRISP-DM](https://img.shields.io/badge/Metodolog%C3%ADa-CRISP--DM-purple.svg?style=flat)](#metodología-crisp-dm)
[![Licencia](https://img.shields.io/badge/Licencia-Libre%20%2F%20Acad%C3%A9mica-green.svg)](#)

> **Proyecto Final de Minería de Datos (Ciclo 8)**  
> **Universidad Peruana Unión (UPeU) - Escuela Profesional de Ingeniería de Sistemas**  
> **Docente:** Minería de Datos  
> **Desarrollado bajo la Metodología Oficial CRISP-DM (Fases 01 a 06)**

---

## 📌 1. Descripción del Proyecto

**SmartSpend UPeU** es una solución integral de **Minería de Datos y Machine Learning** diseñada específicamente para la administración financiera de estudiantes universitarios. Aborda problemas críticos del día a día estudiantil:

1. **Descontrol de Gastos Hormiga:** Pequeñas compras diarias (café, snacks, golosinas, fotocopias) que drenan silenciosamente el presupuesto.
2. **Auto-Categorización Inteligente con NLP:** El estudiante solo describe su gasto en lenguaje natural (ej. *"almuerzo menu comedor upeu"*) y el modelo clasifica automáticamente el gasto entre 8 categorías académicas y personales.
3. **Detección de Gastos Atípicos (Anomalías):** Mediante algoritmos no supervisados (*Isolation Forest*), el sistema alerta al usuario si un monto es desproporcionado respecto a su comportamiento habitual.
4. **Proyección Predictiva de Cierre de Mes:** Pronostica si el estudiante terminará el mes con **superávit** o en **déficit / quiebra financiera**, emitiendo recomendaciones preventivas antes de que se quede sin dinero.
5. **Segmentación de Hábitos Financieros (Clustering):** Agrupa al estudiante en uno de los 4 perfiles arquetípicos mediante *K-Means* para brindar consejos personalizados.
6. **Consumo de API Externa en Tiempo Real:** Consume la API financiera internacional de tipo de cambio bancario (USD / PEN / EUR) para registrar y convertir transacciones en moneda extranjera.

---

## 🚀 2. Guía de Replicabilidad en 3 Pasos (Quickstart)

Para garantizar la **máxima replicabilidad**, el proyecto está empaquetado para ejecutarse en cualquier computadora con Python sin configuraciones complejas:

### Paso 1: Clonar o ingresar a la carpeta del proyecto
```bash
cd "D:\Documentos\Trabajos upeu\Trabajos upeu\C8\Mineria\proyecto_final_crispdm"
```

### Paso 2: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 3: Iniciar el sistema con un solo comando
```bash
python run.py
```

*El script `run.py` verifica automáticamente los modelos de Machine Learning, inicializa la base de datos SQLite pre-poblada con datos de demostración y levanta el servidor web en el puerto `8000`.*

---

## 🌐 3. Accesos y Enlaces del Sistema

Una vez iniciado el servidor, accede desde tu navegador web a:

| Servicio | URL Local | Descripción |
|---|---|---|
| **🖥️ Dashboard Web Interactivo** | `http://127.0.0.1:8000` | Interfaz visual SPA (TailwindCSS + Chart.js) para registrar movimientos, ver gráficos y predicciones en vivo. |
| **📖 Documentación Swagger UI** | `http://127.0.0.1:8000/docs` | Consola interactiva OpenAPI para probar todos los endpoints REST directamente. |
| **📑 Documentación ReDoc** | `http://127.0.0.1:8000/redoc` | Documentación técnica alternativa para desarrolladores y auditoría. |
| **❤️ Chequeo de Salud (Health)** | `http://127.0.0.1:8000/api/health` | Verificación de estado del servidor y modelos cargados. |

---

## 🔄 4. Metodología CRISP-DM Aplicada

El proyecto se estructuró estrictamente siguiendo las 6 fases del ciclo estándar de Minería de Datos:

```
    ┌────────────────────────────────────────────────────────┐
    │                 METODOLOGÍA CRISP-DM                   │
    │                                                        │
    │   [01. Negocio] ──> [02. Datos] ──> [03. Preparación]  │
    │         ▲                                   │          │
    │         │                                   ▼          │
    │   [06. Despliegue] <── [05. Evaluación] <── [04. Modelado] │
    └────────────────────────────────────────────────────────┘
```

| Fase CRISP-DM | Implementación en SmartSpend UPeU |
|---|---|
| **01. Entendimiento del Negocio** | Definición del problema del estudiante UPeU: déficit financiero, remesas familiares irregulares, falta de registro y gastos hormiga. |
| **02. Entendimiento de los Datos** | Generación y exploración de dataset con 1,200 transacciones universitarias reales (`data/transacciones_universitarias.csv`). |
| **03. Preparación de los Datos** | Limpieza de texto, vectorización TF-IDF (n-gramas 1-2), codificación de variables categóricas y escalado estándar (`StandardScaler`). |
| **04. Modelado** | Entrenamiento de 4 modelos complementarios:<br>1. **Categorizador NLP:** `RandomForestClassifier` + `TfidfVectorizer`<br>2. **Detector de Anomalías:** `IsolationForest`<br>3. **Predictor de Cierre:** `RandomForestRegressor`<br>4. **Segmentador de Perfiles:** `KMeans (k=4)` |
| **05. Evaluación** | Métricas cuantitativas validadas:<br>• **Accuracy NLP:** **97.56%** en 8 clases.<br>• **Regresión:** **$R^2 = 0.9836$**, **MAE = S/. 35.13**.<br>• **Matriz de Confusión** y reporte de clasificación exhaustivo. |
| **06. Despliegue** | Servidor **FastAPI** modular, persistencia SQLite (`data/finanzas.db`), consumo de **API Externa de Tipo de Cambio** y Dashboard Web moderno. |

*Para el sustento académico completo, consulta el documento [INFORME_CRISP_DM.md](file:///D:/Documentos/Trabajos%20upeu/Trabajos%20upeu/C8/Mineria/proyecto_final_crispdm/INFORME_CRISP_DM.md).*

---

## 🔌 5. Catálogo de APIs REST (Consumo y Exposición)

### A. Consumo de API Externa (Tipo de Cambio Bancario)
* **Endpoint:** `GET /api/analytics/exchange-rate`
* **Proveedor Externo:** Open Exchange Rates API (`https://open.er-api.com/v6/latest/USD`)
* **Propósito:** Convierte en tiempo real las transacciones de Soles (PEN) a Dólares (USD) con caché resiliente en base de datos.
* **Ejemplo cURL:**
  ```bash
  curl -X GET "http://127.0.0.1:8000/api/analytics/exchange-rate"
  ```
* **Respuesta JSON:**
  ```json
  {
    "moneda_base": "USD",
    "tasa_pen": 3.7540,
    "tasa_eur": 0.9180,
    "origen": "API Externa en Vivo (Open Exchange Rates)",
    "actualizado_en": "2026-11-24 16:30:00"
  }
  ```

---

### B. Endpoints de Minería de Datos / Machine Learning

#### 1. Auto-Categorizador de Gastos (NLP + Random Forest)
* **Endpoint:** `POST /api/ml/categorize`
* **Ejemplo cURL:**
  ```bash
  curl -X POST "http://127.0.0.1:8000/api/ml/categorize" \
       -H "Content-Type: application/json" \
       -d "{\"descripcion\": \"almuerzo menu comedor upeu\"}"
  ```
* **Respuesta JSON:**
  ```json
  {
    "categoria_predicha": "Alimentación",
    "confianza": 0.9820,
    "probabilidades": {
      "Alimentación": 0.9820,
      "Educación/Materiales": 0.0110,
      "Gastos Hormiga": 0.0040,
      "Transporte": 0.0030
    }
  }
  ```

#### 2. Detección de Gastos Atípicos (Isolation Forest)
* **Endpoint:** `POST /api/ml/check-anomaly`
* **Ejemplo cURL:**
  ```bash
  curl -X POST "http://127.0.0.1:8000/api/ml/check-anomaly" \
       -H "Content-Type: application/json" \
       -d "{\"descripcion\": \"cena\", \"monto_pen\": 280.0, \"categoria\": \"Alimentación\"}"
  ```
* **Respuesta JSON:**
  ```json
  {
    "es_anomalia": true,
    "score": -0.0150,
    "advertencia": "¡Alerta de Minería de Datos! Este monto (S/. 280.00) es atípico para la categoría 'Alimentación'. Podría desestabilizar tu presupuesto mensual."
  }
  ```

#### 3. Pronóstico de Balance al Cierre de Mes (Random Forest Regressor)
* **Endpoint:** `GET /api/ml/projection?dia=18`
* **Respuesta JSON:**
  ```json
  {
    "dia_actual": 18,
    "dias_restantes": 12,
    "ingresos_totales": 1200.0,
    "gastos_acumulados": 820.0,
    "ritmo_diario_pen": 45.56,
    "balance_proyectado_fin_mes": -120.40,
    "estado_riesgo": "DÉFICIT / ALTO RIESGO",
    "mensaje_alerta": "Cuidado: Manteniendo tu ritmo actual de gasto terminarás el mes con un saldo negativo estimado de S/. -120.40."
  }
  ```

#### 4. Segmentación de Hábitos Financieros (K-Means Clustering)
* **Endpoint:** `GET /api/ml/profile`
* **Respuesta JSON:**
  ```json
  {
    "nombre_perfil": "Vulnerable por Gastos Hormiga",
    "descripcion": "Tu presupuesto se ve drenado silenciosamente por pequeñas compras diarias (snacks, café, gaseosas, mototaxis).",
    "cluster_id": 2,
    "recomendaciones": [
      "Lleva una botella de agua recargable y snacks desde casa al campus.",
      "Aplica la regla de esperar 24 horas antes de comprar caprichos.",
      "Fija un tope semanal en efectivo para compras de quiosco."
    ]
  }
  ```

---

### C. Endpoints Transaccionales y de Gestión

* `GET /api/transactions/`: Lista transacciones con filtros por tipo (`Gasto`/`Ingreso`) y categoría.
* `POST /api/transactions/`: Registra una nueva transacción (aplica categorización NLP y detección de anomalía en el guardado).
* `DELETE /api/transactions/{id}`: Elimina un registro por ID.
* `GET /api/analytics/summary`: Retorna el consolidado financiero de KPIs, gráficos y presupuestos.
* `POST /api/analytics/budgets`: Permite fijar techos de gasto mensual por categoría.

---

## 📂 6. Estructura del Repositorio

```
proyecto_final_crispdm/
│
├── README.md                      <-- Este archivo (Guía de Replicabilidad)
├── INFORME_CRISP_DM.md            <-- Informe Formal Académico CRISP-DM
├── requirements.txt               <-- Dependencias de Python
├── run.py                         <-- Lanzador en 1 clic (python run.py)
│
├── data/
│   ├── transacciones_universitarias.csv <-- Dataset de entrenamiento (1,200 filas)
│   └── finanzas.db                <-- Base de datos SQLite persistente
│
├── ml_models/
│   ├── train_models.py            <-- Script reproducible de entrenamiento
│   ├── categorizador_rf.pkl       <-- Modelo NLP (Random Forest)
│   ├── vectorizer.pkl             <-- Vectorizador TF-IDF
│   ├── detector_anomalias.pkl     <-- Modelo Isolation Forest
│   ├── predictor_balance.pkl      <-- Modelo Regresor de Balance
│   ├── segmentador_kmeans.pkl     <-- Modelo K-Means Clustering
│   └── metricas_evaluacion.json   <-- Métricas cuantitativas Fase 05
│
├── app/
│   ├── main.py                    <-- Aplicación FastAPI y configuración CORS
│   ├── database.py                <-- Conexión y semillas SQLite
│   ├── models.py                  <-- Esquemas de validación Pydantic
│   ├── services/
│   │   ├── external_api.py        <-- Consumo de API Externa de Tipo de Cambio
│   │   ├── ml_service.py          <-- Carga de modelos e inferencia predictiva
│   │   └── finance_service.py     <-- Lógica financiera y coordinación
│   └── routers/
│       ├── transactions.py        <-- Endpoints CRUD
│       ├── analytics.py           <-- Endpoints de métricas y presupuestos
│       └── ml_endpoints.py        <-- Endpoints de Machine Learning
│
└── static/
    ├── index.html                 <-- Dashboard Web Interactivo
    ├── css/style.css              <-- Estilos complementarios
    └── js/app.js                  <-- Lógica Frontend y gráficos Chart.js
```

---

## 🏆 7. Puntos Fuertes para la Sustentación ante el Docente

1. **Cumplimiento Integral de CRISP-DM:** No es solo código suelto; cada componente responde a una fase de la metodología con trazabilidad completa.
2. **Minería de Datos Real y Funcional:** Integra 4 técnicas de ML (Clasificación NLP, Detección de Anomalías, Regresión Predictiva y Clustering K-Means).
3. **Consumo de APIs Demostrable:** Consume una API externa bancaria en vivo e implementa una API REST completa en FastAPI con documentación Swagger interactiva.
4. **Replicabilidad Inmediata:** Funciona al instante con `python run.py`, con base de datos SQLite pre-poblada y sin requerir servicios externos de pago.
5. **Impacto Práctico:** Resuelve una necesidad real y cotidiana de los estudiantes universitarios de la UPeU.
