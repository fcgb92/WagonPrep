"""
Module Quiz - Entraînement interactif
"""
import streamlit as st

st.set_page_config(page_title="Quiz - WagonPrep", page_icon="🎯", layout="wide")

st.title("🎯 Quiz Interactifs")

# Mode de quiz
mode = st.radio(
    "Choisis ton mode de quiz",
    ["Par journée", "Par thématique", "Par bloc certification", "Mode aléatoire"],
    horizontal=True
)

st.markdown("---")

# Placeholder
st.warning("⚠️ Les quiz seront générés à partir du contenu des cours.")

# Exemple de structure de question
with st.expander("Aperçu du format de question"):
    st.markdown("**Question exemple :** Quelle métrique privilégier pour une classification déséquilibrée ?")
    st.radio(
        "Choisis ta réponse :",
        ["Accuracy", "F1-Score", "MSE", "R²"],
        key="demo"
    )
    if st.button("Valider"):
        st.success("✅ Bonne réponse ! Le F1-Score équilibre précision et rappel.")
