import streamlit as st
from navigation import menu_navigation_stage1
import pandas as pd

st.title("2e Réalisation Professionnelle : ")
st.title("Refactorisation du module ProCyberFlash — restructuration architecturale du backend")

st.divider()

st.subheader("Contexte")

st.markdown(""" 
    Au sein du site web interne **Octopus**, le module **ProCyberFlash** (backend en Go) reposait sur un fichier central CreateReport.go regroupant l’ensemble de la logique de 
    création des rapports clients, soit environ **1 600 lignes de code** dans un seul fichier.

    Cette organisation rendait le code difficile à lire, à maintenir et à faire évoluer : retrouver une fonction précise nécessitait de parcourir l’intégralité du fichier, 
    sans structure logique apparente. Le besoin était de restructurer ce module pour en améliorer la lisibilité, la maintenabilité et la cohérence architecturale, sans altérer 
    le fonctionnement du programme.
""")

st.divider()

st.subheader("Description")

st.markdown("""
    La mission consistait à supprimer le fichier monolithique CreateReport.go et à redistribuer l’ensemble de ses fonctions dans une architecture modulaire, en regroupant 
    chaque fonction dans le fichier et le dossier correspondant à sa responsabilité. Les fonctions cohérentes entre elles ont été rassemblées dans des sous-dossiers 
    thématiques, voire organisées sous forme de classes lorsque cela était pertinent.

    La nouvelle arborescence organise les fonctions par domaine fonctionnel : **cyber_activity** (données d’activité cyber), **cyber_maturity** (maturité cyber), **cybersecurity_scope** 
    (périmètre et abonnements), **supervision** (tickets et incidents WithSecure), **seko**, **vade** et **withsecure** pour les connecteurs spécifiques à chaque solution de sécurité.

    L’ensemble des liens entre fonctions a été revu et corrigé pour garantir que le programme continue de fonctionner correctement après la restructuration. La mission a été 
    menée en totale autonomie sur 1 à 2 semaines.
""")

st.divider()

st.subheader("Environnement technologique")

st.markdown("Go (Golang), Typescript, VS Code, Git, WithSecure, Sophos, Sekoia, Vade")

st.divider()

st.subheader("Moyens")

st.dataframe(
    pd.DataFrame(
        {
            "Charges": ["~7 jours"],
            "Méthode": ["Corrective"],
            "Organisation": ["Autonomie"],
        }
    ),
    hide_index=True,
    use_container_width=True,
)

st.divider()

st.subheader("Activités du référentiel & compétences mises en œuvre")

st.markdown("""
    - B2.2 : Assurer la maintenance corrective ou évolutive d’une solution applicative — restructuration complète du module ProCyberFlash pour en améliorer la lisibilité 
    et la maintenabilité, sans altérer le fonctionnement
    - B2.1 : Concevoir une solution applicative — conception d’une nouvelle architecture modulaire en Go, organisation des fonctions par domaine fonctionnel dans des 
    sous-dossiers cohérents
    - B1.1 : Gérer le patrimoine informatique — analyse et cartographie des fonctions existantes dans CreateReport.go avant redistribution dans la nouvelle arborescence
    - B1.4 : Travailler en mode projet — organisation autonome du refactoring sur 1 à 2 semaines, avec points de suivi auprès du tuteur
""")

st.divider()

st.subheader("Productions")

st.markdown("""
    *Situation de départ** : Un fichier unique CreateReport.go de ~1 600 lignes regroupant toute la logique de génération des rapports, sans organisation thématique ni 
    séparation des responsabilités.

    **Situation finale** : Architecture modulaire avec sous-dossiers thématiques (cyber_activity, supervision, withsecure…). Programme fonctionnel, liens inter-fonctions 
    vérifiés et corrigés.

    **Bonnes pratique & normes** : Respect du principe de responsabilité unique (une fonction = un fichier = un rôle). Nommage des fichiers cohérent avec leur contenu 
    (GetCyberTicketByCompany.go, BuildReport.go…). Organisation en sous-dossiers par domaine fonctionnel, facilitant la navigation sans documentation supplémentaire.
""")

st.divider()

st.subheader("Preuves")

st.image(
    "images/stage_1/avant_refactorisation.png",
    caption="Avant refactorisation",
)

st.image(
    "images/stage_1/apres_refactorisation_1.png"
)

st.image(
    "images/stage_1/apres_refactorisation_2.png",
    caption="Après refactorisation"
)

menu_navigation_stage1("rp2")