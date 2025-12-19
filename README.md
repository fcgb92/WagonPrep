# 🚂 WagonPrep

Application de révision pour la certification RNCP Data Scientist & IA (Le Wagon).

## 🎯 Objectif

Préparer efficacement la certification du 8 janvier 2026 avec :
- **Cours** : Fiches de révision par bloc de compétences
- **Quiz** : Entraînement interactif (QCM, code, analyse)
- **Examen Blanc** : Simulation des épreuves réelles

## 🚀 Installation

```bash
pip install -r requirements.txt
```

## ▶️ Lancer l'application

```bash
cd app
streamlit run app.py
```

## 📁 Structure

```
WagonPrep/
├── app/
│   ├── app.py              # Page d'accueil
│   ├── pages/              # Modules Streamlit
│   ├── components/         # Composants réutilisables
│   └── utils/              # Utilitaires
├── data/
│   ├── cours/              # PDFs et contenus structurés
│   ├── quiz/               # Banques de questions
│   ├── examen/             # Examens blancs
│   └── flashcards/         # Flashcards du bootcamp
├── assets/                 # Images, schémas
└── examples/               # HTMLs d'exemple Claude
```

## 📚 Blocs de Compétences

- **BC01** : Data Engineering (SQL, ETL, RGPD)
- **BC02** : Analyse de données (Stats, Visualisation)
- **BC03** : Machine Learning (Algorithmes, Métriques)
- **BC04** : Gestion de Projet IA (Agile, Éthique)
- **BC05** : Deep Learning (CNN, NLP)

---

*Créé pour le Batch Le Wagon - Décembre 2024*
