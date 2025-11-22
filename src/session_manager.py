"""
Gestor de sesión para Streamlit.
"""
import streamlit as st
from typing import Optional


class SessionManager:
    """Gestor del estado de sesión de Streamlit."""
    
    KEY_CSV_ACTUAL = "csv_actual"
    CSV_DEFAULT = "movimientos_general"
    
    @staticmethod
    def inicializar() -> None:
        """Inicializa las variables de sesión necesarias."""
        if SessionManager.KEY_CSV_ACTUAL not in st.session_state:
            st.session_state[SessionManager.KEY_CSV_ACTUAL] = SessionManager.CSV_DEFAULT
    
    @staticmethod
    def obtener_csv_actual() -> str:
        """
        Obtiene el nombre del CSV actualmente seleccionado.
        
        Returns:
            Nombre del CSV actual
        """
        SessionManager.inicializar()
        return st.session_state[SessionManager.KEY_CSV_ACTUAL]
    
    @staticmethod
    def establecer_csv_actual(nombre: str) -> None:
        """
        Establece el CSV actual.
        
        Args:
            nombre: Nombre del CSV a establecer como actual
        """
        st.session_state[SessionManager.KEY_CSV_ACTUAL] = nombre
    
    @staticmethod
    def validar_y_corregir_csv_actual(csvs_disponibles: list) -> str:
        """
        Valida que el CSV actual exista, si no, selecciona el primero disponible.
        
        Args:
            csvs_disponibles: Lista de CSVs disponibles
            
        Returns:
            Nombre del CSV actual (corregido si era necesario)
        """
        SessionManager.inicializar()
        csv_actual = st.session_state[SessionManager.KEY_CSV_ACTUAL]
        
        # Si no hay CSVs disponibles, retornar default
        if not csvs_disponibles:
            st.session_state[SessionManager.KEY_CSV_ACTUAL] = SessionManager.CSV_DEFAULT
            return SessionManager.CSV_DEFAULT
        
        # Si el CSV actual no existe en la lista, usar el primero disponible
        if csv_actual not in csvs_disponibles:
            st.session_state[SessionManager.KEY_CSV_ACTUAL] = csvs_disponibles[0]
            return csvs_disponibles[0]
        
        return csv_actual
    
    @staticmethod
    def limpiar() -> None:
        """Limpia toda la sesión."""
        for key in list(st.session_state.keys()):
            del st.session_state[key]