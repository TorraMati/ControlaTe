import streamlit as st
import sys
from pathlib import Path

# Agregar src al path
src_path = Path(__file__).resolve().parent / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from session_manager import SessionManager
from csv_manager import CSVManager
from tips_manager import TipsManager

# ---------------- CONFIGURACION PAGINAS ----------------

st.set_page_config(
    page_title="ControlaTe - Registro Financiero",
    page_icon="💰",
)

st.logo("imagenes/logo.png")

# Inicializar sesión y validar archivo actual
SessionManager.inicializar()
csv_manager = CSVManager()
csvs_disponibles = csv_manager.listar_csvs()

# Validar que el CSV actual exista, si no, corregirlo
csv_actual = SessionManager.validar_y_corregir_csv_actual(csvs_disponibles)

# Mostrar archivo actual en sidebar
st.sidebar.markdown("### 📁 Archivo actual:")
st.sidebar.info(f"**{csv_actual}**")

TipsManager.mostrar_boton_sidebar()

st.sidebar.markdown("---")

st.sidebar.markdown("Una aplicación sencilla para registrar y gestionar tus finanzas personales.")

# Páginas de movimientos
pagina_agregar = st.Page(
    page="paginas/agregar_movimiento.py",
    title="Agregar movimiento",
    icon=":material/add:",
    default=True,
)
pagina_agregar_modificar_borrar = st.Page(
    page="paginas/modificar_borrar_movimiento.py",
    title="Modificar / Borrar movimiento",
    icon=":material/edit:"
)
pagina_ver_movimientos = st.Page(
    page="paginas/ver_movimientos.py",
    title="Ver movimientos",
    icon=":material/monitoring:"
)

# Página de gestión de archivos
pagina_gestionar_archivos = st.Page(
    page="paginas/gestionar_archivos.py",
    title="Gestionar archivos",
    icon=":material/folder:"
)

pg = st.navigation(
    {    
        "Registro Financiero": [
            pagina_agregar,
            pagina_agregar_modificar_borrar,
            pagina_ver_movimientos
        ],
        "Configuración": [
            pagina_gestionar_archivos
        ]
    }
)

pg.run()
