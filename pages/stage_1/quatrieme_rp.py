import streamlit as st
from navigation import menu_navigation_stage1
import pandas as pd

st.title("4e Réalisation Professionnelle : ")
st.title("Refonte graphique des rapports clients ProCyberFlash")

st.divider()

st.subheader("Contexte")

st.markdown("""
    Les rapports mensuels **ProCyberFlash** générés depuis le site web interne Octopus et transmis aux clients de Provectio reposaient sur une mise en page ancienne : 
    fond blanc, typographie générique, mise en page sobre sans hiérarchie visuelle forte ni identité graphique marquée. Ces rapports constituent le principal point de 
    contact mensuel entre Provectio et ses clients.

    Le tuteur de stage a exprimé le besoin de faire évoluer le design de ces rapports vers une version plus moderne, plus lisible et mieux alignée avec l’identité visuelle 
    de Provectio — en s’appuyant sur un guide développeur détaillé (palette de couleurs, typographie, composants UI, iconographie, espacements) à intégrer dans le frontend 
    TypeScript.
""")

st.divider()

st.subheader("Description")

st.markdown("""
    La mission consistait à intégrer un design system complet dans le frontend TypeScript du module ProCyberFlash, en suivant les spécifications fournies dans le guide 
    développeur. L’objectif était d’aligner visuellement les rapports sur la maquette cible tout en conservant la structure et les données existantes.

    Les modifications apportées ont couvert l’ensemble des composants du rapport : refonte du header (logo Procyber, logo Provectio, période), mise à jour des cartes 
    KPI (tickets, alertes, postes, serveurs) avec la nouvelle palette violette, stylisation du tableau Périmètre Cybersécurité, mise à jour de la jauge Maturité Cyber 
    avec les couleurs par niveau (Naissant, Consolidé, Avancé, Exemplaire), et adaptation des graphiques d’Activité Cyber (couleurs des barres, axes, grille, badges 
    « Module non souscrit »).

    Le travail s’est appuyé sur des spécifications précises : palette de 10 couleurs, typographie Inter définie par niveau (H1 32px bold, H2 18px semibold…), composants 
    UI standardisés (cartes, boutons, onglets, badges), règles d’iconographie et système d’espacements. La mission a été réalisée en totale autonomie avec des points de 
    suivi réguliers.
""")

st.divider()

st.subheader("Environnement technologique")

st.markdown("TypeScript, HTML/CSS, Design System, VS Code, Git, Octopus (site web interne)")

st.divider()

st.subheader("Moyens")

st.dataframe(
    pd.DataFrame(
        {
            "Charges": ["~12 jours"],
            "Méthode": ["Itérative"],
            "Organisation": ["Autonomie"],
        }
    ),
    hide_index=True,
    use_container_width=True,
)

st.divider()

st.subheader("Activité du référentiel & compétences mises en œuvre")

st.markdown("""
    - B2.2 : Assurer la maintenance corrective ou évolutive d’une solution applicative — évolution du frontend TypeScript de ProCyberFlash pour intégrer un nouveau design 
    system complet
    
    - B2.1 : Concevoir une solution applicative — interprétation et application des spécifications graphiques (palette, typographie, composants UI, espacements) dans le code 
    frontend
    
    - B1.3 : Développer la présence en ligne de l’organisation — refonte de l’interface client (rapport PDF) pour améliorer la lisibilité, l’esthétique et l’image de marque 
    de Provectio
    
    - B1.4 : Travailler en mode projet — organisation autonome de la mission avec points de suivi réguliers auprès du tuteur et respect des spécifications fournies
""")

st.divider()

st.subheader("Production")

st.markdown("""
    **Situation de départ** : Rapports au design daté : fond blanc uni, typographie générique sans hiérarchie visuelle, absence de palette cohérente, pas d’identité 
    graphique Provectio affirmée. Rendu peu professionnel vis-à-vis des clients.

    **Situation finale** : Rapport redesigné : palette violette cohérente, typographie Inter hiérarchisée, cartes KPI modernisées, jauge Maturité Cyber colorée par niveau, 
    graphiques Activité Cyber mis à jour, header avec logos repositionnés. Rendu visuel aligné sur la maquette cible fournie par le tuteur.

    **Bonnes pratiques & normes** : Respect strict du guide développeur fourni (palette de 10 couleurs nommées, typographie par niveau, règles d’espacement en multiples de 4px, 
    iconographie outline 2px). Variables CSS centralisées pour faciliter les évolutions futures. Séparation claire entre la logique de données (Go backend) et la couche de 
    présentation (TypeScript frontend).
""")

st.divider()

st.subheader("Preuves")

st.image("images/stage_1/rapport_valide.png", caption="Ancienne version")

st.divider()

st.image("images/stage_1/ProcyberFlash_V2_newLogo.png", caption="Maquette cible")

col_gauche, col_droite = st.columns(2)

with col_gauche:
    st.image("images/stage_1/New_ProcyberFlash_codes_couleur.png", use_container_width=True)

with col_droite:
    st.image("images/stage_1/ProcyberFlash_New_Finale_codes_couleurs.png", use_container_width=True)

st.caption("Guide développeur")

st.divider()

st.image("images/stage_1/modif_apporté.png", caption="Version finale réalisé")

menu_navigation_stage1("rp4")