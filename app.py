import streamlit as st

pg = st.navigation({
    "Navigation": [
        st.Page("accueil.py", title="Accueil", icon="🏠", default=True),
        st.Page("pages/stage_1/app.py", title="Stage 1", icon="1️⃣", url_path="stage_1"),
        st.Page("pages/realisation_professionnel/app.py", title="BTS SIO", icon="🛠️", url_path="bts_sio"),
    ],
    "Réalisations Stage 1": [
        st.Page("pages/stage_1/premiere_rp.py", title="Vérification et automatisation", icon="📄"),
        st.Page("pages/stage_1/deuxieme_rp.py", title="Refactorisation/restructuration", icon="📄"),
        st.Page("pages/stage_1/troisieme_rp.py", title="Documentation/schéma", icon="📄"),
        st.Page("pages/stage_1/quatrieme_rp.py", title="Refonte graphique", icon="📄"),
    ],
    "Ateliers Pro (BTS SIO)": [
        st.Page("pages/realisation_professionnel/gitlab_admin.py", title="GitLab Admin", icon="📄"),
        st.Page("pages/realisation_professionnel/generateur_odoo.py", title="Générateur Odoo", icon="📄"),
    ]
})

pg.run()
