import streamlit as st
from navigation import menu_navigation_ap
import pandas as pd

st.title("Réalisation Professionnelle : application web gitlab-admin, administration par lots d’une plateforme GitLab")

st.caption("Atelier de professionnalisation – BTS SIO SLAM – 2026")

st.divider()

st.subheader("Contexte")

st.markdown("""
    La section STS SIO du lycée VHB utilise une plateforme GitLab pour héberger les projets des étudiants. Certaines opérations d’administration, en particulier en fin 
    d’année scolaire, portent sur de nombreux projets ou utilisateurs. Or l’application web GitLab ne propose que des opérations unitaires, ce qui les rend très fastidieuses.
    
    Le besoin était donc de développer une application web spécifique, **gitlab-admin**, réservée aux administrateurs. Elle s’appuie sur l’API REST de GitLab pour sélectionner 
    rapidement des ressources et leur appliquer une même action.
""")

st.divider()

st.subheader("Description")

st.markdown("""
    Le projet a été mené en équipe, à partir d’un cahier des charges et d’un dépôt modèle. Il est découpé en trois lots (milestones) : étude de l’expression des besoins, 
    réalisation et test des exigences fonctionnelles, puis intégration et bilan. Chaque ticket (issue) donne lieu à un compte-rendu, et à une Merge Request lorsqu’il 
    produit du code.
    
    **1 – Étude des besoins** : création du projet de groupe par fork du projet modèle, lecture et reformulation du cahier des charges, puis élaboration de maquettes pour une 
    interface homogène. L’application comporte trois pages distinctes : Projets, Utilisateurs et Groupes.
    
    **2 – Environnement de test** : chaque membre a installé son propre serveur GitLab CE 18.4.1 sur une machine virtuelle Ubuntu Server 24.04 (VMware vSphere), avec une 
    adresse IP statique, puis a restauré un jeu d’essai (10 utilisateurs, 3 groupes et leurs projets).
    
    **3 – Étude de l’API** : les ressources ont été réparties entre les membres. J’ai pris en charge la ressource Utilisateurs, en recherchant et en testant les points 
    d’accès nécessaires.
""")

st.dataframe(
    pd.DataFrame(
        {
            "Besoin": [
                "Lister les utilisateurs, triés par nom d’utilisateur",
                "Changer la limite de projets",
                "Bloquer un utilisateur",
                "Débloquer un utilisateur",
            ],
            "Requête (API v4)": [
                "`GET /api/v4/users?order_by=username&sort=asc`",
                "`PUT /api/v4/users/:id (projects_limit)`",
                "`POST /api/v4/users/:id/block`",
                "`POST /api/v4/users/:id/unblock`"
            ],
        }
    ),
    hide_index=True,
    use_container_width=True,
)

st.markdown("""
    **4 – Réalisation de la page Utilisateurs** : liste affichant l’id, le nom, la date de création, la date de dernière connexion, l’état et la limite de projets ; 
    sélection d’un ou plusieurs utilisateurs ; blocage, déblocage et changement de la limite de projets ; affichage des erreurs renvoyées par l’API.
""")

st.divider()

st.subheader("Environnement technologique")

st.markdown("""
    **Développement** : JavaScript (Vanilla, DOM API), HTML5, CSS, Vite, API REST GitLab v4

    **Infrastructure** : GitLab CE 18.4.1, Ubuntu Server 24.04, VMware vSphere, SSH (MobaXterm), WinSCP

    **Gestion de projet** : Git, GitLab (issues, milestones, branches, Merge Requests)
""")

st.divider()

st.subheader("Moyens")

st.markdown("""Cahier des charges, documentation de l’API REST GitLab 18.4, guide de bonnes
    pratiques JavaScript, pages HTML et feuille de style initiales, modèle de VM, fiche technique de configuration et jeu d’essai.
""")

st.divider()

st.subheader("Activités du référentiel et compétences mises en œuvre")

st.markdown("""
    - **B1.4 – Travailler en mode projet** : travail en équipe avec découpage en lots et tickets, estimation et suivi des temps, travail par branches et Merge Requests.
    
    - **B2.1 – Concevoir et développer une solution applicative** : analyse du cahier des charges, maquettage, développement de la page Utilisateurs en architecture modulaire.
    
    - **B2.3 – Gérer les données** : lecture et modification des données de la plateforme au format JSON via l’API REST.
    
    - **B3.5 – Assurer la cybersécurité d’une solution applicative et de son développement** : authentification de l’administrateur par jeton d’accès, tests sur un 
    serveur de recette isolé des données réelles.
""")

st.divider()

st.subheader("Situation de départ et situation finale")

st.markdown("""
    **Situation de départ** : les actions d’administration sur GitLab se font une par une. Le projet dispose d’un cahier des charges et des pages HTML d’une version initiale.
    
    **Situation finale** : une application web permet à l’administrateur d’agir sur plusieurs utilisateurs en une seule opération.
""")

st.divider()

st.subheader("Bonnes pratiques et normes")

st.markdown("""
    - Architecture en modules avec le bundler Vite, selon le document js-architecture.md.
    - Séparation des fonctions liées à l’interface et de celles liées à la source de données, testées de manière isolée.
    - Une branche par ticket ou par développeur, puis fusion par Merge Request avec relecture.
    - Respect des guidelines JavaScript et pages conformes à la norme HTML5.
""")

st.divider()

st.subheader("Preuves")

st.image("images/realisation_professionnel/Maquette_page_utilisateur.png", caption="maquette page utilisateur")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("images/realisation_professionnel/test_api_get_utilisateur.png", use_container_width=True, caption="test get utilisateur")

with col2:
    st.image("images/realisation_professionnel/test_api_post_utilisateur.png", use_container_width=True, caption="test post utilisateur")

with col3:
    st.image("images/realisation_professionnel/test_api_post_block_utilisateur.png", use_container_width=True, caption="test post bloqué utilisateur")

st.caption("test api sur talend")

menu_navigation_ap("ap1")