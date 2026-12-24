import streamlit as st
from navigation import menu_navigation

st.title("Mes Ateliers de Professionnalisation (AP)")

st.caption(
    "Cette page présente les réalisations professionnelles que j’ai menées durant mon BTS SIO, en stage et en atelier de professionnalisation (AP). "
    "Chacune détaille les missions, les compétences mobilisées et les productions réalisées."
)

st.divider()

st.subheader("Présentation")

st.markdown("""
En parallèle de mes stages chez Provectio, ma formation en BTS SIO (Services Informatiques aux Organisations) comprend des ateliers de professionnalisation. 
Ces projets répondent à un besoin décrit dans un contexte d’organisation, seul ou en équipe.

Les réalisations présentées ici détaillent pour chaque AP le besoin, les missions menées, les compétences mobilisées et les productions réalisées.
""")

menu_navigation()

st.divider()

st.subheader("Mes réalisations professionnelles (AP)")

col1, col2 = st.columns(2)

with col1:
    st.page_link("pages/realisation_professionnel/gitlab_admin.py", label="GitLab Admin", icon="📄")
with col2:
    st.page_link("pages/realisation_professionnel/generateur_odoo.py", label="GitLab Admin", icon="📄")
