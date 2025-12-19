"""
WagonPrep - Application de révision pour la certification RNCP Data Scientist
"""
import streamlit as st

st.set_page_config(
    page_title="WagonPrep - Révisions Certification",
    page_icon="🚂",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🚂 WagonPrep")
st.subheader("Prépare ta certification RNCP Data Scientist & IA")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📚 Cours")
    st.markdown("""
    Révise les concepts clés par bloc de compétences :
    - BC01 : Data Engineering
    - BC02 : Analyse de données
    - BC03 : Machine Learning
    - BC04 : Gestion de projet IA
    - BC05 : Deep Learning
    """)

with col2:
    st.markdown("### 🎯 Quiz")
    st.markdown("""
    Teste tes connaissances :
    - Par journée de formation
    - Par thématique
    - Par bloc de certification
    - Mode aléatoire
    """)

with col3:
    st.markdown("### 📝 Examen Blanc")
    st.markdown("""
    Simule l'épreuve réelle :
    - QCM théoriques
    - Analyse de code
    - Code à écrire
    - Cas pratiques
    """)

st.markdown("---")

st.info("👈 Utilise le menu latéral pour naviguer entre les sections")

# Footer
st.markdown("---")
st.markdown("*Créé pour le Batch Le Wagon - Certification Janvier 2026*")
