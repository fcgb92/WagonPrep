"""
Module Progression - Suivi des révisions
"""
import streamlit as st

st.set_page_config(page_title="Progression - WagonPrep", page_icon="📊", layout="wide")

st.title("📊 Ma Progression")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Quiz complétés", "0", "0")
with col2:
    st.metric("Score moyen", "-%", "")
with col3:
    st.metric("Examens blancs", "0", "")
with col4:
    st.metric("Jours avant certif", "20", "-1/jour")

st.markdown("---")

st.markdown("### 📈 Progression par bloc")
st.info("Les graphiques de progression apparaîtront ici.")

st.markdown("### 🎯 Points à retravailler")
st.info("Les thématiques à renforcer seront identifiées automatiquement.")
