import streamlit as st
import pandas as pd
from navigation import menu_navigation_stage1

st.title("1ère Réalisation Professionnelle : ")
st.title("Vérification et automatisation de la génération de rapports clients")

st.divider()

st.subheader("Contexte")
st.markdown("""
    Provectio est une entreprise de services numériques (ESN) basée à Rennes, spécialisée dans la cybersécurité et la supervision informatique.
    Chaque mois, l’entreprise envoie à ses clients des rapports détaillant l’état de leur protection, les services actifs, le nombre de tickets et d’alertes
    détectés, ainsi que les vulnérabilités identifiées au cours des six derniers mois. Ces rapports sont générés via **ProCyberFlash**, une rubrique du site web
    interne **Octopus**, qui s’appuie sur plusieurs API tierces pour remonter les données clients.

    Le besoin à l’origine de cette réalisation était double : d’une part, s’assurer que les données remontées par ces API étaient correctes et cohérentes avant
    leur intégration dans les rapports ; d’autre part, optimiser un processus de génération particulièrement long et répétitif — Provectio comptant environ **80
    clients**, chaque rapport devant être généré individuellement.
    """)

st.divider()

st.subheader("Description")

st.markdown("""
    La mission s’est articulée en deux volets distincts, menés en autonomie avec des points de suivi réguliers auprès du tuteur de stage.
    
    **1 — Vérification et correction des données API** : la vérification des données se faisait manuellement en croisant les informations remontées par Octopus avec celles 
    présentes sur des plateformes tierces — **Sophos Central, WithSecure et Salesforce** — afin d’identifier les incohérences. Cette phase a également conduit à la correction de 
    bugs dans le backend Go, notamment un bug affectant la mise à jour des IDs de sécurité clients (WithSecure ID, Vade ID, Sekoia ID) : la logique initiale ne permettait pas 
    de supprimer un ID incorrect en envoyant une valeur vide, ce qui rendait impossible la correction de certaines données client. Le correctif a simplifié la condition pour 
    traiter les cas nil et chaîne vide de façon unifiée.

    **2 — Automatisation de la génération des rapports** : développement d’un script JavaScript exécutable directement dans la console navigateur (F12), permettant de parcourir 
    automatiquement l’ensemble des clients, de générer leur rapport mensuel, de télécharger le PDF correspondant et de passer au suivant sans intervention manuelle. Le script 
    gère les cas particuliers (rapport déjà généré, timeout, retry automatique) et produit un bilan final en console listant les téléchargements réussis et les échecs.
""")

st.divider()

st.subheader("Environnement technologique")

st.markdown("""
    **Développement** : Go (Golang); TypeScript; JavaScript (DOM API); API REST; Node.js; Console navigateur (F12)

    **Plateformes de vérification** : Sophos Central, WithSecure, Salesforce
""")

st.divider()

st.subheader("Moyens")

st.dataframe(
    pd.DataFrame(
        {
            "Charges": ["~12 jours"],
            "Méthode": ["Analytique"],
            "Organisation": ["Autonomie"],
        }
    ),
    hide_index=True,
    use_container_width=True,
)

st.divider()

st.subheader("Activité du référentiel & compétences mises en oeuvre")

st.markdown("""
    - B2.2 :Assurer la maintenance corrective ou évolutive d’une solution applicative — identification et correction de bugs dans le backend Go, notamment sur la logique de 
    mise à jour des IDs de sécurité clients
    - B2.1 :Concevoir une solution applicative — développement d’un script JS d’automatisation parcourant ~80 clients, gérant la génération, le téléchargement PDF et les cas 
    d’erreur
    - B3.5 :Assurer la cybersécurité d’une solution applicative et de son développement — fiabilisation des données sensibles clients via recoupement avec Sophos Central, 
    WithSecure et Salesforce
    - B1.4 :Travailler en mode projet — organisation autonome de la mission avec points de suivi réguliers auprès du tuteur de stage
""")

st.divider()

st.markdown("""
    **Situation de départ** : Les données API n’étaient pas vérifiées avant intégration dans les rapports. La génération des ~80 rapports mensuels s’effectuait entièrement 
    à la main, client par client. Des bugs dans le backend Go empêchaient la correction de certains IDs de sécurité clients (WithSecure, Vade, Sekoia).

    **Situation finale** : Données vérifiées et corrigées via Sophos Central, WithSecure et Salesforce. Bugs Go corrigés. Script JS livré : génération et téléchargement 
    automatiques des 80 rapports PDF sans intervention manuelle, avec bilan final en console.

    **Bonnes pratique & normes** : Code JS structuré en fonctions séparées, commenté et documenté en en-tête. Gestion des cas limites : timeout avec retry automatique, 
    états « Généré » / « Envoyé » / « Aucun rapport » traités distinctement. Exposition d’une fonction stopAutoRaport() pour arrêt propre. Correction Go suivant le 
    principe de simplicité : fusion des conditions nil et chaîne vide en une seule vérification.
""")

st.divider()

st.subheader("Preuves")

st.image(
    "images/stage_1/Resolution_ID.png",
    caption="Résolution du bug des ID",
)

st.image(
    "images/stage_1/rapport_valide.png",
    caption="Exemple d’un rapport valide",
)

st.image(
    "images/stage_1/rapport_non_valide.png",
    caption="Exemple de bugs trouvés sur des rapports",
)

menu_navigation_stage1("rp1")
