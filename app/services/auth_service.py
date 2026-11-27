"""
Servicio de Autenticación y Gestión de Usuarios (SmartSpend)
Manejo de registro, inicio de sesión y extracción del primer nombre.
"""

from datetime import datetime
import re
from ..database import get_connection, hash_password

def registrar_usuario(nombres: str, apellidos: str, correo: str, edad: int, password: str) -> dict:
    """Registra un nuevo usuario en el sistema"""
    nombres = nombres.strip()
    apellidos = apellidos.strip()
    correo = correo.strip().lower()
    
    # Validaciones básicas
    if len(nombres) < 2:
        raise ValueError("El nombre debe tener al menos 2 caracteres.")
    if len(apellidos) < 2:
        raise ValueError("Los apellidos deben tener al menos 2 caracteres.")
    if edad < 15 or edad > 100:
        raise ValueError("La edad ingresada no es válida para un usuario universitario.")
    if len(password) < 4:
        raise ValueError("La contraseña debe tener al menos 4 caracteres.")
    if not re.match(r"[^@]+@[^@]+\.[^@]+", correo):
        raise ValueError("El correo electrónico no tiene un formato válido.")
        
    conn = get_connection()
    cursor = conn.cursor()
    
    # Verificar si el correo ya existe
    cursor.execute("SELECT id FROM usuarios WHERE correo = ?", (correo,))
    if cursor.fetchone():
        conn.close()
        raise ValueError("Este correo electrónico ya se encuentra registrado.")
        
    pwd_hash = hash_password(password)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute("""
    INSERT INTO usuarios (nombres, apellidos, correo, edad, password_hash, creado_en)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (nombres, apellidos, correo, edad, pwd_hash, now_str))
    
    user_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    primer_nombre = nombres.split()[0].capitalize()
    
    return {
        "id": user_id,
        "nombres": nombres,
        "primer_nombre": primer_nombre,
        "apellidos": apellidos,
        "correo": correo,
        "edad": edad,
        "creado_en": now_str
    }

def autenticar_usuario(correo: str, password: str) -> dict:
    """Autentica un usuario por correo y contraseña"""
    correo = correo.strip().lower()
    pwd_hash = hash_password(password)
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT id, nombres, apellidos, correo, edad, creado_en 
    FROM usuarios 
    WHERE correo = ? AND password_hash = ?
    """, (correo, pwd_hash))
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        return None
        
    user_data = dict(row)
    user_data["primer_nombre"] = user_data["nombres"].split()[0].capitalize()
    return user_data

def obtener_usuario_por_id(user_id: int) -> dict:
    """Obtiene los datos de perfil de un usuario por su ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombres, apellidos, correo, edad, creado_en FROM usuarios WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        return None
        
    user_data = dict(row)
    user_data["primer_nombre"] = user_data["nombres"].split()[0].capitalize()
    return user_data
