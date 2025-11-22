"""
Gestión de datos CSV para movimientos financieros.
"""
import pandas as pd
from pathlib import Path
from typing import Optional
from config import COLUMNAS_MOVIMIENTOS
from models import Movimiento


class DataManager:
    """Gestor de datos CSV para movimientos financieros."""
    
    def __init__(self, csv_path: Path):
        """
        Inicializa el gestor de datos.
        
        Args:
            csv_path: Ruta al archivo CSV
        """
        self.csv_path = csv_path
        self._inicializar_csv()
    
    def _inicializar_csv(self) -> None:
        """Crea el archivo CSV si no existe."""
        if not self.csv_path.exists() or self.csv_path.stat().st_size == 0:
            df = pd.DataFrame(columns=COLUMNAS_MOVIMIENTOS)
            df.to_csv(self.csv_path, index=False)
    
    def cargar_movimientos(self) -> pd.DataFrame:
        """
        Carga todos los movimientos del CSV.
        
        Returns:
            DataFrame con los movimientos
        """
        try:
            df = pd.read_csv(self.csv_path)
            if df.empty:
                return pd.DataFrame(columns=COLUMNAS_MOVIMIENTOS)
            return df
        except (pd.errors.EmptyDataError, FileNotFoundError):
            return pd.DataFrame(columns=COLUMNAS_MOVIMIENTOS)
    
    def guardar_movimiento(self, movimiento: Movimiento) -> bool:
        """
        Guarda un nuevo movimiento en el CSV.
        
        Args:
            movimiento: Instancia de Movimiento a guardar
            
        Returns:
            True si se guardó correctamente, False en caso contrario
        """
        try:
            df = self.cargar_movimientos()
            nuevo_registro = pd.DataFrame([movimiento.to_dict()])
            df = pd.concat([df, nuevo_registro], ignore_index=True)
            df.to_csv(self.csv_path, index=False)
            return True
        except Exception as e:
            print(f"Error al guardar movimiento: {e}")
            return False
    
    def eliminar_movimiento(self, indice: int) -> bool:
        """
        Elimina un movimiento por su índice.
        
        Args:
            indice: Índice del movimiento a eliminar
            
        Returns:
            True si se eliminó correctamente, False en caso contrario
        """
        try:
            df = self.cargar_movimientos()
            if 0 <= indice < len(df):
                df = df.drop(indice).reset_index(drop=True)
                df.to_csv(self.csv_path, index=False)
                return True
            return False
        except Exception as e:
            print(f"Error al eliminar movimiento: {e}")
            return False
    
    def actualizar_movimiento(self, indice: int, movimiento: Movimiento) -> bool:
        """
        Actualiza un movimiento existente.
        
        Args:
            indice: Índice del movimiento a actualizar
            movimiento: Nuevo datos del movimiento
            
        Returns:
            True si se actualizó correctamente, False en caso contrario
        """
        try:
            df = self.cargar_movimientos()
            if 0 <= indice < len(df):
                for key, value in movimiento.to_dict().items():
                    df.at[indice, key] = value
                df.to_csv(self.csv_path, index=False)
                return True
            return False
        except Exception as e:
            print(f"Error al actualizar movimiento: {e}")
            return False
    
    def obtener_resumen(self) -> dict:
        """
        Obtiene un resumen de ingresos y gastos.
        
        Returns:
            Diccionario con total_ingresos, total_gastos y balance
        """
        df = self.cargar_movimientos()
        if df.empty:
            return {"total_ingresos": 0, "total_gastos": 0, "balance": 0}
        
        # Convertir Monto a numérico si no lo es
        df['Monto'] = pd.to_numeric(df['Monto'], errors='coerce').fillna(0)
        
        ingresos = df[df['Monto'] > 0]['Monto'].sum()
        gastos = abs(df[df['Monto'] < 0]['Monto'].sum())
        
        return {
            "total_ingresos": ingresos,
            "total_gastos": gastos,
            "balance": ingresos - gastos
        }