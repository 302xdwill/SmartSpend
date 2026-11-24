"""
=============================================================================
PIPELINE DE ENTRENAMIENTO DE MINERÍA DE DATOS (CRISP-DM)
Proyecto: SmartSpend UPeU - Sistema Financiero Inteligente para Universitarios
Fases: 02 (Datos), 03 (Preparación), 04 (Modelado), 05 (Evaluación)
=============================================================================
"""

import os
import random
import pickle
import json
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, IsolationForest
from sklearn.cluster import KMeans
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report, mean_absolute_error, r2_score, silhouette_score

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
MODELS_DIR = os.path.dirname(__file__)
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# FASE 02: GENERACIÓN DE DATOS REALISTAS CONTEXTUALIZADOS A LA UPeU
# ---------------------------------------------------------------------------
print("[CRISP-DM] Fase 02: Generando dataset transaccional universitario...")

CATEGORIAS_GASTO = {
    "Alimentación": [
        ("almuerzo menu comedor upeu", 8.0, 14.0),
        ("desayuno cafeteria upeu pan con palta y avena", 3.5, 6.0),
        ("cena chifa chaufa con wantan", 10.0, 16.0),
        ("menu economico cerca upeu entrada y segundo", 7.5, 12.0),
        ("compras de viveres mercado fruta y verduras", 20.0, 55.0),
        ("almuerzo vegetariano cafeteria campus", 9.0, 15.0),
        ("empanada y jugo surtido descanso", 5.0, 8.5),
        ("hamburguesa artesanal salida nocturna", 12.0, 22.0),
        ("compras supermercado leche avena galletas", 25.0, 65.0),
        ("desayuno emoliente con pan con tortilla", 2.5, 5.0)
    ],
    "Transporte": [
        ("pasaje combi chosicano ida y vuelta", 3.0, 7.0),
        ("pasaje linea 1 metro de lima tarjeta", 3.0, 6.0),
        ("mototaxi upeu porton a cuarto", 2.0, 4.0),
        ("pasaje corredor rojo javier prado", 3.5, 7.0),
        ("colectivo chosica a vitarte", 5.0, 10.0),
        ("pasaje bus metropolitano alimentador", 3.5, 7.0),
        ("taxi aplicacion emergencia de lluvia", 15.0, 30.0),
        ("recarga tarjeta lima pass metropolitano", 10.0, 20.0)
    ],
    "Educación/Materiales": [
        ("fotocopias e impresiones biblioteca separatas", 2.0, 8.0),
        ("cuaderno espiral a4 y lapiceros faber castell", 8.0, 18.0),
        ("libro fisica universitaria segunda mano", 20.0, 45.0),
        ("anillado e impresion proyecto final mineria", 10.0, 25.0),
        ("cuota mensualidad matricula universidad upeu", 350.0, 750.0),
        ("tramite certificado de notas facultad", 15.0, 30.0),
        ("materiales para maqueta y exposicion", 15.0, 40.0),
        ("pago de carnet universitario upeu", 25.0, 35.0)
    ],
    "Vivienda/Pensión": [
        ("pago mensual de cuarto alquiler cerca upeu", 200.0, 450.0),
        ("cuota de agua y luz de la habitacion", 20.0, 50.0),
        ("cuota servicio internet wifi del cuarto", 20.0, 40.0),
        ("compra de utiles de aseo detergente y jabon", 15.0, 35.0),
        ("garrafon de agua purificada 20 litros", 12.0, 18.0)
    ],
    "Salud": [
        ("paracetamol e ibuprofeno botica farmacia", 4.0, 12.0),
        ("pastillas para el dolor de cabeza y antigripal", 5.0, 15.0),
        ("consulta y medicina topico upeu", 10.0, 25.0),
        ("vitaminas y jarabe para la tos", 15.0, 35.0),
        ("pasta dental y cepillo de dientes", 8.0, 16.0)
    ],
    "Entretenimiento": [
        ("suscripcion mensual spotify plan universitario", 11.9, 13.9),
        ("cuota netflix compartido con amigos", 10.0, 18.0),
        ("salida al cine entrada y combo canchita", 18.0, 35.0),
        ("partido de futbol alquiler de cancha sintetica", 8.0, 15.0),
        ("salida a tomar cafe con companeros", 10.0, 22.0),
        ("helado artesanal parque chosica", 5.0, 12.0)
    ],
    "Gastos Hormiga": [
        ("gaseosa inka kola helada 500ml", 2.5, 3.5),
        ("galletas casino y chicles", 1.5, 3.0),
        ("cafe pasado de maquina vaso", 1.5, 3.0),
        ("chupetin y caramelos quiosco campus", 1.0, 2.5),
        ("bolsa de piqueos papas lays", 2.0, 4.0),
        ("snack de platano chifle salado", 1.5, 3.0),
        ("botella de agua mineral helada", 1.5, 2.5)
    ],
    "Servicios/Tecnología": [
        ("recarga claro movil paquete de datos", 10.0, 20.0),
        ("recarga entel llamadas e internet", 10.0, 20.0),
        ("memoria usb 32gb para tareas y trabajos", 18.0, 30.0),
        ("cable cargador tipo c para celular", 12.0, 25.0),
        ("impresion 3d prototipo de ingenieria", 15.0, 35.0)
    ]
}

