"""
Funciones de validación para la aplicación.
"""
from typing import Tuple


def validar_numero(valor: str) -> bool:
    """
    Valida si un valor es un número válido.
    
    Args:
        valor: String a validar
        
    Returns:
        True si es un número válido, False en caso contrario
    """
    try:
        float(valor)
        return True
    except (ValueError, TypeError):
        return False


def validar_monto(monto_str: str) -> Tuple[bool, float, str]:
    """
    Valida y convierte un monto a float.
    
    Args:
        monto_str: String con el monto a validar
        
    Returns:
        Tupla (es_valido, monto_float, mensaje_error)
    """
    if not monto_str or not monto_str.strip():
        return False, 0.0, "El monto no puede estar vacío"
    
    if not validar_numero(monto_str):
        return False, 0.0, "El monto debe ser un número válido"
    
    monto = float(monto_str)
    
    if monto <= 0:
        return False, 0.0, "El monto debe ser mayor a cero"
    
    return True, monto, ""


def validar_campos_requeridos(categoria: str, monto: str) -> Tuple[bool, str]:
    """
    Valida que los campos requeridos estén completos.
    
    Args:
        categoria: Categoría del movimiento
        monto: Monto del movimiento
        
    Returns:
        Tupla (es_valido, mensaje_error)
    """
    if not categoria or not categoria.strip():
        return False, "La categoría es obligatoria"
    
    if not monto or not monto.strip():
        return False, "El monto es obligatorio"
    
    return True, ""