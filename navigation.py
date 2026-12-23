import streamlit as st

def menu_navigation_stage1(page_actuelle):
    st.divider()
    st.subheader("Navigation rapide")
    
    # 1. Liens principaux (Accueil et Stage 1)
    col_a, col_b = st.columns(2)
    with col_a:
        st.page_link("accueil.py", label="Retour à l'Accueil", icon="🏠")
    with col_b:
        st.page_link("pages/stage_1/app.py", label="Retour au Stage 1", icon="⬅️")

    # 2. Liens vers les autres Réalisations Professionnelles
    st.write("**Autres réalisations du Stage 1 :**")
    toutes_les_rp = [
        ("rp1", "pages/stage_1/premiere_rp.py", "Vérification et automatisation de la génération de rapports clients"),
        ("rp2", "pages/stage_1/deuxieme_rp.py", "2ème Réalisation Pro"),
        ("rp3", "pages/stage_1/troisieme_rp.py", "3ème Réalisation Pro"),
        ("rp4", "pages/stage_1/quatrieme_rp.py", "4ème Réalisation Pro"),
    ]
    
    # Filtre pour ne garder que les 3 autres RP
    autres_rp = [rp for rp in toutes_les_rp if rp[0] != page_actuelle]
    
    colonnes = st.columns(3)
    for index, (code, chemin, nom) in enumerate(autres_rp):
        with colonnes[index]:
            st.page_link(chemin, label=nom, icon="📄")
