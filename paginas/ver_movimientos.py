"""
Página para visualizar y exportar movimientos financieros.
"""
import streamlit as st
import sys
from pathlib import Path

# Agregar src al path
src_path = Path(__file__).parent.parent / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from ui_components import (
    filtros_movimientos,
    mostrar_resumen_financiero
)
from ver_movimientos_service import VerMovimientosService
from page_helpers import obtener_csv_actual_validado


def main():
    """Función principal de la página."""
    st.title("Movimientos Registrados")
    
    # Obtener CSV actual validado
    csv_actual, csv_path, csv_manager = obtener_csv_actual_validado()
    
    st.markdown(
        f"<p style='text-align:center;color:gray;'>"
        f"Consulta tus ingresos y gastos guardados<br>"
        f"📁 Archivo: <strong>{csv_actual}</strong>"
        f"</p>",
        unsafe_allow_html=True
    )
    
    # Inicializar servicio con el CSV actual
    service = VerMovimientosService(csv_path)
    
    # Cargar movimientos
    df = service.cargar_movimientos()
    
    # Verificar si hay datos
    if df is None or df.empty:
        st.info(
            "Aún no hay movimientos registrados. "
            "Agrega uno desde la sección **Agregar movimiento**."
        )
        return
    
    # Renderizar filtros
    tipo, categoria, ordenar = filtros_movimientos(df)
    
    # Aplicar filtros
    df_filtrado = service.aplicar_filtros(df, tipo, categoria, ordenar)
    
    # Mostrar tabla
    st.subheader("📋 Lista de movimientos")
    st.dataframe(
        df_filtrado,
        use_container_width=True,
        hide_index=True
    )
    
    # Calcular y mostrar resumen (siempre sobre datos completos, no filtrados)
    resumen = service.calcular_resumen(df)
    mostrar_resumen_financiero(
        resumen["total_ingresos"],
        resumen["total_gastos"],
        resumen["saldo"]
    )
    
    # Exportar a Excel (datos filtrados) con nombre del archivo actual
    excel_data = service.exportar_a_excel(df_filtrado)
    st.markdown("---")
    st.markdown("### 📥 Descargar movimientos filtrados")
    
    st.download_button(
        label="⬇️ Descargar en Excel",
        data=excel_data,
        file_name=f"{csv_actual}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )


if __name__ == "__main__":
    main()