import streamlit as st

st.title("Accueil du Porte Feuille de Compétence Professionnel")
st.caption("À travers ce portfolio, je vous invite à découvrir mon parcours et mes réalisations dans le développement de solutions et d’applications métiers.")
st.write("**À propos de moi :**")
st.write("""
    Étudiant en **BTS SIO (Services Informatiques aux Organisations)**, j’ai réalisé mon stage de première et de deuxième année au sein de **Provectio**, une entreprise basée à Rennes. 
    Ce portfolio rassemble les compétences acquises et les réalisations concrètes menées tout au long de cette expérience professionnelle, principalement dans les domaines
    **du développement web** et de la **cybersécurité**.
""")

st.divider()

st.write("Liens vers les pages des stages et réalisations professionnelles :")

st.page_link("accueil.py", label="Accueil", icon="🏠")
st.page_link("pages/stage_1/app.py", label="Stage 1", icon="1️⃣")
