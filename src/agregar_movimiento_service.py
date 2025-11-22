"""
Lógica de negocio para agregar movimientos.
"""
from datetime import date
from typing import Tuple
from pathlib import Path
from data_manager import DataManager
from models import Movimiento
from validators import validar_campos_requeridos, validar_monto


class AgregarMovimientoService:
    """Servicio para agregar movimientos financieros."""
    
    def __init__(self, csv_path: Path):
        """
        Inicializa el servicio con un gestor de datos.
        
        Args:
            csv_path: Ruta al archivo CSV a utilizar
        """
        self.data_manager = DataManager(csv_path)
    
    def procesar_nuevo_movimiento(
        self,
        tipo: str,
        categoria: str,
        monto_str: str,
        fecha: date,
        descripcion: str
    ) -> Tuple[bool, str]:
        """
        Procesa y guarda un nuevo movimiento.
        
        Args:
            tipo: Tipo de movimiento (Ingreso/Gasto)
            categoria: Categoría del movimiento
            monto_str: Monto como string
            fecha: Fecha del movimiento
            descripcion: Descripción opcional
            
        Returns:
            Tupla (exito, mensaje)
        """
        # Validar campos requeridos
        valido, mensaje = validar_campos_requeridos(categoria, monto_str)
        if not valido:
            return False, mensaje
        
        # Validar monto
        valido, monto, mensaje = validar_monto(monto_str)
        if not valido:
            return False, mensaje
        
        # Crear movimiento
        movimiento = Movimiento.crear_desde_form(
            fecha=fecha,
            tipo=tipo,
            categoria=categoria,
            descripcion=descripcion,
            monto=monto
        )
        
        # Guardar en CSV
        if self.data_manager.guardar_movimiento(movimiento):
            mensaje_exito = f"✅ {tipo} de ${abs(monto):,.2f} agregado correctamente."
            return True, mensaje_exito
        else:
            return False, "Error al guardar el movimiento. Intenta nuevamente."