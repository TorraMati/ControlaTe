"""
Componentes reutilizables de interfaz de usuario.
"""
import streamlit as st
from datetime import date
from typing import Tuple, Optional
from config import TIPOS_MOVIMIENTO


def formulario_movimiento(
    tipo_default: str = "Ingreso",
    categoria_default: str = "",
    monto_default: str = "",
    fecha_default: Optional[date] = None,
    descripcion_default: str = ""
) -> Tuple[Optional[str], Optional[str], Optional[str], Optional[date], Optional[str]]:
    """
    Renderiza el formulario para agregar/editar un movimiento.
    
    Args:
        tipo_default: Tipo por defecto (Ingreso/Gasto)
        categoria_default: Categoría por defecto
        monto_default: Monto por defecto
        fecha_default: Fecha por defecto
        descripcion_default: Descripción por defecto
        
    Returns:
        Tupla (tipo, categoria, monto, fecha, descripcion) o (None, ...) si no se envió
    """
    if fecha_default is None:
        fecha_default = date.today()
    
    with st.form("form_movimiento"):
        col1, col2 = st.columns(2)
        
        with col1:
            tipo = st.selectbox(
                "Tipo",
                TIPOS_MOVIMIENTO,
                index=TIPOS_MOVIMIENTO.index(tipo_default)
            )
            categoria = st.text_input(
                "Categoría",
                value=categoria_default,
                placeholder="Ej: Sueldo, Comida, Transporte..."
            )
            monto = st.text_input(
                "Monto ($)",
                value=monto_default,
                placeholder="Ej: 15000"
            )
        
        with col2:
            fecha = st.date_input("Fecha", value=fecha_default)
            descripcion = st.text_area(
                "Descripción",
                value=descripcion_default,
                placeholder="Opcional"
            )
        
        submitted = st.form_submit_button("💾 Guardar movimiento")
        
        if submitted:
            return tipo, categoria, monto, fecha, descripcion
        
        return None, None, None, None, None


def mostrar_mensaje_exito(tipo: str, monto: float) -> None:
    """
    Muestra un mensaje de éxito al guardar un movimiento.
    
    Args:
        tipo: Tipo de movimiento (Ingreso/Gasto)
        monto: Monto del movimiento
    """
    st.success(f"✅ {tipo} de ${abs(monto):,.2f} agregado correctamente.")


def mostrar_mensaje_error(mensaje: str) -> None:
    """
    Muestra un mensaje de error.
    
    Args:
        mensaje: Mensaje a mostrar
    """
    st.error(f"⚠️ {mensaje}")


def contenedor_con_estilo(contenido_func):
    """
    Envuelve contenido en un contenedor con estilo personalizado.
    
    Args:
        contenido_func: Función que renderiza el contenido
    """
    with st.container():
        st.markdown("<div class='form-card'>", unsafe_allow_html=True)
        contenido_func()
        st.markdown("</div>", unsafe_allow_html=True)


def tabla_movimientos(df) -> None:
    """
    Muestra la tabla de movimientos.
    
    Args:
        df: DataFrame con los movimientos
    """
    st.dataframe(df, use_container_width=True, hide_index=False)


def selector_movimiento(df) -> Optional[int]:
    """
    Muestra selector para elegir un movimiento por índice.
    
    Args:
        df: DataFrame con los movimientos
        
    Returns:
        Índice seleccionado o None si no hay movimientos
    """
    if df.empty:
        return None
    
    st.markdown("---")
    st.subheader("🔍 Seleccionar movimiento")
    
    idx = st.number_input(
        "Índice del movimiento (ver en la tabla arriba)",
        min_value=0,
        max_value=len(df) - 1,
        step=1,
        key="selector_indice"
    )
    
    return idx


def formulario_editar_movimiento(movimiento: dict) -> Tuple[Optional[str], Optional[str], Optional[str], Optional[date], Optional[str], Optional[bool], Optional[bool]]:
    """
    Renderiza el formulario para editar un movimiento existente.
    
    Args:
        movimiento: Diccionario con los datos del movimiento
        
    Returns:
        Tupla (tipo, categoria, monto, fecha, descripcion, guardar, borrar)
    """
    import pandas as pd
    
    st.info(
        f"📅 Movimiento seleccionado: {movimiento['Fecha']} - "
        f"{movimiento['Categoría']} (${movimiento['Monto']})"
    )
    
    with st.form("form_modificar_borrar"):
        col1, col2 = st.columns(2)
        
        with col1:
            tipo = st.selectbox(
                "Tipo",
                TIPOS_MOVIMIENTO,
                index=0 if movimiento["Tipo"] == "Ingreso" else 1
            )
            categoria = st.text_input(
                "Categoría",
                value=movimiento["Categoría"]
            )
            monto = st.number_input(
                "Monto ($)",
                value=float(abs(movimiento["Monto"])),
                step=100.0
            )
        
        with col2:
            descripcion = st.text_area(
                "Descripción",
                value=str(movimiento.get("Descripción", ""))
            )
            # Convertir fecha a datetime si es string
            fecha_val = movimiento["Fecha"]
            if isinstance(fecha_val, str):
                fecha_val = pd.to_datetime(fecha_val, format="%d-%m-%Y").date()
            
            fecha = st.date_input("Fecha", value=fecha_val)
        
        col_guardar, col_borrar = st.columns(2)
        with col_guardar:
            guardar = st.form_submit_button("💾 Guardar cambios")
        with col_borrar:
            borrar = st.form_submit_button("🗑️ Borrar movimiento", type="secondary")
        
        if guardar or borrar:
            return tipo, categoria, str(monto), fecha, descripcion, guardar, borrar
        
        return None, None, None, None, None, None, None


def filtros_movimientos(df) -> Tuple[str, str, str]:
    """
    Renderiza los filtros para movimientos.
    
    Args:
        df: DataFrame con los movimientos
        
    Returns:
        Tupla (tipo_seleccionado, categoria_seleccionada, ordenar_por)
    """
    st.subheader("🔎 Filtrar movimientos")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        tipo = st.selectbox(
            "Tipo",
            ["Todos"] + sorted(df["Tipo"].unique().tolist())
        )
    
    with col2:
        categoria = st.selectbox(
            "Categoría",
            ["Todas"] + sorted(df["Categoría"].unique().tolist())
        )
    
    with col3:
        ordenar = st.selectbox(
            "Ordenar por",
            ["Fecha", "Monto", "Categoría"]
        )
    
    return tipo, categoria, ordenar


def mostrar_resumen_financiero(total_ingresos: float, total_gastos: float, saldo: float) -> None:
    """
    Muestra el resumen financiero con métricas.
    
    Args:
        total_ingresos: Total de ingresos
        total_gastos: Total de gastos (positivo)
        saldo: Saldo final
    """
    st.markdown("---")
    st.subheader("💰 Resumen general")
    col1, col2, col3 = st.columns(3)
    
    col1.metric("Ingresos totales", f"${total_ingresos:,.2f}")
    col2.metric("Gastos totales", f"${total_gastos:,.2f}")
    col3.metric(
        "Saldo final",
        f"${saldo:,.2f}",
        delta_color="off" if saldo >= 0 else "inverse"
    )


def boton_descargar_excel(excel_data: bytes) -> None:
    """
    Renderiza el botón de descarga de Excel.
    
    Args:
        excel_data: Bytes del archivo Excel
    """
    st.markdown("---")
    st.markdown("### 📥 Descargar movimientos filtrados")
    
    st.download_button(
        label="⬇️ Descargar en Excel",
        data=excel_data,
        file_name="movimientos.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )