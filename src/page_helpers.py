"""
Helpers comunes para las páginas.
"""
from typing import Tuple
from pathlib import Path
from csv_manager import CSVManager
from session_manager import SessionManager


def obtener_csv_actual_validado() -> Tuple[str, Path, CSVManager]:
    """
    Obtiene el CSV actual y valida que exista.
    Si no existe, usa el primer disponible o crea uno por defecto.
    
    Returns:
        Tupla (csv_actual, csv_path, csv_manager)
    """
    SessionManager.inicializar()
    csv_manager = CSVManager()
    csvs_disponibles = csv_manager.listar_csvs()
    
    # Validar y corregir si es necesario
    csv_actual = SessionManager.validar_y_corregir_csv_actual(csvs_disponibles)
    csv_path = csv_manager.obtener_ruta_csv(csv_actual)
    
    return csv_actual, csv_path, csv_manager