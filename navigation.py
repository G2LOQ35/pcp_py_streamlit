import streamlit as st

def menu_navigation_stage1(page_actuelle):
    st.divider()
    st.subheader("Navigation rapide")
    
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.page_link("accueil.py", label="Retour à l'Accueil", icon="🏠")
    with col_b:
        st.page_link("pages/stage_1/app.py", label="Retour au Stage 1", icon="⬅️")
    with col_c:
        st.page_link("pages/realisation_professionnel/app.py", label="BTS SIO", icon="🛠️")

    st.write("**Autres réalisations du Stage 1 :**")
    toutes_les_rp = [
        ("rp1", "pages/stage_1/premiere_rp.py", "Vérification et automatisation"),
        ("rp2", "pages/stage_1/deuxieme_rp.py", "Refactorisation/restructuration"),
        ("rp3", "pages/stage_1/troisieme_rp.py", "Documentation/schéma"),
        ("rp4", "pages/stage_1/quatrieme_rp.py", "Refonte graphique"),
    ]
    
    autres_rp = [rp for rp in toutes_les_rp if rp[0] != page_actuelle]
    
    colonnes = st.columns(3)
    for index, (code, chemin, nom) in enumerate(autres_rp):
        with colonnes[index]:
            st.page_link(chemin, label=nom, icon="📄")


def menu_navigation_ap(page_actuelle):
    st.divider()
    st.subheader("Navigation rapide")
    
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.page_link("accueil.py", label="Retour à l'Accueil", icon="🏠")
    with col_b:
        st.page_link("pages/realisation_professionnel/app.py", label="Retour aux AP (BTS SIO)", icon="⬅️")
    with col_c:
        st.page_link("pages/stage_1/app.py", label="Stage 1", icon="1️⃣")

    toutes_les_rp = [
        ("ap1", "pages/realisation_professionnel/gitlab_admin.py", "GitLab Admin"),
    ]
    
    autres_rp = [rp for rp in toutes_les_rp if rp[0] != page_actuelle]
    
    if autres_rp:
        st.write("**Autres Ateliers de Professionnalisation :**")
        colonnes = st.columns(len(autres_rp))
        for index, (code, chemin, nom) in enumerate(autres_rp):
            with colonnes[index]:
                st.page_link(chemin, label=nom, icon="📄")