INGRESOS_EJEMPLOS = [
    ("remesa mensual enviada por los padres", 350.0, 850.0),
    ("propina fin de semana abuelos", 30.0, 100.0),
    ("pago de ayudantia de catedra upeu", 150.0, 300.0),
    ("venta de alfajores y queques en campus", 40.0, 90.0),
    ("trabajo part time atencion soporte sabado", 100.0, 250.0),
    ("devolucion de prestamo amigo companero", 20.0, 60.0),
    ("beca estimulo academico upeu", 200.0, 400.0)
]

METODOS_PAGO = ["Yape", "Plin", "Efectivo", "Tarjeta Débito"]

# Generar 1,200 transacciones para entrenamiento robusto
filas = []
fecha_inicio = datetime(2026, 8, 1)

for i in range(1, 1201):
    fecha = fecha_inicio + timedelta(days=random.randint(0, 115), hours=random.randint(7, 22))
    dia_semana = fecha.strftime("%A")
    es_fin_de_semana = 1 if fecha.weekday() >= 5 else 0
    dia_mes = fecha.day
    
    # 85% gastos, 15% ingresos (proporción realista universitaria)
    if random.random() < 0.85:
        tipo = "Gasto"
        categoria = random.choice(list(CATEGORIAS_GASTO.keys()))
        plantilla, min_m, max_m = random.choice(CATEGORIAS_GASTO[categoria])
        # Ruido y variaciones en texto
        prefijo = random.choice(["", "pago de ", "compra de ", "gasto en ", "recibo "])
        descripcion = f"{prefijo}{plantilla}".strip()
        monto = round(random.uniform(min_m, max_m), 2)
        
        # Inyectar pequeñas anomalías sintéticas controladas (2% del total)
        if random.random() < 0.02 and categoria != "Vivienda/Pensión":
            monto = round(monto * random.uniform(4.0, 8.0), 2) # Gasto desmedido atípico
    else:
        tipo = "Ingreso"
        categoria = "Ingreso"
        plantilla, min_m, max_m = random.choice(INGRESOS_EJEMPLOS)
        descripcion = plantilla
        monto = round(random.uniform(min_m, max_m), 2)
        
    metodo = random.choice(METODOS_PAGO)
    filas.append({
        "id_transaccion": i,
        "fecha": fecha.strftime("%Y-%m-%d %H:%M:%S"),
        "dia_semana": dia_semana,
        "dia_mes": dia_mes,
        "es_fin_de_semana": es_fin_de_semana,
        "tipo": tipo,
        "descripcion": descripcion,
        "categoria": categoria,
        "monto_pen": monto,
        "metodo_pago": metodo
    })

