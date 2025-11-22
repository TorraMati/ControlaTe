"""
Sistema simple de Tips.
"""
import streamlit as st
from typing import Dict, List


class TipsManager:
    """Gestor simple de tips."""
    
    TIPS = {
"💵 TIPS DE AHORRO":[

"“Pagate primero.” — Apartá un % de tus ingresos ni bien los recibís, antes de gastar.",

"“Evitá compras impulsivas.” — Esperá 24 horas antes de hacer una compra no esencial.",

"“Usá sobres digitales.” — Asigná un monto máximo para cada categoría (comida, ocio, transporte).",

"“Analizá tus suscripciones.” — Darse de baja de servicios que ya no usás puede liberar bastante dinero.",
],

"📈 TIPS DE INVERSIÓN":[

"“Tu dinero pierde valor si no lo invertís.” — La inflación erosiona el poder adquisitivo.",

"“Diversificá.” — No pongas todos tus ahorros en una sola inversión.",

"“Empezá con poco.” — Lo importante es el hábito, no el monto inicial.",

"“Aprendé antes de invertir.” — Un error común es invertir en algo que no entendés.",

"“Usá herramientas simples.” — Plazo fijo UVA, fondos comunes, o CEDEARs si querés dar tus primeros pasos.",
],

"🧾 TIPS DE CONTROL Y PLANIFICACIÓN":[

"“Revisá tus gastos semanalmente.” — Pequeñas fugas constantes arruinan el presupuesto.",

"“Definí metas financieras.” — Tener objetivos claros (viaje, ahorro, inversión) te mantiene enfocado.",

"“Automatizá tus pagos.” — Evitás recargos y ganás tranquilidad.",

"“Anotá todo.” — El simple hecho de registrar gastos ya reduce el gasto innecesario.",

"“Celebrá tus avances.” — Cada mes que cumplís tu presupuesto, estás mejorando tu futuro financiero.",
],

"🧠 TIPS PSICOLÓGICOS / HÁBITOS":[

"“Ahorro no es castigo, es libertad.”",

"“Gastar menos no es vivir peor.”",

"“Visualizá lo que querés lograr.”",

"“Pequeños cambios, grandes resultados.”",

"“Ser constante es más importante que ser perfecto.”",
],
}
    
    @staticmethod
    def mostrar_boton_sidebar():
        if 'mostrar_tips' not in st.session_state:
            st.session_state.mostrar_tips = False
        
        if st.sidebar.button("💡 Tips", use_container_width=True):
            mostrar_modal()
    
@st.dialog("💡 Tips", width="large")
def mostrar_modal():
    """Muestra el modal con todos los tips."""
    st.markdown("### Consejos y Tips")
    
    for categoria, tips in TipsManager.TIPS.items():
        st.markdown(f"**{categoria}**")
        for i, tip in enumerate(tips, 1):
            st.markdown(f"{i}. {tip}")
        st.markdown("")
    
    if st.button("✅ Cerrar", use_container_width=True):
        st.rerun()