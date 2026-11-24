"""
=============================================================================
SmartSpend UPeU - Script de Arranque y Replicabilidad en 1 Clic
Ejecuta: python run.py
=============================================================================
"""

import os
import sys
import subprocess
import uvicorn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def check_and_prepare():
    print("=" * 70)
    print("    INICIALIZANDO SMARTSPEND UPEU - SISTEMA DE MINERÍA DE DATOS")
    print("               Metodología CRISP-DM | FastAPI | ML")
    print("=" * 70)
    
    # 1. Verificar si los modelos existen
    model_path = os.path.join(BASE_DIR, "ml_models", "categorizador_rf.pkl")
    if not os.path.exists(model_path):
        print("\n[!] Modelos no detectados. Ejecutando pipeline CRISP-DM de entrenamiento...")
        train_script = os.path.join(BASE_DIR, "ml_models", "train_models.py")
        res = subprocess.run([sys.executable, train_script], check=True)
        if res.returncode != 0:
            print("[X] Error entrenando los modelos.")
            sys.exit(1)
            
    # 2. Inicializar la base de datos SQLite
    print("\n[*] Verificando base de datos SQLite y datos de prueba...")
    from app.database import init_db
    init_db()
    print("[OK] Base de datos verificada y lista con transacciones de ejemplo.")

def main():
    check_and_prepare()
    print("\n" + "=" * 70)
    print("  🚀 SERVIDOR WEB Y API LISTOS")
    print("  -> Dashboard Web:         http://127.0.0.1:8000")
    print("  -> Documentación Swagger: http://127.0.0.1:8000/docs")
    print("  -> Documentación ReDoc:   http://127.0.0.1:8000/redoc")
    print("=" * 70 + "\n")
    
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

if __name__ == "__main__":
    main()