df = pd.DataFrame(filas)
csv_path = os.path.join(DATA_DIR, "transacciones_universitarias.csv")
df.to_csv(csv_path, index=False, encoding="utf-8")
print(f"Dataset generado exitosamente: {csv_path} ({df.shape[0]} filas, {df.shape[1]} columnas)")

# ---------------------------------------------------------------------------
# FASE 03: PREPARACIÓN DE DATOS (DATA PREPARATION)
# ---------------------------------------------------------------------------
print("[CRISP-DM] Fase 03: Preparando y transformando variables...")

# Filtrar solo gastos para el categorizador NLP
df_gastos = df[df["tipo"] == "Gasto"].copy()

# ---------------------------------------------------------------------------
# FASE 04: MODELADO (MODELING)
# ---------------------------------------------------------------------------
print("[CRISP-DM] Fase 04: Entrenando los 4 modelos de Minería de Datos...")

# 1. MODELO 1: Categorizador Inteligente NLP (TF-IDF + Random Forest)
vectorizer = TfidfVectorizer(max_features=600, ngram_range=(1, 2), lowercase=True)
X_text = vectorizer.fit_transform(df_gastos["descripcion"])
y_cat = df_gastos["categoria"]

X_train, X_test, y_train, y_test = train_test_split(
    X_text, y_cat, test_size=0.20, random_state=SEED, stratify=y_cat
)

clf_categoria = RandomForestClassifier(n_estimators=150, max_depth=15, random_state=SEED, n_jobs=-1)
clf_categoria.fit(X_train, y_train)

# 2. MODELO 2: Detector de Gastos Anómalos (Isolation Forest)
# Se prepara matriz de características para detectar transacciones atípicas
le_cat = LabelEncoder()
df_gastos["cat_encoded"] = le_cat.fit_transform(df_gastos["categoria"])

features_anomalia = ["monto_pen", "cat_encoded", "es_fin_de_semana", "dia_mes"]
scaler_anomalia = StandardScaler()
X_anom = scaler_anomalia.fit_transform(df_gastos[features_anomalia])

iso_forest = IsolationForest(contamination=0.04, random_state=SEED)
iso_forest.fit(X_anom)

# 3. MODELO 3: Predictor de Balance Fin de Mes (Regresión Random Forest)
# Simulación de estados de cuenta a distintos días del mes para proyectar cierre
sim_dias = []
for _ in range(1000):
    dia = random.randint(3, 28)
    ingresos = random.uniform(500, 1400)
    ritmo_diario = random.uniform(12, 38)
    gastos_acumulados = ritmo_diario * dia
    dias_restantes = 30 - dia
    # Balance real final a día 30
    gasto_total_estimado = gastos_acumulados + (ritmo_diario * dias_restantes * random.uniform(0.85, 1.15))
    balance_final = round(ingresos - gasto_total_estimado, 2)
    
    sim_dias.append({
        "dia_mes": dia,
        "ingresos_mes": ingresos,
        "gastos_acumulados": gastos_acumulados,
        "ritmo_diario": ritmo_diario,
        "dias_restantes": dias_restantes,
        "balance_fin_mes": balance_final
    })

df_sim = pd.DataFrame(sim_dias)
X_bal = df_sim[["dia_mes", "ingresos_mes", "gastos_acumulados", "ritmo_diario", "dias_restantes"]]
y_bal = df_sim["balance_fin_mes"]

X_tr_b, X_te_b, y_tr_b, y_te_b = train_test_split(X_bal, y_bal, test_size=0.20, random_state=SEED)
reg_balance = RandomForestRegressor(n_estimators=120, max_depth=10, random_state=SEED)
reg_balance.fit(X_tr_b, y_tr_b)

# 4. MODELO 4: Segmentación de Hábitos Financieros (K-Means Clustering)
# Perfiles basados en: gasto diario promedio, % gastos hormiga, ratio ahorro
sim_perfiles = []
for _ in range(600):
    ingr = random.uniform(400, 1500)
    gasto = random.uniform(300, 1600)
    pct_hormiga = random.uniform(0.02, 0.35)
    ratio_ahorro = max(-1.0, min(1.0, (ingr - gasto) / ingr))
    variabilidad = random.uniform(5, 50)
    sim_perfiles.append({
        "gasto_mensual": gasto,
        "pct_hormiga": pct_hormiga,
        "ratio_ahorro": ratio_ahorro,
        "variabilidad": variabilidad
    })

