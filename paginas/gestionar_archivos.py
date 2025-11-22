"""
Página para gestionar archivos CSV.
"""
import streamlit as st
import sys
from pathlib import Path

# Agregar src al path
src_path = Path(__file__).parent.parent / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from csv_manager import CSVManager
from session_manager import SessionManager
from data_manager import DataManager


def main():
    """Función principal de la página."""
    st.title("📂 Gestionar Archivos")
    st.markdown(
        "<p style='text-align:center;color:gray;'>"
        "Crea, elimina y administra tus archivos de movimientos"
        "</p>",
        unsafe_allow_html=True
    )
    
    # Inicializar managers
    csv_manager = CSVManager()
    SessionManager.inicializar()
    
    # Obtener lista de CSVs y validar archivo actual
    csvs = csv_manager.listar_csvs()
    csv_actual = SessionManager.validar_y_corregir_csv_actual(csvs)
    
    st.markdown("---")
    
    # ========== SECCIÓN: CREAR NUEVO ARCHIVO ==========
    st.subheader("➕ Crear nuevo archivo")
    
    with st.form("form_crear_csv"):
        nuevo_nombre = st.text_input(
            "Nombre del archivo",
            placeholder="Ej: negocio, personal, gastos_hogar...",
            help="Solo letras, números, guiones y guiones bajos"
        )
        
        col1, col2 = st.columns([1, 3])
        with col1:
            crear = st.form_submit_button("➕ Crear", use_container_width=True)
        
        if crear:
            if not nuevo_nombre or not nuevo_nombre.strip():
                st.error("❌ El nombre no puede estar vacío")
            elif csv_manager.existe_csv(csv_manager._limpiar_nombre(nuevo_nombre)):
                st.error("❌ Ya existe un archivo con ese nombre")
            else:
                if csv_manager.crear_csv(nuevo_nombre):
                    nombre_limpio = csv_manager._limpiar_nombre(nuevo_nombre)
                    st.success(f"✅ Archivo **{nombre_limpio}** creado correctamente")
                    st.rerun()
                else:
                    st.error("❌ Error al crear el archivo")
    
    st.markdown("---")
    
    # ========== SECCIÓN: LISTA DE ARCHIVOS ==========
    st.subheader("📋 Archivos existentes")
    
    if len(csvs) == 0:
        st.warning("No hay archivos disponibles")
        return
    
    for csv_nombre in csvs:
        with st.expander(f"📄 **{csv_nombre}**" + (" ✅ (Actual)" if csv_nombre == csv_actual else "")):
            info = csv_manager.obtener_info_csv(csv_nombre)
            
            if info:
                # Mostrar información - Pasar csv_path al DataManager
                csv_path_item = csv_manager.obtener_ruta_csv(csv_nombre)
                dm = DataManager(csv_path_item)
                df = dm.cargar_movimientos()
                resumen = dm.obtener_resumen()
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Movimientos", len(df))
                col2.metric("Ingresos", f"${resumen['total_ingresos']:,.2f}")
                col3.metric("Gastos", f"${resumen['total_gastos']:,.2f}")
                
                st.markdown("---")
                
                # Acciones
                col_a, col_b, col_c = st.columns(3)
                
                with col_a:
                    if st.button("🔄 Usar este archivo", key=f"usar_{csv_nombre}", use_container_width=True):
                        SessionManager.establecer_csv_actual(csv_nombre)
                        st.success(f"✅ Archivo cambiado a: **{csv_nombre}**")
                        # Limpiar cache y forzar rerun
                        st.cache_data.clear()
                        st.rerun()
                
                with col_b:
                    # Botón de descarga
                    if info['existe_fisicamente'] and len(df) > 0:
                        csv_data = df.to_csv(index=False).encode('utf-8')
                        st.download_button(
                            label="📥 Descargar CSV",
                            data=csv_data,
                            file_name=f"{csv_nombre}.csv",
                            mime="text/csv",
                            key=f"download_{csv_nombre}",
                            use_container_width=True
                        )
                    else:
                        st.button("📥 Descargar CSV", disabled=True, key=f"download_disabled_{csv_nombre}", use_container_width=True)
                
                with col_c:
                    # Solo permitir eliminar si no es el actual y hay más de 1 archivo
                    puede_eliminar = csv_nombre != csv_actual and len(csvs) > 1
                    
                    if puede_eliminar:
                        if st.button("🗑️ Eliminar", key=f"eliminar_{csv_nombre}", type="secondary", use_container_width=True):
                            if csv_manager.eliminar_csv(csv_nombre):
                                st.success(f"Archivo **{csv_nombre}** eliminado")
                                # Revalidar el CSV actual después de eliminar
                                csvs_actualizados = csv_manager.listar_csvs()
                                SessionManager.validar_y_corregir_csv_actual(csvs_actualizados)
                                st.rerun()
                            else:
                                st.error("Error al eliminar el archivo")
                    else:
                        tooltip = "No puedes eliminar el archivo actual" if csv_nombre == csv_actual else "Debe haber al menos un archivo"
                        st.button("🗑️ Eliminar", disabled=True, key=f"eliminar_disabled_{csv_nombre}", help=tooltip, use_container_width=True)


if __name__ == "__main__":
    main()