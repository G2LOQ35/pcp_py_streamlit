import streamlit as st

pg = st.navigation({
    "Navigation": [
        st.Page("accueil.py", title="Accueil", icon="🏠", default=True),
        st.Page("pages/stage_1/app.py", title="Stage 1", icon="1️⃣"),
    ],
    "Réalisations Stage 1": [
        st.Page("pages/stage_1/premiere_rp.py", title="1ère Réalisation Pro", icon="📄"),
        st.Page("pages/stage_1/deuxieme_rp.py", title="2ème Réalisation Pro", icon="📄"),
        st.Page("pages/stage_1/troisieme_rp.py", title="3ème Réalisation Pro", icon="📄"),
        st.Page("pages/stage_1/quatrieme_rp.py", title="4ème Réalisation Pro", icon="📄"),
    ]
})

pg.run()
