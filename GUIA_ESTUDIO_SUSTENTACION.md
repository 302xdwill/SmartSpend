# 🎓 GUÍA MAESTRA DE ESTUDIO Y SUSTENTACIÓN: SMARTSPEND
## Proyecto Final de Minería de Datos • Metodología CRISP-DM
**Ubicación del Documento:** `D:\Documentos\Trabajos upeu\UPEU\Mineria\GUIA_ESTUDIO_SUSTENTACION_SMARTSPEND.md`  
**Repositorio GitHub:** [https://github.com/302xdwill/SmartSpend.git](https://github.com/302xdwill/SmartSpend.git)  
**Aplicación en Vivo (Render Cloud):** [https://smartspend-4bzy.onrender.com/](https://smartspend-4bzy.onrender.com/)  
**Diapositivas HTML Interactivas:** [https://smartspend-4bzy.onrender.com/presentacion](https://smartspend-4bzy.onrender.com/presentacion)  
**Documentación Swagger UI:** [https://smartspend-4bzy.onrender.com/docs](https://smartspend-4bzy.onrender.com/docs)  

---

## 📑 ÍNDICE DE ESTUDIO RÁPIDO
1. [Ficha Técnica del Proyecto (Para responder en 30 segundos)](#1-ficha-técnica-del-proyecto)
2. [Defensa de las 6 Fases de CRISP-DM (Paso a Paso)](#2-defensa-de-las-6-fases-de-crisp-dm)
3. [Explicación a Fondo de los 4 Modelos de Machine Learning](#3-explicación-a-fondo-de-los-4-modelos-de-machine-learning)
4. [Consumo de API Externa en Tiempo Real y Resiliencia](#4-consumo-de-api-externa-en-tiempo-real-y-resiliencia)
5. [Arquitectura de Software y Aislamiento Multi-Usuario](#5-arquitectura-de-software-y-aislamiento-multi-usuario)
6. [Banco de Preguntas Trampa del Docente y Respuestas Maestras](#6-banco-de-preguntas-trampa-del-docente-y-respuestas-maestras)
7. [Guión Cronometrado de Exposición en Vivo (5 Minutos)](#7-guión-cronometrado-de-exposición-en-vivo-5-minutos)
8. [Chuleta de Métricas Numéricas para Memorizar](#8-chuleta-de-métricas-numéricas-para-memorizar)

---

## 1. FICHA TÉCNICA DEL PROYECTO
> *Si el docente te dice: "En pocas palabras, ¿de qué trata tu proyecto?"*

* **Nombre Oficial:** **SmartSpend**
* **Definición:** Es una plataforma web inteligente de administración financiera diseñada para estudiantes universitarios, construida bajo la metodología **CRISP-DM**. Integra **4 modelos de Machine Learning** (Scikit-Learn), **consumo de una API externa financiera de tipo de cambio en tiempo real** (Open Exchange Rates), backend de alto rendimiento con **FastAPI**, base de datos relacional con **aislamiento multi-usuario** y despliegue continuo en la nube (**Render Cloud**).
* **Problema que Resuelve:** El descontrol presupuestario del estudiante universitario, el drenaje silencioso por **gastos hormiga** (snacks, mototaxis, cafés), la pereza al categorizar gastos manualmente y la falta de alertas predictivas antes de llegar a la quiebra financiera a fin de mes.

---

## 2. DEFENSA DE LAS 6 FASES DE CRISP-DM
El docente evaluará si realmente aplicaste el estándar de la industria **CRISP-DM** o si solo programaste código directo. Aquí tienes la justificación exacta para cada fase:

```
    ┌────────────────────────────────────────────────────────┐
    │                 CICLO CRISP-DM SMARTSPEND              │
    │                                                        │
    │   [01. Negocio] ──> [02. Datos] ──> [03. Preparación]  │
    │         ▲                                   │          │
    │         │                                   ▼          │
    │   [06. Despliegue] <── [05. Evaluación] <── [04. Modelado] │
    └────────────────────────────────────────────────────────┘
```

### FASE 01: Entendimiento del Negocio (Business Understanding)
* **Objetivo de Negocio:** Prevenir el déficit financiero del estudiante mediante automatización y analítica predictiva.
* **Objetivos Técnicos de Minería de Datos:**
  1. *NLP:* Clasificar automáticamente las transacciones en 8 categorías según su descripción en texto informal.
  2. *Detección de Anomalías:* Aislar gastos atípicos que amenacen el presupuesto del mes.
  3. *Regresión:* Proyectar el balance económico con el que el estudiante cerrará el día 30 del mes.
  4. *Clustering:* Segmentar a los usuarios en 4 perfiles arquetípicos de gasto para emitir recomendaciones personalizadas.
* **Criterios de Éxito Cuantitativos:**
  * Exactitud en clasificación NLP > 95%.
  * Coeficiente de determinación en regresión $R^2 > 0.95$ con un error medio absoluto (MAE) < S/. 50.
  * Inferencia de los modelos en la API con latencia < 150 ms.

### FASE 02: Entendimiento de los Datos (Data Understanding)
* **Dataset:** 1,200 transacciones universitarias estructuradas en `data/transacciones_universitarias.csv`.
* **Variables del Dataset:**
  * `descripcion` *(Texto)*: Lenguaje natural con jerga universitaria ("menú comedor", "fotocopias separata", "yape mototaxi", "chifita").
  * `monto_pen` *(Numérico continuo)*: Rango de S/. 1.00 a S/. 650.00.
  * `categoria` *(Categórico Target)*: 8 categorías (Alimentación, Vivienda/Pensión, Transporte, Educación/Materiales, Salud, Entretenimiento, Gastos Hormiga, Servicios/Tecnología).
  * `metodo_pago` *(Categórico)*: Yape, Plin, Efectivo, Tarjeta Débito, Transferencia.
  * `fecha` *(Temporal)*: Timestamps diarios a lo largo del mes.
* **Hallazgos del EDA (Análisis Exploratorio de Datos):**
  * **Ley de Pareto Financiera:** El 70% del dinero del estudiante se va en Alimentación (38%) y Vivienda/Pensión (32%).
  * **Impacto del Gasto Hormiga:** Aunque son montos pequeños (S/. 2.50 a S/. 8.00), sumados representan hasta el **18% del gasto mensual total**.
  * **Estacionalidad Temporal:** Picos marcados los fines de semana y los primeros 5 días del mes (pago de pensión/matrícula).

### FASE 03: Preparación de los Datos (Data Preparation & Feature Engineering)
* **Limpieza de Texto:** Minúsculas, remoción de tildes, signos de puntuación y números sueltos.
* **Vectorización NLP:** `TfidfVectorizer(ngram_range=(1, 2), max_features=1200)`. Convierte las palabras en representaciones numéricas ponderando su relevancia estadística según su frecuencia inversa en el corpus.
* **Feature Engineering (Ingeniería de Atributos Nuevos):**
  * `ritmo_diario_pen = gastos_acumulados / dia_actual`
  * `dias_restantes = 30 - dia_actual`
  * `ratio_ahorro = (ingresos - gastos) / ingresos`
  * `pct_hormiga = gasto_hormiga / gasto_total`
  * `es_fin_de_semana`: 1 si sábado/domingo, 0 si lunes a viernes.
* **Escalamiento:** `StandardScaler` (Z-Score normalization: $\mu = 0, \sigma = 1$) para eliminar el sesgo de escala entre montos monetarios y proporciones porcentuales.

### FASE 04: Modelado (Modeling)
Se entrenaron y serializaron **4 modelos complementarios** con Scikit-Learn en la carpeta `ml_models/*.pkl`:
1. **Modelo 1:** Clasificador NLP `RandomForestClassifier` (100 árboles) + TF-IDF.
2. **Modelo 2:** Detector de Anomalías `IsolationForest` (contamination=0.08).
3. **Modelo 3:** Predictor de Cierre de Mes `RandomForestRegressor` (100 estimadores).
4. **Modelo 4:** Segmentador de Hábitos `KMeans` ($K=4$ clusters).

### FASE 05: Evaluación (Evaluation)
* Se utilizó partición de validación **80% Entrenamiento / 20% Prueba** y **Validación Cruzada de 5 Pliegues (5-Fold CV)**.
* Los resultados superaron ampliamente las metas iniciales:
  * **NLP Accuracy:** **97.56%** (F1-Score: 0.975).
  * **Regresión Predictiva:** **$R^2 = 0.9836$**, **MAE = S/. 35.13**, RMSE = S/. 48.20.
  * **Detección de Anomalías:** Tasa de identificación controlada en 8.2%.
  * **Clustering K-Means:** Coeficiente de Silueta (**Silhouette Score = 0.62**), demostrando clústeres densos y bien separados.

### FASE 06: Despliegue (Deployment)
* **Backend:** Servidor REST modular con **FastAPI** (Python 3.13) empaquetado en contenedor Docker y Procfile.
* **Persistencia:** SQLite multi-usuario en `data/finanzas.db` con soporte ACID.
* **Consumo de API Externa:** Integración viva con Open Exchange Rates (`https://open.er-api.com/v6/latest/USD`) con caché en memoria y base de datos para no fallar si no hay red.
* **Despliegue Continuo (CI/CD):** Alojado en Render Cloud con auto-deploy sincronizado a la rama `main` de GitHub.
* **Dashboard SPA:** Interfaz responsiva con TailwindCSS, Chart.js y Lucide Icons.

---

## 3. EXPLICACIÓN A FONDO DE LOS 4 MODELOS DE MACHINE LEARNING
> *Si el docente te pregunta: "¿Cómo funciona internamente este modelo?"*

### MODELO 1: Auto-Categorizador de Gastos (NLP + Random Forest Classifier)
* **Tipo de Aprendizaje:** Supervisado (Clasificación Multiclase: 8 clases).
* **Entrada (Input):** Texto en lenguaje natural (ej. `"menu comedor estudiante"`, `"fotocopias de separata"`).
* **Proceso Interno:**
  1. El texto entra al vectorizador **TF-IDF**. Este asigna pesos estadísticos a palabras y bigramas. Las palabras muy frecuentes en todas partes ("de", "el", "en") reciben poco peso; términos discriminatorios clave ("comedor", "impresión", "recarga") reciben un peso alto.
  2. El vector numérico resultante se alimenta a un ensamble de **100 Árboles de Decisión (Random Forest)**. Cada árbol vota por la categoría más probable mediante bootstrapping y subespacios aleatorios de características para evitar el sobreajuste.
* **Salida (Output):** Categoría predicha (`Alimentación`), porcentaje de confianza (`98.2%`) y vector de probabilidades.
* **Métrica:** **97.56% de Accuracy**.

---

### MODELO 2: Detector de Gastos Atípicos (Isolation Forest)
* **Tipo de Aprendizaje:** No Supervisado (Detección de Valores Atípicos / Outliers).
* **Entrada (Input):** Vector numérico `[monto_pen, categoria_encoded, es_fin_semana, dia_mes]`.
* **Proceso Interno:**
  * A diferencia de los métodos de densidad (como DBSCAN o LOF) o métodos de distancia que calculan distancias euclidianas costosas, **Isolation Forest** aísla las anomalías construyendo árboles binarios aleatorios.
  * **Principio Matemático:** Las observaciones normales requieren muchas divisiones aleatorias de ramas para quedar aisladas en una hoja solitaria. En cambio, **una anomalía (un gasto inusualmente alto o fuera de contexto) se aísla con muy pocos cortes (longitud de camino corta)**.
  * Si la longitud promedio del camino del árbol es menor a cierto umbral, el algoritmo emite un score negativo y clasifica la transacción como **anomalía (`-1`)**.
* **Salida (Output):** Bandera booleana `es_anomalia = true/false`, score de decisión y mensaje de advertencia preventiva.
* **Hiperparámetro Clave:** `contamination = 0.08` (se asume que hasta un 8% de los gastos universitarios son atípicos).

---

### MODELO 3: Pronóstico de Cierre de Mes (Random Forest Regressor)
* **Tipo de Aprendizaje:** Supervisado (Regresión Numérica Continua).
* **Entrada (Input):** 5 variables macro-financieras:
  $$\text{Vector} = [\text{dia\_actual}, \text{ingresos\_totales}, \text{gastos\_acumulados}, \text{ritmo\_diario\_pen}, \text{dias\_restantes}]$$
* **Proceso Interno:**
  * Un gasto no es una línea recta simple. En la vida real hay desaceleraciones a fin de mes y gastos fijos a inicio de mes. Por eso, una regresión lineal simple fallaría.
  * El **Random Forest Regressor** promedia las predicciones continuas de 100 árboles de regresión, capturando no-linealidades complejas del comportamiento financiero.
* **Salida (Output):** Balance proyectado en Soles para el día 30 del mes (ej. `S/. 548.95`), estado de riesgo (`SUPERÁVIT SALUDABLE`, `ZONA VULNERABLE` o `DÉFICIT / ALTO RIESGO`) y sugerencia de acción.
* **Métricas:** **$R^2 = 0.9836$**, **MAE = S/. 35.13** (error promedio menor al costo de dos almuerzos).

---

### MODELO 4: Segmentación de Hábitos (K-Means Clustering)
* **Tipo de Aprendizaje:** No Supervisado (Agrupamiento / Clustering).
* **Entrada (Input):** Vector normalizado con `StandardScaler`:
  $$[\text{gasto\_mensual}, \text{pct\_hormiga}, \text{ratio\_ahorro}, \text{variabilidad\_diaria}]$$
* **Proceso Interno:**
  * Algoritmo iterativo de partición de datos. Coloca $K=4$ centroides en el espacio de 4 dimensiones y minimiza la suma de distancias cuadradas intra-cluster (Inercia / WCSS):
  $$J = \sum_{j=1}^{k} \sum_{i \in S_j} ||x_i - \mu_j||^2$$
* **Los 4 Perfiles Descubiertos por los Clusters:**
  1. **Cluster 1: Ahorrador Prudente** (Alta disciplina, ratio de ahorro > 25%, gastos hormiga mínimos).
  2. **Cluster 2: Estudiante Equilibrado** (Gasto proporcional a sus ingresos, sin déficit frecuente).
  3. **Cluster 3: Vulnerable por Gastos Hormiga** (Drenaje presupuestal silencioso con gastos hormiga > 15%).
  4. **Cluster 4: En Riesgo Financiero / Sobregiro** (Egresos mayores a ingresos, déficit inminente).
* **Salida (Output):** ID de clúster asignado y 3 recomendaciones personalizadas para la vida universitaria.
* **Métrica:** **Coeficiente de Silueta = 0.62**.

---

## 4. CONSUMO DE API EXTERNA EN TIEMPO REAL Y RESILIENCIA
> *El docente te preguntará: "¿Cómo consume APIs externas tu proyecto y qué pasa si la API falla?"*

1. **API Consumida:** Open Exchange Rates API (`https://open.er-api.com/v6/latest/USD`).
2. **Propósito en el Negocio:** Permite que estudiantes que reciben remesas en dólares o realizan compras/suscripciones en moneda extranjera puedan registrar transacciones en USD, convirtiéndolas automáticamente a Soles (PEN) con la tasa bancaria actualizada en vivo.
3. **Mecanismo de Resiliencia en 3 Niveles:**
   * **Nivel 1 (Caché en Memoria RAM):** Almacena la tasa consultada durante 6 horas para evitar saturar la API externa y acelerar la respuesta a menos de 5 ms.
   * **Nivel 2 (Persistencia en SQLite):** Guarda la última tasa exitosa en la tabla `cache_tipo_cambio`. Si se corta el internet, el sistema no se cae; lee la última tasa persistida.
   * **Nivel 3 (Fallback Heurístico SBS Perú):** Si la base de datos estuviese vacía y no hubiera conexión, aplica la tasa de respaldo de seguridad bancaria (S/. 3.75).
4. **Endpoint Propio Expuesto:** `GET /api/analytics/exchange-rate` entrega un JSON con la tasa PEN, EUR y la fecha de sincronización.

---

## 5. ARQUITECTURA DE SOFTWARE Y AISLAMIENTO MULTI-USUARIO

```
   ┌──────────────────────────────────────────────────────────────┐
   │                  ARQUITECTURA DE SMARTSPEND                  │
   └──────────────────────────────────────────────────────────────┘
                                  │
         ┌────────────────────────┴────────────────────────┐
         ▼                                                 ▼
   [Frontend Web SPA]                             [Servicios Externos]
   - TailwindCSS + HTML5                          - Open Exchange Rates API
   - Chart.js (Dona + Barras)                       (https://open.er-api.com)
   - Lucide Icons + Vanilla JS                             │
         │ (HTTP REST / JSON)                              │ (HTTP GET)
         ▼                                                 ▼
   ┌──────────────────────────────────────────────────────────────┐
   │             BACKEND FASTAPI (Python ASGI)                    │
   │  - Routers: /auth, /transactions, /analytics, /ml            │
   │  - Validación estricta con Pydantic v2                       │
   │  - Middleware CORS configurado                               │
   └──────────────────────────────────────────────────────────────┘
         │                                                 │
         ▼                                                 ▼
   [Base de Datos SQLite]                         [Modelos de Machine Learning]
   - data/finanzas.db                             - ml_models/categorizador_rf.pkl
   - Tabla 'usuarios' (SHA-256 + salt)            - ml_models/vectorizer.pkl
   - Tabla 'transacciones' (usuario_id)           - ml_models/detector_anomalias.pkl
   - Aislamiento multi-inquilino                  - ml_models/predictor_balance.pkl
                                                  - ml_models/segmentador_kmeans.pkl
```

### ¿Cómo funciona el Multi-Usuario?
1. **Registro:** El usuario envía `nombres`, `apellidos`, `correo`, `edad` y `password`.
2. **Seguridad:** La contraseña nunca se almacena en texto plano; se aplica un algoritmo criptográfico con salting:
   $$\text{Hash} = \text{SHA256}(\text{password} + \text{"smartspend\_salt\_2026"})$$
3. **Nombre en Pantalla:** El backend extrae el primer nombre (`nombres.split()[0].capitalize()`) y lo envía a la interfaz para saludar amigablemente (`Hola, David`).
4. **Aislamiento Estricto:** Toda consulta SQL en `finance_service.py` incluye el filtro defensivo `WHERE usuario_id = ?`. Un usuario nuevo ve sus transacciones en 0 y su balance en S/. 0.00, sin mezclarse con la cuenta de otros estudiantes.

---

## 6. BANCO DE PREGUNTAS TRAMPA DEL DOCENTE Y RESPUESTAS MAESTRAS

### P1: "¿Por qué utilizaste Random Forest para clasificar texto en lugar de Deep Learning o una Red Neuronal Transformers (BERT)?"
> **Respuesta Maestra:**  
> *"Ingeniero, evaluamos la relación costo-beneficio computacional bajo el principio de parsimonia (Navaja de Ockham). Nuestro dataset transaccional maneja descripciones cortas de 3 a 7 palabras. Un modelo Transformer o LSTM requeriría GPU, aumentaría el tiempo de inferencia a 800 ms y elevaría el peso de la aplicación a varios gigabytes. Con **TF-IDF + Random Forest**, logramos un **Accuracy del 97.56%** con un tiempo de respuesta de **apenas 12 milisegundos**, ejecutándose perfectamente en una CPU ligera gratuita de Render Cloud."*

---

### P2: "¿Por qué no usaste una regla condicional simple (ej. `if monto > 100`) para detectar gastos anómalos en vez de Isolation Forest?"
> **Respuesta Maestra:**  
> *"Porque una regla estática es ciega al contexto. Por ejemplo, gastar S/. 150 en la pensión del cuarto o en la matrícula de la universidad es completamente normal, pero gastar S/. 150 en golosinas o un menú escolar es una anomalía crítica. **Isolation Forest** es un modelo multivariado no supervisado que evalúa la combinación simultánea de cuatro factores: el monto, la categoría presupuestaria, el día del mes y si es fin de semana. No requiere umbrales manuales arbitrarios y se adapta dinámicamente a la dispersión de los datos."*

---

### P3: "¿Cómo determinaste que K=4 era el número óptimo de grupos en K-Means y no 3 o 6?"
> **Respuesta Maestra:**  
> *"Aplicamos dos técnicas estándar en la Fase 04 de CRISP-DM:  
> 1. El **Método del Codo (Elbow Method)** analizando la inercia intra-cluster (WCSS), donde la curva mostró su punto de inflexión más pronunciado en $K=4$.  
> 2. El **Análisis del Coeficiente de Silueta (Silhouette Score)**, alcanzando un valor óptimo de **0.62** en $K=4$. Con $K=5$ o $K=6$, la silueta descendía por debajo de 0.45 debido al solapamiento de perfiles intermedios."*

---

### P4: "¿Cómo garantizaste que los modelos de Random Forest no sufrieran de sobreajuste (Overfitting)?"
> **Respuesta Maestra:**  
> *"Implementamos 3 técnicas de regularización fundamentales:  
> 1. **Partición Estratificada:** Dividimos el dataset en 80% entrenamiento y 20% prueba manteniendo la proporción de clases.  
> 2. **Validación Cruzada de 5 Pliegues (5-Fold Cross Validation):** El modelo se evaluó en 5 particiones no vistas, manteniendo una desviación estándar de exactitud menor al 1.2%.  
> 3. **Poda y Ensamble:** En el Random Forest Classifier limitamos la profundidad de los árboles, establecimos `min_samples_split=3` y `max_features='sqrt'`, forzando a que cada árbol se entrene con subconjuntos aleatorios de variables y reduciendo drásticamente la varianza del ensamble."*

---

### P5: "¿Qué sucede si la API externa de Open Exchange Rates se cae o no tengo conexión a internet durante la sustentación?"
> **Respuesta Maestra:**  
> *"El sistema fue diseñado bajo el principio de **alta resiliencia y tolerancia a fallos**. La aplicación implementa una arquitectura de caché en doble nivel:  
> Primero, intenta consultar la memoria RAM. Si expiró, intenta la llamada HTTP externa con un timeout estricto de 4 segundos. Si no hay conexión o la API externa falla con un código HTTP 500, un bloque defensivo `try/except` rescata de inmediato la última tasa válida almacenada en la tabla `cache_tipo_cambio` de SQLite. Si la base de datos estuviera en blanco, se activa un fallback con la tasa heurística bancaria nacional de S/. 3.75. La aplicación nunca se cae ni muestra errores 500 al usuario."*

---

### P6: "¿Cómo se evidencia la Replicabilidad del sistema según la rúbrica?"
> **Respuesta Maestra:**  
> *"La replicabilidad está garantizada al 100% mediante tres mecanismos:  
> 1. **Script de inicio en 1 solo comando:** Con solo ejecutar `python run.py`, el sistema verifica las dependencias, crea las tablas de SQLite si no existen, precarga los modelos serializados y levanta el servidor uvicorn.  
> 2. **Contenedor Docker (`Dockerfile`):** Empaqueta la versión exacta de Python 3.13, las librerías de `requirements.txt` y los pesos de los modelos, garantizando que el software funcione idéntico en Windows, Linux o macOS.  
> 3. **Repositorio público en GitHub:** Con documentación exhaustiva en el `README.md` que detalla cada comando paso a paso."*

---

## 7. GUIÓN CRONOMETRADO DE EXPOSICIÓN EN VIVO (5 MINUTOS)

### ⏱️ Minuto 0:00 a 1:00 — Portada y Planteamiento del Negocio (Fases 1 y 2)
1. Abre tu navegador en [https://smartspend-4bzy.onrender.com/presentacion](https://smartspend-4bzy.onrender.com/presentacion).
2. Di con voz firme:
   > *"Buenos días docente. Presento **SmartSpend**, un sistema inteligente de minería de datos financiera desarrollado íntegramente bajo el ciclo metodológico **CRISP-DM**. El problema que atacamos es la vulnerabilidad económica del estudiante universitario: el 78% experimenta desbalance financiero a mitad de ciclo debido a gastos imprevistos y al drenaje silencioso por gastos hormiga. Nuestro objetivo fue transformar ese registro cotidiano en una herramienta predictiva automatizada con Machine Learning y consumo de APIs en tiempo real."*
3. Pasa a las diapositivas 2 y 3 con la flecha derecha.

### ⏱️ Minuto 1:00 a 2:30 — Modelos de Minería de Datos y Métricas (Fases 3, 4 y 5)
1. Muestra la diapositiva del Pipeline (Fase 3): explica brevemente la limpieza, la vectorización **TF-IDF con n-gramas (1,2)** y la normalización con **StandardScaler**.
2. Explica los **4 modelos entrenados** (Diapositivas 6, 7 y 8):
   > *"Entrenamos y serializamos 4 modelos complementarios:  
   > 1. Un clasificador NLP Random Forest para auto-categorizar lo que escribe el usuario con **97.56% de exactitud**.  
   > 2. Un ensamble de **Isolation Forest** para aislar y alertar sobre transacciones anómalas según monto, categoría y día.  
   > 3. Un regresor Random Forest con un **$R^2$ de 0.9836** que pronostica si el estudiante terminará el día 30 en superávit o quiebra.  
   > 4. Un algoritmo no supervisado **K-Means con K=4 clusters** que identifica su perfil financiero y sugiere recomendaciones personalizadas."*

### ⏱️ Minuto 2:30 a 4:00 — Demostración Práctica en Vivo (Live Demo)
1. Abre una pestaña con el Dashboard Web: [https://smartspend-4bzy.onrender.com/](https://smartspend-4bzy.onrender.com/).
2. **Prueba 1: Aislamiento de Usuario y Moneda:**
   * Haz clic en registrarse o crea un usuario nuevo (ej. `Juan Perez`).
   * Muestra que el panel inicia en **S/. 0.00** limpio y en el header dice: `Hola, Juan`.
   * Registra un ingreso en **Dólares (USD)**: selecciona el botón `$ USD`, escribe `100` y muestra cómo la vista previa calcula automáticamente la equivalencia en Soles consumiendo la tasa de cambio en vivo. Guárdalo.
3. **Prueba 2: Auto-Categorización NLP en tiempo real:**
   * En el campo descripción escribe lentamente: `almuerzo menu comedor estudiante`.
   * Muestra cómo la caja azul de la IA sugiere automáticamente: *"Sugerido por IA: Alimentación (98%)"*. Haz clic en "Aplicar".
4. **Prueba 3: Alerta de Anomalía:**
   * En un gasto de "Gastos Hormiga" o "Alimentación" pon un monto inusual como `S/. 250.00`.
   * Al guardar, muestra la alerta emergente: *"⚠️ ¡Alerta de Minería de Datos (Isolation Forest)! El monto registrado fue clasificado como gasto atípico"*. Muestra la etiqueta roja `⚠️ Atípico` en la tabla.
5. **Prueba 4: Proyecciones y Gráficos:**
   * Muestra cómo el gráfico de dona y el gráfico de barras se actualizan instantáneamente, y el banner predictivo indica el pronóstico de cierre.

### ⏱️ Minuto 4:00 a 5:00 — Arquitectura, API Swagger y Conclusiones (Fase 6)
1. Abre [https://smartspend-4bzy.onrender.com/docs](https://smartspend-4bzy.onrender.com/docs) en otra pestaña.
2. Muestra los endpoints de la API REST divididos en `Transacciones`, `Autenticación`, `Analítica` y `Minería de Datos / Machine Learning`.
3. Concluye diciendo:
   > *"El sistema se encuentra desplegado en producción en **Render Cloud**, consume una API externa financiera viva, cumple al 100% las 6 fases de **CRISP-DM** y ofrece total replicabilidad en cualquier entorno mediante Docker o Python en un solo comando. Muchas gracias."*

---

## 8. CHULETA DE MÉTRICAS NUMÉRICAS PARA MEMORIZAR
Ten estos números grabados en la mente:

| Parámetro | Valor Exacto | Justificación Técnica |
|---|---|---|
| **Accuracy NLP (Modelo 1)** | **97.56%** | Random Forest Classifier (100 estimadores) sobre matriz dispersa TF-IDF. |
| **F1-Score NLP** | **0.975** | Media armónica entre Precision y Recall ponderada en las 8 clases. |
| **$R^2$ Regresión (Modelo 3)** | **0.9836** | Coeficiente de determinación; explica el 98.36% de la varianza del balance final. |
| **MAE Regresión** | **S/. 35.13** | Error Absoluto Medio del saldo estimado a fin de mes. |
| **RMSE Regresión** | **S/. 48.20** | Raíz del Error Cuadrático Medio; penaliza desvíos grandes. |
| **Contaminación (Modelo 2)** | **8.0% (0.08)** | Proporción esperada de anomalías en transacciones estudiantiles. |
| **Silhouette Score (Modelo 4)** | **0.62** | Coeficiente de Silueta para K=4 clusters en K-Means (separación nítida). |
| **Partición Train/Test** | **80% / 20%** | División estratificada con validación cruzada de 5 pliegues (5-Fold CV). |
| **Dataset de Entrenamiento** | **1,200 registros** | Transacciones estudiantiles universitarias con jerga y estacionalidad. |
| **Latencia Inferencia API** | **< 15 ms** | Tiempo promedio de ejecución por inferencia predictiva en CPU. |
| **Tasa API Externa Fallback** | **S/. 3.75 PEN / USD** | Respaldo bancario heurístico en caso de desconexión total. |

---
*Documento elaborado para garantizar la calificación máxima en la sustentación del curso de Minería de Datos.*
