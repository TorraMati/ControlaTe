"""
Exportador de datos a formato Excel con estilos.
"""
import pandas as pd
from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from typing import Dict


class ExcelExporter:
    """Clase para exportar movimientos a Excel con formato."""
    
    # Constantes de estilo
    COLOR_HEADER_BG = "4A90E2"
    COLOR_HEADER_TEXT = "FFFFFF"
    COLOR_INGRESO_BG = "C6EFCE"
    COLOR_INGRESO_TEXT = "006100"
    COLOR_GASTO_BG = "F8D7DA"
    COLOR_GASTO_TEXT = "9C0006"
    COLOR_RESUMEN_INGRESO = "006100"
    COLOR_RESUMEN_GASTO = "9C0006"
    COLOR_RESUMEN_SALDO = "1F4E78"
    
    def __init__(self):
        """Inicializa el exportador."""
        self.border = Border(
            left=Side(style="thin", color="CCCCCC"),
            right=Side(style="thin", color="CCCCCC"),
            top=Side(style="thin", color="CCCCCC"),
            bottom=Side(style="thin", color="CCCCCC"),
        )
    
    def _aplicar_estilo_encabezado(self, ws) -> None:
        """
        Aplica estilo a los encabezados.
        
        Args:
            ws: Worksheet de openpyxl
        """
        header_font = Font(bold=True, color=self.COLOR_HEADER_TEXT)
        header_fill = PatternFill(
            start_color=self.COLOR_HEADER_BG,
            end_color=self.COLOR_HEADER_BG,
            fill_type="solid"
        )
        
        for cell in ws[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center")
            cell.border = self.border
    
    def _aplicar_estilo_fila(self, ws, row_num: int, monto: float) -> None:
        """
        Aplica estilo a una fila según el monto.
        
        Args:
            ws: Worksheet de openpyxl
            row_num: Número de fila
            monto: Monto del movimiento
        """
        # Determinar colores según si es ingreso o gasto
        if monto > 0:
            color_fondo = self.COLOR_INGRESO_BG
            color_texto = self.COLOR_INGRESO_TEXT
        else:
            color_fondo = self.COLOR_GASTO_BG
            color_texto = self.COLOR_GASTO_TEXT
        
        fill = PatternFill(
            start_color=color_fondo,
            end_color=color_fondo,
            fill_type="solid"
        )
        
        for cell in ws[row_num]:
            cell.border = self.border
            # Aplicar color solo a la columna de Monto (columna E)
            if cell.column_letter == "E":
                cell.fill = fill
                cell.font = Font(color=color_texto)
    
    def _ajustar_ancho_columnas(self, ws) -> None:
        """
        Ajusta el ancho de las columnas automáticamente.
        
        Args:
            ws: Worksheet de openpyxl
        """
        for column_cells in ws.columns:
            max_length = max(
                len(str(cell.value)) if cell.value else 0
                for cell in column_cells
            )
            ws.column_dimensions[column_cells[0].column_letter].width = max_length + 3
    
    def _agregar_resumen(self, ws, df: pd.DataFrame) -> None:
        """
        Agrega resumen financiero al final del Excel.
        
        Args:
            ws: Worksheet de openpyxl
            df: DataFrame con los movimientos
        """
        # Calcular totales
        total_ingresos = df[df["Monto"] > 0]["Monto"].sum()
        total_gastos = abs(df[df["Monto"] < 0]["Monto"].sum())
        saldo_total = total_ingresos - total_gastos
        
        # Agregar filas de resumen
        ws.append([])
        ws.append(["", "", "", "💰 Total Ingresos", total_ingresos])
        ws.append(["", "", "", "💸 Total Gastos", -total_gastos])
        ws.append(["", "", "", "📊 Saldo Final", saldo_total])
        
        # Aplicar estilo al resumen
        for i, color in enumerate([
            self.COLOR_RESUMEN_INGRESO,
            self.COLOR_RESUMEN_GASTO,
            self.COLOR_RESUMEN_SALDO
        ]):
            row = ws.max_row - 2 + i
            label_cell = ws.cell(row=row, column=4)
            value_cell = ws.cell(row=row, column=5)
            
            label_cell.font = Font(bold=True)
            value_cell.font = Font(bold=True, color=color)
            label_cell.alignment = Alignment(horizontal="right")
            value_cell.alignment = Alignment(horizontal="right")
    
    def exportar_a_excel(self, df: pd.DataFrame) -> bytes:
        """
        Convierte DataFrame a Excel con formato.
        
        Args:
            df: DataFrame con los movimientos a exportar
            
        Returns:
            Bytes del archivo Excel
        """
        output = BytesIO()
        wb = Workbook()
        ws = wb.active
        ws.title = "Movimientos"
        
        # Agregar encabezados
        headers = list(df.columns)
        ws.append(headers)
        self._aplicar_estilo_encabezado(ws)
        
        # Agregar filas de datos con estilo
        for _, row in df.iterrows():
            ws.append(row.tolist())
            self._aplicar_estilo_fila(ws, ws.max_row, row["Monto"])
        
        # Ajustar ancho de columnas
        self._ajustar_ancho_columnas(ws)
        
        # Agregar resumen
        self._agregar_resumen(ws, df)
        
        # Guardar en memoria
        wb.save(output)
        return output.getvalue()