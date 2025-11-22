"""
Lógica de negocio para visualizar y filtrar movimientos.
"""
import pandas as pd
from typing import Optional, Dict
from pathlib import Path
from data_manager import DataManager
from excel_exporter import ExcelExporter


class VerMovimientosService:
    """Servicio para visualizar y exportar movimientos financieros."""
    
    def __init__(self, csv_path: Path):
        """
        Inicializa el servicio.
        
        Args:
            csv_path: Ruta al archivo CSV a utilizar
        """
        self.data_manager = DataManager(csv_path)
        self.excel_exporter = ExcelExporter()
    
    def cargar_movimientos(self) -> Optional[pd.DataFrame]:
        """
        Carga todos los movimientos.
        
        Returns:
            DataFrame con movimientos o None si no hay datos
        """
        df = self.data_manager.cargar_movimientos()
        
        if df.empty:
            return None
        
        return df
    
    def aplicar_filtros(
        self,
        df: pd.DataFrame,
        tipo: str,
        categoria: str,
        ordenar_por: str
    ) -> pd.DataFrame:
        """
        Aplica filtros y ordenamiento al DataFrame.
        
        Args:
            df: DataFrame original
            tipo: Tipo de movimiento a filtrar ("Todos" o específico)
            categoria: Categoría a filtrar ("Todas" o específica)
            ordenar_por: Campo por el cual ordenar
            
        Returns:
            DataFrame filtrado y ordenado
        """
        df_filtrado = df.copy()
        
        # Aplicar filtro de tipo
        if tipo != "Todos":
            df_filtrado = df_filtrado[df_filtrado["Tipo"] == tipo]
        
        # Aplicar filtro de categoría
        if categoria != "Todas":
            df_filtrado = df_filtrado[df_filtrado["Categoría"] == categoria]
        
        # Aplicar ordenamiento
        if ordenar_por == "Monto":
            df_filtrado = df_filtrado.sort_values(by="Monto", ascending=False)
        elif ordenar_por == "Categoría":
            df_filtrado = df_filtrado.sort_values(by="Categoría")
        else:  # Fecha
            df_filtrado = df_filtrado.sort_values(by="Fecha", ascending=False)
        
        return df_filtrado
    
    def calcular_resumen(self, df: pd.DataFrame) -> Dict[str, float]:
        """
        Calcula el resumen financiero.
        
        Args:
            df: DataFrame con los movimientos (usa el completo, no el filtrado)
            
        Returns:
            Diccionario con total_ingresos, total_gastos y saldo
        """
        # Asegurar que Monto sea numérico
        df['Monto'] = pd.to_numeric(df['Monto'], errors='coerce').fillna(0)
        
        total_ingresos = df[df["Monto"] > 0]["Monto"].sum()
        total_gastos = abs(df[df["Monto"] < 0]["Monto"].sum())
        saldo_total = total_ingresos - total_gastos
        
        return {
            "total_ingresos": total_ingresos,
            "total_gastos": total_gastos,
            "saldo": saldo_total
        }
    
    def exportar_a_excel(self, df: pd.DataFrame) -> bytes:
        """
        Exporta movimientos a Excel.
        
        Args:
            df: DataFrame a exportar
            
        Returns:
            Bytes del archivo Excel
        """
        return self.excel_exporter.exportar_a_excel(df)