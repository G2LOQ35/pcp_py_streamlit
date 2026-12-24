import streamlit as st

st.title("Stage de 1ère année - Provectio")

st.divider()

st.markdown("## Contexte du stage")

st.markdown("Durant mon stage au sein de Provectio, ESN rennaise spécialisée dans la cybersécurité et les solutions digitales, j’ai eu l’occasion d’intervenir sur plusieurs " \
            "missions concrètes, à la fois dans le domaine du développement applicatif et de la supervision sécurité.")

st.markdown("J’ai principalement travaillé sur **Octopus**, le site web interne de l’entreprise, et plus particulièrement sur son module **ProCyberFlash** — un outil permettant " \
            "de générer chaque mois des rapports de sécurité personnalisés pour les clients de Provectio.")

st.markdown("Les réalisations professionnelles présentées dans les pages suivantes détaillent les missions que j’ai menées au cours de ce stage, " \
            "les compétences mobilisées, ainsi que les productions réalisées.")

st.divider()
st.subheader("Mes 4 Réalisations Professionnelles (Stage 1)")

# Affichage des 4 liens côte à côte
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.page_link("pages/stage_1/premiere_rp.py", label="Vérification et automatisation", icon="📄")
with col2:
    st.page_link("pages/stage_1/deuxieme_rp.py", label="Refactorisation/restructuration ", icon="📄")
with col3:
    st.page_link("pages/stage_1/troisieme_rp.py", label="Documentation/schéma", icon="📄")
with col4:
    st.page_link("pages/stage_1/quatrieme_rp.py", label="Refonte graphique", icon="📄")

st.divider()
st.page_link("accueil.py", label="Retour à l'Accueil", icon="🏠")
