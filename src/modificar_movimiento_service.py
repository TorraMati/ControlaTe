"""
Lógica de negocio para modificar y borrar movimientos.
"""
import pandas as pd
from datetime import date
from typing import Tuple, Optional
from pathlib import Path
from data_manager import DataManager
from models import Movimiento
from validators import validar_campos_requeridos, validar_monto


class ModificarMovimientoService:
    """Servicio para modificar y eliminar movimientos financieros."""
    
    def __init__(self, csv_path: Path):
        """
        Inicializa el servicio con un gestor de datos.
        
        Args:
            csv_path: Ruta al archivo CSV a utilizar
        """
        self.data_manager = DataManager(csv_path)
    
    def cargar_movimientos_ordenados(self) -> Optional[pd.DataFrame]:
        """
        Carga los movimientos ordenados por fecha descendente.
        IMPORTANTE: Mantiene el índice original para modificar/borrar correctamente.
        
        Returns:
            DataFrame ordenado o None si no hay datos
        """
        df = self.data_manager.cargar_movimientos()
        
        if df.empty:
            return None
        
        # Guardar índice original antes de ordenar
        df['indice_original'] = df.index
        
        # Convertir fecha a datetime para ordenar
        try:
            df["Fecha"] = pd.to_date(df["Fecha"], format="%d-%m-%Y")
        except Exception:
            pass  # Si falla la conversión, continuar sin ordenar
        
        # Ordenar pero NO resetear el índice
        df = df.sort_values(by="Fecha", ascending=False)
        
        return df
    
    def obtener_movimiento(self, df: pd.DataFrame, indice_visual: int) -> Optional[Tuple[dict, int]]:
        """
        Obtiene un movimiento específico por índice visual.
        
        Args:
            df: DataFrame con los movimientos
            indice_visual: Índice mostrado en la tabla (después de ordenar)
            
        Returns:
            Tupla (diccionario con el movimiento, índice original del CSV) o None
        """
        if 0 <= indice_visual < len(df):
            # Obtener la fila por posición visual
            fila = df.iloc[indice_visual]
            # Retornar el movimiento y su índice original en el CSV
            return fila.to_dict(), int(fila['indice_original'])
        return None
    
    def actualizar_movimiento(
        self,
        indice: int,
        tipo: str,
        categoria: str,
        monto_str: str,
        fecha: date,
        descripcion: str
    ) -> Tuple[bool, str]:
        """
        Actualiza un movimiento existente.
        
        Args:
            indice: Índice del movimiento a actualizar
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
        
        # Crear movimiento actualizado
        movimiento = Movimiento.crear_desde_form(
            fecha=fecha,
            tipo=tipo,
            categoria=categoria,
            descripcion=descripcion,
            monto=monto
        )
        
        # Actualizar en CSV
        if self.data_manager.actualizar_movimiento(indice, movimiento):
            return True, "✅ Movimiento actualizado correctamente."
        else:
            return False, "Error al actualizar el movimiento. Intenta nuevamente."
    
    def eliminar_movimiento(self, indice: int) -> Tuple[bool, str]:
        """
        Elimina un movimiento por índice.
        
        Args:
            indice: Índice del movimiento a eliminar
            
        Returns:
            Tupla (exito, mensaje)
        """
        if self.data_manager.eliminar_movimiento(indice):
            return True, "🗑️ Movimiento eliminado correctamente."
        else:
            return False, "Error al eliminar el movimiento. Intenta nuevamente."