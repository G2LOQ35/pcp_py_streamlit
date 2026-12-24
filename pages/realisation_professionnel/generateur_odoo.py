import streamlit as st
from navigation import menu_navigation_ap

st.title("AP2-1 – Générateur de données pour Odoo")

st.divider()

st.subheader("Contexte")

st.markdown("""
    - Odoo est un PGI (Progiciel de Gestion Intégré) utilisé dans les apprentissages en première et terminale STMG, ainsi que dans plusieurs BTS tertiaires.
    - Les professeurs ont besoin d’alimenter la base de données du PGI avec des clients sans avoir à les saisir un par un. Au regard du RGPD, ces clients ne doivent avoir 
    aucun lien avec des données de personnes physiques réelles.
    - Le PGI, écrit en Python, permet l’import de fichiers au format CSV ou Excel.
""")

st.divider()

st.subheader("Besoin")

st.markdown("""
    - Proposer aux professeurs la possibilité de générer un fichier comportant autant de clients que nécessaire, avec des valeurs plausibles générées aléatoirement.
    - Produire ce fichier au format CSV.
""")

st.divider()

st.subheader("Mission 1 : produire et documenter les scripts")

st.markdown("""
    Objectif : produire les scripts de génération et les documenter.
    Productions attendues
    
    - Répartition des tâches entre les membres du binôme.
    - Classe Python GenerateurDonneesPerso mise à jour.
    - Deux scripts Python produisant chacun un fichier CSV : l’un de clients particuliers (personnes physiques), l’autre de clients sociétés (personnes morales).
    - Un script unique, genere_clients_odoo_csv.py, proposant le choix entre particuliers et sociétés.
    - Un script batch ou PowerShell de déploiement.
    - Une documentation utilisateur des scripts.

""")

menu_navigation_ap("ap2")
