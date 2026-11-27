# 🎓 SmartSpend - Sistema Inteligente de Gestión Financiera & Minería de Datos

[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg?style=flat&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.4+-F7931E.svg?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![CRISP-DM](https://img.shields.io/badge/Metodolog%C3%ADa-CRISP--DM-purple.svg?style=flat)](#metodología-crisp-dm)
[![Render Cloud](https://img.shields.io/badge/Despliegue-Render%20Cloud-46E3B7.svg?style=flat&logo=render&logoColor=white)](https://smartspend-4bzy.onrender.com/)

> **Proyecto Final de Minería de Datos**  
> **Sistema Inteligente de Gestión Financiera para Universitarios**  
> **Desarrollado bajo la Metodología Oficial CRISP-DM (Fases 01 a 06)**  
> **🌐 Despliegue en Vivo:** [https://smartspend-4bzy.onrender.com/](https://smartspend-4bzy.onrender.com/)  
> **📊 Presentación Diapositivas HTML:** [https://smartspend-4bzy.onrender.com/presentacion](https://smartspend-4bzy.onrender.com/presentacion)

---

## 📌 1. Descripción del Proyecto

**SmartSpend** es una solución integral de **Minería de Datos y Machine Learning** diseñada específicamente para la administración financiera de estudiantes universitarios. Aborda problemas críticos del día a día estudiantil:

1. **Autenticación y Aislamiento Multi-Usuario:** Registro con nombres, apellidos, correo institucional/personal, edad y contraseña segura (hashing SHA-256 + salt). Nuevos usuarios inician con un panel limpio para sus propias transacciones. En la interfaz se muestra únicamente el primer nombre (`Hola, David`).
2. **Soporte Multi-Moneda (Soles / Dólares):** Selector dinámico para transacciones en Soles (PEN) o Dólares (USD), con conversión automática interna utilizando la tasa bancaria en tiempo real.
3. **Consumo de API Externa en Tiempo Real:** Consume la API financiera internacional de tipo de cambio bancario (USD / PEN / EUR) con caché resiliente en base de datos.
4. **Auto-Categorización Inteligente con NLP:** El estudiante describe su gasto en lenguaje natural (ej. *"almuerzo menu comedor universitario"*) y el modelo clasifica automáticamente el gasto entre 8 categorías académicas y personales.
5. **Detección de Gastos Atípicos (Anomalías):** Mediante algoritmos no supervisados (*Isolation Forest*), el sistema alerta al usuario si un monto es desproporcionado respecto a su comportamiento habitual.
6. **Proyección Predictiva de Cierre de Mes:** Pronostica si el estudiante terminará el mes con **superávit** o en **déficit / quiebra financiera**, emitiendo recomendaciones preventivas antes de que se quede sin dinero.
7. **Segmentación de Hábitos Financieros (Clustering):** Agrupa al estudiante en uno de los 4 perfiles arquetípicos mediante *K-Means* para brindar consejos personalizados.
8. **Presentación Académica Interactiva en HTML:** Módulo de diapositivas interactivas en `/presentacion` que expone todo el pipeline de minería de datos y las 6 fases de CRISP-DM.

---

## 🚀 2. Guía de Replicabilidad en 3 Pasos (Quickstart)

Para garantizar la **máxima replicabilidad**, el proyecto está empaquetado para ejecutarse en cualquier computadora con Python sin configuraciones complejas:

### Paso 1: Clonar el repositorio
```bash
git clone https://github.com/302xdwill/SmartSpend.git
cd SmartSpend
```

### Paso 2: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 3: Iniciar el sistema con un solo comando
```bash
python run.py
```

*El script `run.py` verifica automáticamente los modelos de Machine Learning, inicializa la base de datos SQLite pre-poblada con usuario demo y levanta el servidor web en el puerto `8000`.*

---

## 🌐 3. Accesos y Enlaces del Sistema

Una vez iniciado el servidor, accede desde tu navegador web a:

| Servicio | URL Local | Despliegue en Render (Nube) | Descripción |
|---|---|---|---|
| **🖥️ Dashboard Web Interactivo** | `http://127.0.0.1:8000` | [https://smartspend-4bzy.onrender.com/](https://smartspend-4bzy.onrender.com/) | Interfaz visual SPA (TailwindCSS + Chart.js) para registrar movimientos, ver gráficos y predicciones en vivo. |
| **📊 Presentación Diapositivas CRISP-DM** | `http://127.0.0.1:8000/presentacion` | [https://smartspend-4bzy.onrender.com/presentacion](https://smartspend-4bzy.onrender.com/presentacion) | Sustentación académica interactiva en HTML con las 6 fases del ciclo de minería de datos. |
| **📖 Documentación Swagger UI** | `http://127.0.0.1:8000/docs` | [https://smartspend-4bzy.onrender.com/docs](https://smartspend-4bzy.onrender.com/docs) | Consola interactiva OpenAPI para probar todos los endpoints REST directamente. |
| **📑 Documentación ReDoc** | `http://127.0.0.1:8000/redoc` | [https://smartspend-4bzy.onrender.com/redoc](https://smartspend-4bzy.onrender.com/redoc) | Documentación técnica alternativa para desarrolladores y auditoría. |
| **❤️ Chequeo de Salud (Health)** | `http://127.0.0.1:8000/api/health` | [https://smartspend-4bzy.onrender.com/api/health](https://smartspend-4bzy.onrender.com/api/health) | Verificación de estado del servidor y modelos cargados. |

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

| Fase CRISP-DM | Implementación en SmartSpend |
|---|---|
| **01. Entendimiento del Negocio** | Definición del problema del estudiante: déficit financiero, remesas familiares irregulares, falta de registro y gastos hormiga. |
| **02. Entendimiento de los Datos** | Generación y exploración de dataset con 1,200 transacciones universitarias (`data/transacciones_universitarias.csv`). |
| **03. Preparación de los Datos** | Limpieza de texto, vectorización TF-IDF (n-gramas 1-2), codificación de variables categóricas y escalado estándar (`StandardScaler`). |
| **04. Modelado** | Entrenamiento de 4 modelos complementarios:<br>1. **Categorizador NLP:** `RandomForestClassifier` + `TfidfVectorizer`<br>2. **Detector de Anomalías:** `IsolationForest`<br>3. **Predictor de Cierre:** `RandomForestRegressor`<br>4. **Segmentador de Perfiles:** `KMeans (k=4)` |
| **05. Evaluación** | Métricas cuantitativas validadas:<br>• **Accuracy NLP:** **97.56%** en 8 clases.<br>• **Regresión:** **$R^2 = 0.9836$**, **MAE = S/. 35.13**.<br>• **Matriz de Confusión** y reporte de clasificación exhaustivo. |
| **06. Despliegue** | Servidor **FastAPI** modular, persistencia SQLite (`data/finanzas.db`), consumo de **API Externa de Tipo de Cambio**, Render Cloud y Dashboard Web moderno. |

---

## 🔌 5. Catálogo de APIs REST (Consumo y Exposición)

### A. Autenticación y Usuarios
* `POST /api/auth/register`: Registro de nuevos usuarios con hash SHA-256 + salt.
* `POST /api/auth/login`: Autenticación con correo y contraseña.
* `GET /api/auth/me`: Retorna los datos del perfil activo.

### B. Consumo de API Externa (Tipo de Cambio Bancario)
* `GET /api/analytics/exchange-rate`: Consume `https://open.er-api.com/v6/latest/USD` y convierte en tiempo real entre Soles y Dólares.

### C. Endpoints de Machine Learning / Minería de Datos
* `POST /api/ml/categorize`: Auto-categorización NLP de gastos (Random Forest + TF-IDF).
* `POST /api/ml/check-anomaly`: Detección de gastos atípicos mediante Isolation Forest.
* `GET /api/ml/projection`: Pronóstico de saldo al día 30 (Random Forest Regressor).
* `GET /api/ml/profile`: Segmentación de hábitos financieros mediante K-Means (K=4).
* `GET /api/ml/metrics`: Retorna las métricas cuantitativas generadas durante la fase 05.

### D. Endpoints Transaccionales y de Gestión
* `GET /api/transactions/`: Lista transacciones del usuario activo con filtros por tipo y categoría.
* `POST /api/transactions/`: Registra transacción en Soles o Dólares (con conversión e inferencia ML).
* `PUT /api/transactions/{id}`: Edita monto, moneda, categoría o descripción recalculando equivalencias.
* `DELETE /api/transactions/{id}`: Elimina un registro por ID.
* `GET /api/analytics/summary`: Retorna KPIs, desglose presupuestal, proyección y perfil del usuario.
* `POST /api/analytics/budgets`: Permite fijar techos de gasto mensual por categoría.

---

## 📂 6. Estructura del Repositorio

```
SmartSpend/
│
├── README.md                      <-- Guía de Replicabilidad y Documentación
├── INFORME_CRISP_DM.md            <-- Informe Formal Académico CRISP-DM
├── requirements.txt               <-- Dependencias de Python
├── run.py                         <-- Lanzador en 1 clic (python run.py)
├── Dockerfile                     <-- Contenedorización para despliegue en nube
├── render.yaml                    <-- Especificación de despliegue en Render
│
├── data/
│   ├── transacciones_universitarias.csv <-- Dataset de entrenamiento (1,200 filas)
│   └── finanzas.db                <-- Base de datos SQLite multi-usuario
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
│   ├── main.py                    <-- Aplicación FastAPI y rutas / /presentacion
│   ├── database.py                <-- Tablas usuarios y transacciones SQLite
│   ├── models.py                  <-- Modelos Pydantic (Auth, Transacciones, ML)
│   ├── services/
│   │   ├── auth_service.py        <-- Lógica de registro, hash y login
│   │   ├── external_api.py        <-- Consumo de API Externa de Tipo de Cambio
│   │   ├── ml_service.py          <-- Inferencia de los 4 modelos de ML
│   │   └── finance_service.py     <-- Resumen por usuario, balance y divisas
│   └── routers/
│       ├── auth.py                <-- Endpoints de autenticación
│       ├── transactions.py        <-- Endpoints CRUD multi-usuario
│       ├── analytics.py           <-- Endpoints de métricas y cambio de divisas
│       └── ml_endpoints.py        <-- Endpoints de Minería de Datos
│
└── static/
    ├── index.html                 <-- Dashboard Web Interactivo
    ├── presentacion.html          <-- Diapositivas Académicas Interactivas CRISP-DM
    ├── css/style.css              <-- Estilos complementarios
    └── js/app.js                  <-- Lógica Frontend, Auth, T.C. y Chart.js
```
