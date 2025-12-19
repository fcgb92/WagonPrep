"""
Module Cours - Révision par bloc de compétences
"""
import streamlit as st

st.set_page_config(page_title="Cours - WagonPrep", page_icon="📚", layout="wide")

st.title("📚 Cours par Bloc de Compétences")

# Sélection du bloc
bloc = st.selectbox(
    "Choisis un bloc de compétences",
    [
        "BC01 - Data Engineering (SQL, ETL, RGPD)",
        "BC02 - Analyse de données (Stats, Visualisation)",
        "BC03 - Machine Learning (Algorithmes, Métriques)",
        "BC04 - Gestion de Projet IA (Agile, Éthique)",
        "BC05 - Deep Learning (CNN, NLP)"
    ]
)

st.markdown("---")

# Placeholder - sera rempli avec le contenu réel
st.warning("⚠️ Contenu en cours de chargement... Les fiches de cours seront ajoutées ici.")

# Structure prévue pour afficher le contenu
st.markdown("### 📌 Points clés")
st.markdown("### 🧠 Pense-bête")
st.markdown("### 💻 Code snippets essentiels")
st.markdown("### ⚠️ Pièges à éviter")
