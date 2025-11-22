"""
Página para modificar y borrar movimientos financieros.
"""
import streamlit as st
import sys
from pathlib import Path

# Agregar src al path
src_path = Path(__file__).parent.parent / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from ui_components import (
    selector_movimiento,
    formulario_editar_movimiento,
    mostrar_mensaje_error
)
from modificar_movimiento_service import ModificarMovimientoService
from page_helpers import obtener_csv_actual_validado


def main():
    """Función principal de la página."""
    st.title("Modificar / Borrar Movimiento")
    
    # Obtener CSV actual validado
    csv_actual, csv_path, csv_manager = obtener_csv_actual_validado()
    
    st.markdown(
        f"<p style='text-align:center;color:gray;'>"
        f"Editá o eliminá tus movimientos registrados<br>"
        f"📁 Archivo: <strong>{csv_actual}</strong>"
        f"</p>",
        unsafe_allow_html=True
    )
    
    # Inicializar servicio con el CSV actual
    service = ModificarMovimientoService(csv_path)
    
    # Cargar movimientos
    df = service.cargar_movimientos_ordenados()
    
    # Verificar si hay datos
    if df is None or df.empty:
        st.warning("⚠️ Aún no hay movimientos registrados.")
        return
    
    # Crear copia visible sin la columna indice_original
    df_visible = df.drop(columns=['indice_original']).reset_index(drop=True)
    
    # Mostrar tabla de movimientos (sin indice_original)
    st.dataframe(df_visible, use_container_width=True, hide_index=False)
    
    # Selector de movimiento
    idx_visual = selector_movimiento(df_visible)
    
    if idx_visual is None:
        return
    
    # Obtener movimiento seleccionado y su índice original
    resultado = service.obtener_movimiento(df, idx_visual)
    
    if resultado is None:
        st.error("❌ Movimiento no encontrado.")
        return
    
    movimiento, indice_original = resultado
    
    # Formulario de edición/borrado
    form_resultado = formulario_editar_movimiento(movimiento)
    tipo, categoria, monto, fecha, descripcion, guardar, borrar = form_resultado
    
    # Procesar guardado
    if guardar:
        exito, mensaje = service.actualizar_movimiento(
            indice=indice_original,
            tipo=tipo,
            categoria=categoria,
            monto_str=monto,
            fecha=fecha,
            descripcion=descripcion
        )
        
        if exito:
            st.success(mensaje)
            st.rerun()
        else:
            mostrar_mensaje_error(mensaje)
    
    # Procesar borrado
    elif borrar:
        exito, mensaje = service.eliminar_movimiento(indice_original)
        
        if exito:
            st.warning(mensaje)
            st.rerun()
        else:
            mostrar_mensaje_error(mensaje)


if __name__ == "__main__":
    main()