df_perfiles = pd.DataFrame(sim_perfiles)
scaler_cluster = StandardScaler()
X_cluster = scaler_cluster.fit_transform(df_perfiles)

kmeans = KMeans(n_clusters=4, random_state=SEED, n_init=10)
kmeans.fit(X_cluster)

# Mapeo interpretativo de los 4 clusters
NOMBRES_CLUSTERS = {
    0: "Ahorrador Prudente (Bajo gasto hormiga y superávit constante)",
    1: "Estudiante Equilibrado (Presupuesto balanceado y gastos controlados)",
    2: "Vulnerable por Gastos Hormiga (Drenaje presupuestario en compras menores)",
    3: "En Riesgo Financiero (Déficit recurrente y gastos por encima del ingreso)"
}

# ---------------------------------------------------------------------------
# FASE 05: EVALUACIÓN (EVALUATION)
# ---------------------------------------------------------------------------
print("[CRISP-DM] Fase 05: Evaluando rendimiento de los modelos...")

y_pred_cat = clf_categoria.predict(X_test)
acc_cat = accuracy_score(y_test, y_pred_cat)
report_cat = classification_report(y_test, y_pred_cat, output_dict=True)

y_pred_bal = reg_balance.predict(X_te_b)
mae_bal = mean_absolute_error(y_te_b, y_pred_bal)
r2_bal = r2_score(y_te_b, y_pred_bal)

sil_score = silhouette_score(X_cluster, kmeans.labels_)

print("="*60)
print(f"-> 1. Categorizador NLP (Random Forest): Accuracy = {acc_cat*100:.2f}%")
print(f"-> 2. Predictor Balance Fin de Mes: R2 = {r2_bal:.4f} | MAE = S/. {mae_bal:.2f}")
print(f"-> 3. Detector Anomalías (Isolation Forest): 4% de transacciones marcadas")
print(f"-> 4. Segmentación K-Means: Silhouette Score = {sil_score:.4f}")
print("="*60)

# ---------------------------------------------------------------------------
# SERIALIZACIÓN Y GUARDADO DE ARTEFACTOS
# ---------------------------------------------------------------------------
artifacts = {
    "vectorizer.pkl": vectorizer,
    "categorizador_rf.pkl": clf_categoria,
    "le_categoria.pkl": le_cat,
    "scaler_anomalia.pkl": scaler_anomalia,
    "detector_anomalias.pkl": iso_forest,
    "predictor_balance.pkl": reg_balance,
    "scaler_cluster.pkl": scaler_cluster,
    "segmentador_kmeans.pkl": kmeans
}

for filename, model_obj in artifacts.items():
    with open(os.path.join(MODELS_DIR, filename), "wb") as f:
        pickle.dump(model_obj, f)

# Guardar resumen de métricas para documentación e informe
metricas = {
    "nlp_categorizador": {
        "accuracy": round(acc_cat, 4),
        "total_clases": len(clf_categoria.classes_),
        "clases": list(clf_categoria.classes_)
    },
    "regresor_balance": {
        "r2_score": round(r2_bal, 4),
        "mae_pen": round(mae_bal, 2)
    },
    "detector_anomalias": {
        "metodo": "Isolation Forest",
        "contamination": 0.04
    },
    "clustering_perfiles": {
        "k_clusters": 4,
        "silhouette_score": round(sil_score, 4),
        "perfiles": NOMBRES_CLUSTERS
    }
}

with open(os.path.join(MODELS_DIR, "metricas_evaluacion.json"), "w", encoding="utf-8") as f:
    json.dump(metricas, f, indent=4, ensure_ascii=False)

print("[CRISP-DM] Modelos y métricas serializados con éxito en carpeta 'ml_models/'!")
