"""
Página para agregar nuevos movimientos financieros.
"""
import streamlit as st
import sys
from pathlib import Path

# Agregar src al path
src_path = Path(__file__).parent.parent / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from ui_components import formulario_movimiento, mostrar_mensaje_error
from agregar_movimiento_service import AgregarMovimientoService
from page_helpers import obtener_csv_actual_validado


def main():
    """Función principal de la página."""
    st.title("Agregar Movimiento")
    
    # Obtener CSV actual validado
    csv_actual, csv_path, csv_manager = obtener_csv_actual_validado()
    
    st.markdown(
        f"<p style='text-align:center;color:gray;'>"
        f"Registra tus ingresos y gastos de forma rápida<br>"
        f"📁 Archivo: <strong>{csv_actual}</strong>"
        f"</p>",
        unsafe_allow_html=True
    )
    
    # Inicializar servicio con el CSV actual
    service = AgregarMovimientoService(csv_path)
    
    # Renderizar formulario
    tipo, categoria, monto, fecha, descripcion = formulario_movimiento()
    
    # Procesar envío del formulario
    if tipo is not None:  # El formulario fue enviado
        exito, mensaje = service.procesar_nuevo_movimiento(
            tipo=tipo,
            categoria=categoria,
            monto_str=monto,
            fecha=fecha,
            descripcion=descripcion
        )
        
        if exito:
            st.success(mensaje)
        else:
            mostrar_mensaje_error(mensaje)


if __name__ == "__main__":
    main()