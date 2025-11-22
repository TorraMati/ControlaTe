"""
Modelos de datos para la aplicación.
"""
from dataclasses import dataclass
from datetime import date
from typing import Optional
from config import FORMATO_FECHA, TIPO_GASTO


@dataclass
class Movimiento:
    """Representa un movimiento financiero (ingreso o gasto)."""
    
    fecha: date
    tipo: str
    categoria: str
    descripcion: str
    monto: float
    
    def to_dict(self) -> dict:
        """
        Convierte el movimiento a diccionario para guardar en CSV.
        
        Returns:
            Diccionario con los datos del movimiento
        """
        return {
            "Fecha": self.fecha.strftime(FORMATO_FECHA),
            "Tipo": self.tipo,
            "Categoría": self.categoria,
            "Descripción": self.descripcion,
            "Monto": self.monto_formateado()
        }
    
    def monto_formateado(self) -> float:
        """
        Retorna el monto con el signo correcto (negativo para gastos).
        
        Returns:
            Monto con signo
        """
        if self.tipo == TIPO_GASTO:
            return -abs(self.monto)
        return abs(self.monto)
    
    @classmethod
    def crear_desde_form(cls, fecha: date, tipo: str, categoria: str, 
                        descripcion: str, monto: float) -> 'Movimiento':
        """
        Crea un Movimiento desde datos del formulario.
        
        Args:
            fecha: Fecha del movimiento
            tipo: Tipo de movimiento (Ingreso/Gasto)
            categoria: Categoría del movimiento
            descripcion: Descripción opcional
            monto: Monto del movimiento (siempre positivo)
            
        Returns:
            Nueva instancia de Movimiento
        """
        return cls(
            fecha=fecha,
            tipo=tipo,
            categoria=categoria.strip(),
            descripcion=descripcion.strip(),
            monto=abs(monto)
        )