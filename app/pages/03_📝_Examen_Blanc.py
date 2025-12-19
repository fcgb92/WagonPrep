"""
Module Examen Blanc - Simulation certification
"""
import streamlit as st

st.set_page_config(page_title="Examen Blanc - WagonPrep", page_icon="📝", layout="wide")

st.title("📝 Examen Blanc")

st.markdown("""
Simule une épreuve complète de certification avec :
- ⏱️ Timer de 1h30 par bloc
- 📊 25 questions par examen
- 📈 Correction détaillée en fin d'épreuve
""")

st.markdown("---")

# Sélection du bloc pour l'examen
bloc_examen = st.selectbox(
    "Choisis le bloc à évaluer",
    [
        "BC01 - Data Engineering",
        "BC02 - Analyse de données",
        "BC03 - Machine Learning",
        "BC04 - Gestion de Projet IA",
        "BC05 - Deep Learning",
        "🎲 Examen complet (tous blocs)"
    ]
)

if st.button("🚀 Lancer l'examen", type="primary"):
    st.warning("⚠️ Les examens blancs seront disponibles une fois le contenu chargé.")

st.markdown("---")

st.markdown("### 📊 Historique des examens")
st.info("Tes scores apparaîtront ici après chaque examen.")
