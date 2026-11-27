"""
Router de Autenticación y Perfil de Usuario (SmartSpend)
Endpoints para registro, inicio de sesión y consulta de perfil universitario.
"""

from fastapi import APIRouter, HTTPException, Query
from ..models import UserRegister, UserLogin, UserResponse, AuthResponse
from ..services.auth_service import registrar_usuario, autenticar_usuario, obtener_usuario_por_id

router = APIRouter(prefix="/api/auth", tags=["Autenticación"])

@router.post("/register", response_model=AuthResponse, status_code=201, summary="Registrar nuevo usuario")
def register(payload: UserRegister):
    """
    Crea una nueva cuenta de usuario con:
    - Nombres completos
    - Apellidos completos
    - Correo institucional o personal
    - Edad
    - Contraseña segura (hasheada con SHA-256 + salt)
    
    El nuevo usuario inicia con su panel financiero limpio e independiente.
    """
    try:
        usuario = registrar_usuario(
            nombres=payload.nombres,
            apellidos=payload.apellidos,
            correo=payload.correo,
            edad=payload.edad,
            password=payload.password
        )
        return {
            "usuario": usuario,
            "mensaje": f"¡Bienvenido a SmartSpend, {usuario['primer_nombre']}! Tu cuenta ha sido creada exitosamente."
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en el servidor al registrar: {str(e)}")

@router.post("/login", response_model=AuthResponse, summary="Iniciar sesión de usuario")
def login(payload: UserLogin):
    """
    Autentica al usuario mediante correo y contraseña.
    Retorna la información del perfil del estudiante con su primer nombre para la interfaz.
    """
    try:
        usuario = autenticar_usuario(payload.correo, payload.password)
        if not usuario:
            raise HTTPException(status_code=401, detail="Correo o contraseña incorrectos.")
            
        return {
            "usuario": usuario,
            "mensaje": f"Hola de nuevo, {usuario['primer_nombre']}."
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en el servidor al iniciar sesión: {str(e)}")

@router.get("/me", response_model=UserResponse, summary="Obtener perfil de usuario activo")
def get_current_user(usuario_id: int = Query(..., description="ID del usuario")):
    """Retorna los datos del perfil del usuario por su identificador único."""
    usuario = obtener_usuario_por_id(usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
    return usuario
