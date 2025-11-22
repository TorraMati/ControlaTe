"""
Configuraciones centralizadas de la aplicación.
"""
import os
from pathlib import Path

# Rutas
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
IMAGENES_DIR = BASE_DIR / "imagenes"

# NOTA: Ya NO usamos una ruta fija para MOVIMIENTOS_CSV
# Cada página obtiene la ruta del CSV actual desde SessionManager

# Columnas del CSV
COLUMNAS_MOVIMIENTOS = ["Fecha", "Tipo", "Categoría", "Descripción", "Monto"]

# Tipos de movimiento
TIPO_INGRESO = "Ingreso"
TIPO_GASTO = "Gasto"
TIPOS_MOVIMIENTO = [TIPO_INGRESO, TIPO_GASTO]

# Formato de fecha
FORMATO_FECHA = "%d-%m-%Y"

# Mensajes
MENSAJES = {
    "error_campos_vacios": "⚠️ Debes completar la categoría y el monto.",
    "error_monto_invalido": "❌ El monto debe ser un número válido (puede incluir decimales).",
    "exito_guardado": "✅ {tipo} de ${monto:,.2f} agregado correctamente.",
}

# Asegurar que exista el directorio de datos
DATA_DIR.mkdir(exist_ok=True)