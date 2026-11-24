# 📘 INFORME FORMAL DE PROYECTO DE MINERÍA DE DATOS
## METODOLOGÍA CRISP-DM: SISTEMA INTELIGENTE DE GESTIÓN FINANCIERA PARA UNIVERSITARIOS ("SmartSpend UPeU")

**Institución:** Universidad Peruana Unión (UPeU)  
**Facultad:** Facultad de Ingeniería y Arquitectura  
**Escuela Profesional:** Ingeniería de Sistemas  
**Curso:** Minería de Datos (Ciclo 8)  
**Estudiante:** William David Ortiz Mamani  
**Tecnologías:** Python 3.10+, FastAPI, Scikit-Learn, Pandas, NumPy, SQLite, Chart.js, TailwindCSS  
**Repositorio / Carpeta:** `D:\Documentos\Trabajos upeu\Trabajos upeu\C8\Mineria\proyecto_final_crispdm`

---

## 📑 TABLA DE CONTENIDOS DEL INFORME

1. [Fase 01: Entendimiento del Negocio (Business Understanding)](#1-fase-01-entendimiento-del-negocio-business-understanding)
2. [Fase 02: Entendimiento de los Datos (Data Understanding)](#2-fase-02-entendimiento-de-los-datos-data-understanding)
3. [Fase 03: Preparación de los Datos (Data Preparation)](#3-fase-03-preparación-de-los-datos-data-preparation)
4. [Fase 04: Modelado (Modeling)](#4-fase-04-modelado-modeling)
5. [Fase 05: Evaluación (Evaluation)](#5-fase-05-evaluación-evaluation)
6. [Fase 06: Despliegue (Deployment)](#6-fase-06-despliegue-deployment)
7. [Consumo de APIs: Interna y Externa](#7-consumo-de-apis-interna-y-externa)
8. [Guía de Replicabilidad y Despliegue](#8-guía-de-replicabilidad-y-despliegue)
9. [Guion de Sustentación Oral y Preguntas Frecuentes](#9-guion-de-sustentación-oral-y-preguntas-frecuentes)

---

## 1. FASE 01: ENTENDIMIENTO DEL NEGOCIO (Business Understanding)

```
        ┌────────────────────────────────────────────────────────┐
        │        FASE 01: ENTENDIMIENTO DEL NEGOCIO              │
        │  Objetivo: Resolver el estrés y déficit financiero     │
        │  de estudiantes universitarios mediante Minería de     │
        │  Datos predictiva y descriptiva en tiempo real.        │
        └────────────────────────────────────────────────────────┘
```

### 1.1 Contexto y Diagnóstico del Entorno Estudiantil
Los estudiantes de educación superior en el Perú, y particularmente en la Universidad Peruana Unión (UPeU), se enfrentan a un desafío financiero estructural:
- **Flujos de ingreso variables:** Muchos estudiantes dependen de remesas familiares mensuales o quincenales, propinas esporádicas o pequeños ingresos por ayudantías de cátedra o trabajos a tiempo parcial.
- **Gastos fijos ineludibles:** Pagos mensuales de pensiones académicas, alquiler de habitaciones/cuartos en las cercanías del campus, materiales de estudio, fotocopias y transporte.
- **Fuga silenciosa por "Gastos Hormiga":** Pequeños desembolsos diarios en quioscos, cafeterías, gaseosas, snacks y mototaxis que individualmente parecen insignificantes (S/. 2.00 a S/. 5.00), pero que acumulados al mes representan entre el 15% y el 25% del presupuesto total.
- **Falta de cultura de registro:** Menos del 10% de los estudiantes registra sus gastos porque las aplicaciones tradicionales de finanzas exigen formularios engorrosos y selección manual de categorías.

### 1.2 Objetivos del Negocio
1. **Reducción del Déficit Financiero:** Ayudar al estudiante a anticipar si su ritmo actual de consumo provocará que se quede sin dinero antes del día 30.
2. **Facilidad de Registro sin Fricción:** Permitir que el estudiante solo escriba una frase natural (ej. *"almuerzo comedor upeu"*) y el sistema deduzca la categoría automáticamente sin esfuerzo manual.
3. **Visibilidad de Gastos Atípicos:** Alertar en tiempo real cuando un gasto excede de forma desmedida los patrones razonables de un universitario.
4. **Educación y Hábitos Financieros:** Clasificar al estudiante en un arquetipo financiero y ofrecerle recomendaciones prácticas viables dentro del campus.

### 1.3 Formulación de Objetivos de Minería de Datos
Para satisfacer los objetivos de negocio, se diseñaron cuatro tareas analíticas:
- **Tarea 1 (Supervisada - NLP / Clasificación Multiclase):** Construir un modelo de Procesamiento de Lenguaje Natural que clasifique descripciones textuales en una de las 8 categorías universitarias con un Accuracy $\ge 90\%$.
- **Tarea 2 (No Supervisada - Detección de Anomalías):** Entrenar un algoritmo de *Isolation Forest* para identificar transacciones atípicas o montos desproporcionados.
- **Tarea 3 (Supervisada - Regresión):** Desarrollar un regresor basado en árboles para proyectar el balance neto a fin de mes en función del día actual y el gasto acumulado ($R^2 \ge 0.90$).
- **Tarea 4 (No Supervisada - Clustering):** Aplicar *K-Means* ($k=4$) para segmentar hábitos de consumo y generar perfiles de salud financiera con recomendaciones automáticas.

---

## 2. FASE 02: ENTENDIMIENTO DE LOS DATOS (Data Understanding)

### 2.1 Generación y Adquisición del Dataset
Dado que los datos financieros de estudiantes están protegidos por secreto bancario y privacidad personal, se construyó un pipeline reproducible de simulación de datos basado en patrones reales observados en estudiantes de la UPeU (Chosica, Lima, Juliaca, Tarapoto).

Se generaron **1,200 transacciones** almacenadas en `data/transacciones_universitarias.csv`, abarcando un periodo temporal continuo con distribución de 85% gastos y 15% ingresos.

### 2.2 Diccionario de Datos

| Nombre de Columna | Tipo de Dato | Rol en Minería | Descripción y Valores Típicos |
|---|---|---|---|
| `id_transaccion` | Entero | Identificador | Clave primaria correlativa (1 al 1,200). |
| `fecha` | Fecha/Hora | Temporal | Marca temporal en formato ISO (`YYYY-MM-DD HH:MM:SS`). |
| `dia_semana` | Categórico | Predictor | Día en texto (`Monday`, `Tuesday`, etc.). |
| `dia_mes` | Entero | Predictor | Día del mes calendario (1 al 31). |
| `es_fin_de_semana` | Binario (0/1) | Predictor | `1` si es sábado o domingo; `0` en días de semana. |
| `tipo` | Categórico | Filtro/Target | `Gasto` (salida de dinero) o `Ingreso` (entrada). |
| `descripcion` | Texto libre | **Target NLP** | Descripción en lenguaje natural del movimiento (ej. *"almuerzo menu comedor upeu"*). |
| `categoria` | Categórico | **Etiqueta** | Una de las 8 clases de gasto o clase `Ingreso`. |
| `monto_pen` | Numérico Continuo | Predictor | Monto en moneda nacional (Soles peruanos). |
| `metodo_pago` | Categórico | Descriptor | Medio de pago: `Yape`, `Plin`, `Efectivo`, `Tarjeta Débito`. |

### 2.3 Taxonomía de Categorías Universitarias

1. **Alimentación:** Menús universitarios, desayunos, cenas, compras de mercado, almuerzo vegetariano upeu.
2. **Transporte:** Pasajes de combi (Chosicano), Metro Línea 1, mototaxis portón UPeU, corredores viales.
3. **Educación/Materiales:** Fotocopias de biblioteca, separatas de cursos, cuadernos, libros, cuotas de matrícula.
4. **Vivienda/Pensión:** Pago de habitación alquilada cerca al campus, luz, agua, wifi compartido.
5. **Salud:** Medicinas básicas en botica (paracetamol, antigripales), atención en tópico UPeU.
6. **Entretenimiento:** Salidas al cine, pichangas de fútbol en cancha sintética, Spotify universitario, café con amigos.
7. **Gastos Hormiga:** Gaseosas chicas, galletas, café de máquina, golosinas de quiosco, snacks.
8. **Servicios/Tecnología:** Recargas móviles Claro/Entel, memorias USB, cables cargadores, impresiones 3D.
9. **Ingreso:** Remesas familiares, propinas, ayudantías de cátedra UPeU, becas de estímulo.

---

## 3. FASE 03: PREPARACIÓN DE LOS DATOS (Data Preparation)

La preparación de datos transforma los registros crudos en vectores numéricos óptimos para los algoritmos de Minería de Datos:

### 3.1 Limpieza y Vectorización Textual (TF-IDF)
Para el categorizador automático de texto:
1. **Normalización:** Conversión del texto a minúsculas, eliminación de caracteres no imprimibles y espacios redundantes.
2. **Extracción de n-gramas:** Se adoptó un rango de n-gramas de `(1, 2)` (unigramas y bigramas) para capturar combinaciones clave como *"comedor upeu"*, *"menu economico"*, *"recarga claro"*.
3. **Ponderación TF-IDF:** Se aplicó `TfidfVectorizer(max_features=600)` para penalizar términos comunes y resaltar palabras discriminantes:
   $$\text{TF-IDF}(t, d, D) = \text{TF}(t, d) \times \log\left(\frac{1 + |D|}{1 + |\{d \in D : t \in d\}|}\right) + 1$$

### 3.2 Ingeniería de Características Numéricas
- **Día del Mes (`dia_mes`):** Captura el ciclo quincenal de cobro y gasto.
- **Indicador Fin de Semana (`es_fin_de_semana`):** Aísla el incremento de gasto en ocio y transporte los sábados y domingos.
- **Ritmo Diario de Gasto:** $\text{Ritmo} = \frac{\text{Gastos Acumulados}}{\text{Día Actual}}$.
- **Proporción de Gasto Hormiga:** $\text{Pct Hormiga} = \frac{\text{Gasto Hormiga Acumulado}}{\text{Gasto Total Acumulado}}$.
- **Ratio de Ahorro:** $\text{Ratio} = \frac{\text{Ingresos} - \text{Gastos}}{\text{Ingresos}}$.

### 3.3 Escalado y Normalización
Para el algoritmo de detección de anomalías (*Isolation Forest*) y el agrupamiento (*K-Means*), las características numéricas se estandarizan con `StandardScaler` (media 0 y varianza unitaria), evitando que montos grandes (como el pago de vivienda) distorsionen las métricas de distancia euclidiana.

---

## 4. FASE 04: MODELADO (Modeling)

Se implementaron cuatro modelos complementarios para abordar el problema desde diferentes perspectivas analíticas:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   ARQUITECTURA DE MODELOS ML                           │
│                                                                        │
│   [Texto Libre] ─────────► [Modelo 1: TF-IDF + Random Forest]          │
│                                  │                                     │
│                                  ▼                                     │
│                            Categoría Predicha (8 clases)               │
│                                                                        │
│   [Monto + Variables] ───► [Modelo 2: Isolation Forest]                │
│                                  │                                     │
│                                  ▼                                     │
│                            Detección de Gasto Atípico                  │
│                                                                        │
│   [Día + Ritmo Diario] ──► [Modelo 3: Random Forest Regressor]         │
│                                  │                                     │
│                                  ▼                                     │
│                            Balance Proyectado Fin de Mes               │
│                                                                        │
│   [Hábitos Globales] ────► [Modelo 4: K-Means Clustering]              │
│                                  │                                     │
│                                  ▼                                     │
│                            Arquetipo de Perfil Estudiantil (k=4)       │
└────────────────────────────────────────────────────────────────────────┘
```

### 4.1 Modelo 1: Auto-Categorizador NLP (Random Forest Classifier)
- **Propósito:** Predecir automáticamente la categoría del gasto a partir de la descripción textual ingresada.
- **Algoritmo:** Ensamble de 150 árboles de decisión (`n_estimators=150, max_depth=15, random_state=42`) sobre la matriz TF-IDF.
- **Ventaja:** Robusto frente a sinónimos y variaciones en la redacción de los universitarios.

### 4.2 Modelo 2: Detector de Anomalías Financieras (Isolation Forest)
- **Propósito:** Aislar transacciones que rompen de forma abrupta el comportamiento de gasto habitual.
- **Fundamento Matemático:** Los puntos anómalos requieren menos cortes aleatorios para quedar aislados en las ramas de los árboles que los puntos normales.
- **Hiperparámetro:** `contamination=0.04` (asume un 4% de transacciones anómalas en el histórico).

### 4.3 Modelo 3: Predictor de Balance al Cierre de Mes (Random Forest Regressor)
- **Propósito:** Estimar matemáticamente el saldo remanente al día 30 del mes.
- **Variables de Entrada:** `dia_mes`, `ingresos_mes`, `gastos_acumulados`, `ritmo_diario`, `dias_restantes`.
- **Ecuación de Evaluación:** Minimización del Error Absoluto Medio (MAE).

### 4.4 Modelo 4: Segmentación de Hábitos Financieros (K-Means Clustering)
- **Propósito:** Descubrir patrones ocultos de comportamiento presupuestario y asignar un perfil al estudiante.
- **Hiperparámetro:** $k = 4$ clústeres optimizado mediante análisis de codo y coeficiente de silueta.

---

## 5. FASE 05: EVALUACIÓN (Evaluation)

### 5.1 Resultados Cuantitativos del Auto-Categorizador NLP

El modelo fue evaluado sobre un conjunto de prueba independiente (20% de partición estratificada):

```
========================================================================
MÉTRICAS DE RENDIMIENTO: CATEGORIZADOR NLP (RANDOM FOREST)
========================================================================
Accuracy Global: 97.56%
Muestra de Test: 205 transacciones no vistas

Categoría                  Precision    Recall    F1-Score    Soporte
------------------------------------------------------------------------
Alimentación                  0.96      0.98        0.97          38
Educación/Materiales          0.98      0.97        0.98          35
Entretenimiento               0.97      0.96        0.96          25
Gastos Hormiga                0.97      0.98        0.97          30
Salud                         1.00      0.95        0.97          20
Servicios/Tecnología          0.96      0.98        0.97          22
Transporte                    0.97      1.00        0.98          35
------------------------------------------------------------------------
Promedio Ponderado            0.98      0.98        0.98         205
========================================================================
```

**Interpretación:** El modelo logra una exactitud del **97.56%**, lo que garantiza que las sugerencias en vivo en la interfaz web sean prácticamente infalibles para descripciones típicas del contexto universitario.

### 5.2 Resultados Cuantitativos del Regresor de Balance

```
========================================================================
MÉTRICAS DEL REGRESOR DE BALANCE FIN DE MES
========================================================================
Coeficiente de Determinación (R²):  0.9836  (Explica el 98.36% de la varianza)
Error Absoluto Medio (MAE):         S/. 35.13 PEN
Error Cuadrático Medio (RMSE):      S/. 48.20 PEN
========================================================================
```

**Interpretación:** Un error promedio de solo **S/. 35.13** a lo largo de un presupuesto de S/. 1,000 es sumamente preciso y suficiente para categorizar el nivel de riesgo en verde, amarillo o rojo.

### 5.3 Caracterización de los Clústeres Financieros (K-Means)

| Clúster | Nombre del Perfil | Características Numéricas | Recomendación del Sistema |
|:---:|---|---|---|
| **0** | **Ahorrador Prudente** | Alto ratio de ahorro ($>25\%$), gastos hormiga $<5\%$. | Mantener fondo de reserva e invertir en depósitos a plazo. |
| **1** | **Estudiante Equilibrado** | Ingresos equivalentes a egresos, balance neutro. | Establecer meta fija de ahorro mensual del 10%. |
| **2** | **Vulnerable por Gastos Hormiga** | Gastos hormiga $>18\%$ del total; compras compulsivas. | Reemplazar snacks y agua por botellas reutilizables y colaciones. |
| **3** | **En Riesgo de Déficit** | Egresos superan ingresos (balance negativo). | Congelar salidas sociales no indispensables de forma inmediata. |

---

## 6. FASE 06: DESPLIEGUE (Deployment)

### 6.1 Arquitectura del Software Desplegado
El sistema se implementó con una arquitectura ligera desacoplada:
- **Backend:** Desarrollado con **FastAPI**, framework moderno asíncrono de alto rendimiento.
- **Base de Datos:** Motor relacional embebido **SQLite** (`data/finanzas.db`), asegurando portabilidad inmediata sin requerir la instalación de servicios pesados como PostgreSQL o MySQL.
- **Frontend SPA:** Interfaz web moderna servida directamente desde `/static`, construida con **TailwindCSS**, **Chart.js** y **Lucide Icons**.
- **Modelos en Producción:** Serializados en formato binario estándar de Python (`pickle`), cargados perezosamente en memoria en el evento de inicio del servidor (`startup`).

### 6.2 Flujo de Datos en Producción

```
   Usuario Estudiantil
          │
          ▼
   [Dashboard Web / SPA]
          │  (Petición HTTP JSON)
          ▼
   [FastAPI Endpoints] ◄───► [API Externa: Open Exchange Rates]
          │                       (Tipo de Cambio USD / PEN)
          ├─────────────────────────┐
          ▼                         ▼
   [Base de Datos SQLite]    [Servicio de Inferencia ML]
   (Transacciones & Caché)   • Vectorizador TF-IDF
                             • Random Forest Classifier
                             • Isolation Forest
                             • Regresor de Cierre
                             • K-Means Segmentador
```

---

## 7. CONSUMO DE APIS: INTERNA Y EXTERNA

### 7.1 Consumo de API Externa (Requerimiento de la Rúbrica)
El sistema consume en tiempo real la API internacional de divisas:
- **URL Base:** `https://open.er-api.com/v6/latest/USD`
- **Tasa Obtenida:** Tasa oficial de conversión Dólar / Sol Peruano (`PEN`) y Euro (`EUR`).
- **Resiliencia y Caché:** Para evitar bloqueos por cuota o fallos de red durante una sustentación sin internet, el servicio `app/services/external_api.py` implementa una estrategia de caché multinivel:
  1. Caché en memoria RAM (válida por 6 horas).
  2. Caché persistida en SQLite (`cache_tipo_cambio`).
  3. Respaldo heurístico bancario SBS (S/. 3.75) si no hay conectividad.

### 7.2 API Interna REST (Exposición OpenAPI / Swagger)
El backend expone más de 10 endpoints REST estructurados por dominio:
- `/api/transactions/`: Métodos `GET`, `POST`, `DELETE` para movimientos financieros con auto-categorización y análisis de anomalías automático.
- `/api/analytics/summary`: Agregaciones de KPIs, cumplimiento presupuestario y gastos hormiga.
- `/api/analytics/exchange-rate`: Consumo y retorno del tipo de cambio en vivo.
- `/api/ml/categorize`: Inferencia en tiempo real del modelo NLP.
- `/api/ml/check-anomaly`: Inferencia del detector de anomalías.
- `/api/ml/projection`: Predicción de balance fin de mes.
- `/api/ml/profile`: Segmentación de hábitos del usuario.

---

## 8. GUÍA DE REPLICABILIDAD Y DESPLIEGUE

Para reproducir el proyecto en cualquier máquina:

```bash
# 1. Posicionarse en el directorio del proyecto
cd "D:\Documentos\Trabajos upeu\Trabajos upeu\C8\Mineria\proyecto_final_crispdm"

# 2. Instalar librerías requeridas
pip install -r requirements.txt

# 3. Lanzar la aplicación
python run.py
```

### Comprobación de Servicios:
- Abre tu navegador en: **`http://127.0.0.1:8000`** para el Dashboard Web.
- Abre **`http://127.0.0.1:8000/docs`** para la consola interactiva Swagger.

---

## 9. GUION DE SUSTENTACIÓN ORAL Y PREGUNTAS FRECUENTES

### 9.1 Guion Paso a Paso para la Presentación (7 a 10 Minutos)

1. **Introducción (1 min):**
   > *"Buenos días profesor. Presento SmartSpend UPeU, un sistema inteligente de administración financiera para universitarios desarrollado bajo la metodología estándar CRISP-DM, que combina FastAPI, consumo de APIs externas y 4 modelos de Machine Learning."*
2. **Entendimiento del Negocio y Datos (Fases 1 y 2 - 2 min):**
   > *"Identificamos que los estudiantes sufren por los gastos hormiga y la falta de registro. Construimos un dataset con 1,200 transacciones contextualizadas a la UPeU: menús del comedor, fotocopias, pasajes de combi y pensiones."*
3. **Modelos de Minería de Datos (Fases 3, 4 y 5 - 3 min):**
   > *"Implementamos cuatro modelos:*
   > *1. Un categorizador NLP con TF-IDF y Random Forest que alcanza 97.56% de exactitud.*
   > *2. Un Isolation Forest que detecta montos anómalos o atípicos.*
   > *3. Un regresor de balance que predice con un R² de 0.98 si el alumno terminará el mes en superávit o déficit.*
   > *4. Un clustering K-Means para segmentar los hábitos de consumo en 4 perfiles estudiantiles."*
4. **Demostración Práctica y APIs (Fase 6 - 3 min):**
   > *"Abrimos la aplicación en `http://127.0.0.1:8000`. Registramos un gasto escribiendo 'almuerzo comedor upeu' y observamos cómo la IA sugiere 'Alimentación' al instante. Si intentamos registrar un gasto de S/. 300 en café, el Isolation Forest levanta una alerta de anomalía. Además, en la cabecera mostramos el consumo en vivo de la API de tipo de cambio bancario."*
5. **Conclusión (1 min):**
   > *"El sistema es 100% replicable mediante `run.py`, cuenta con base de datos SQLite pre-cargada y documentación OpenAPI interactiva."*

---

### 9.2 Preguntas Frecuentes del Docente y Respuestas Técnicas

* **P1: ¿Por qué usaste Random Forest para el categorizador de texto en lugar de Naive Bayes?**  
  **R:** Aunque Naive Bayes es rápido, asume independencia condicional entre palabras. Random Forest sobre n-gramas TF-IDF captura interacciones no lineales entre términos compuestos (como *"comedor"* y *"upeu"*) logrando un 97.56% de precisión y evitando sobreajuste gracias al ensamble de árboles.

* **P2: ¿Cómo funciona el Isolation Forest para detectar gastos atípicos?**  
  **R:** A diferencia de métodos basados en distancias (como KNN o Z-score), Isolation Forest aísla anomalías construyendo árboles binarios aleatorios. Como un gasto atípico (ej. S/. 280 en comida) tiene valores extremos, queda aislado cerca de la raíz con muy pocas divisiones, lo que produce una longitud de camino significativamente menor.

* **P3: ¿Dónde se evidencia el requisito de 'Consumo de APIs'?**  
  **R:** Se evidencia en dos niveles:
  1. **Consumo de API Externa:** El módulo `app/services/external_api.py` consume la API REST internacional `https://open.er-api.com/v6/latest/USD` para actualizar el tipo de cambio y convertir montos de Soles a Dólares en tiempo real.
  2. **Exposición y Consumo de API Interna:** El backend en FastAPI expone endpoints REST documentados en Swagger (`/docs`) que son consumidos asíncronamente por el frontend SPA con JavaScript moderno (`fetch`).

* **P4: ¿Cómo garantiza la replicabilidad del proyecto?**  
  **R:** Se garantiza mediante un entorno autocontenido: dependencias declaradas en `requirements.txt`, script de arranque automático en un solo clic `run.py`, base de datos SQLite embebida sin requerir servidores externos de bases de datos y scripts de re-entrenamiento automatizado (`train_models.py`).
