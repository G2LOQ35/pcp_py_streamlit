import streamlit as st
from navigation import menu_navigation_stage1
import pandas as pd

st.title("3e Réalisation Professionnelle : ")
st.title("Documentation d’Octopus — organigramme et schéma de données ProCyberFlash")

st.divider()

st.subheader("Contexte")

st.markdown("""
    Provectio est une ESN rennaise spécialisée dans la cybersécurité et les solutions informatiques. Lors de mon intégration, aucune documentation visuelle n’existait pour 
    décrire la structure interne de l’organisation ni la logique de fonctionnement du site web interne Octopus, et plus particulièrement de son module ProCyberFlash.

    Le besoin était double : d’une part, disposer d’un organigramme de l’agence de Rennes pour mieux comprendre l’organisation des équipes ; d’autre part, produire un schéma 
    de données documentant précisément d’où provient chaque donnée affichée dans les rapports ProCyberFlash — information jusqu’alors non formalisée.
""")

st.divider()

st.subheader("description")

st.markdown("""
    La mission s’est articulée en deux productions distinctes, réalisées en autonomie à l’aide de **Mermaid**, un outil de génération de diagrammes basé sur du texte structuré.

    **1 — Organigramme de Provectio Rennes** : modélisation de la hiérarchie interne de l’agence, depuis la direction jusqu’aux équipes opérationnelles 
    (cybersécurité, technique, commercial, administratif, télécom…). Les noms des collaborateurs ont été volontairement exclus sur décision du tuteur de stage pour des 
    raisons de confidentialité ; seuls les intitulés de postes sont représentés.

    **2 — Schéma de données ProCyberFlash** : flowchart détaillé documentant l’ensemble de la logique de génération des rapports clients, depuis la recherche du compte 
    jusqu’aux données finales. Il trace pour chaque information affichée dans le rapport (abonnements NOCPQ, périmètre sécurisé, supervision, maturité cyber, activité cyber) 
    la source exacte — Salesforce, Sophos Central ou WithSecure — et les conditions de remontée des données (vérifications d’appartenance, niveaux de risque, types 
    d’abonnements…).
""")

st.divider()

st.subheader("Environnement technologique")

st.markdown("Mermaid, Flowchart / Diagramme, Octopus (site web interne), Salesforce, Sophos Central, WithSecure")

st.divider()

st.subheader("Moyens")

st.dataframe(
    pd.DataFrame(
        {
            "Charges": ["~7 jours"],
            "Méthode": ["Analytique"],
            "Organisation": ["Autonomie"],
        }
    ),
    hide_index=True,
    use_container_width=True,
)

st.divider()

st.subheader("Activité du référentiel & compétences mise en œuvre")

st.markdown("""
    - B1.1 : Gérer le patrimoine informatique — recensement et cartographie des composants du SI de Provectio (sources de données, outils, hiérarchie organisationnelle) 
    pour en produire une représentation formalisée

    - B2.3 : Gérer les données — modélisation du flux de données de ProCyberFlash, identification des sources (Salesforce, Sophos, WithSecure) et des conditions de remontée 
    pour chaque donnée du rapport
    
    - B1.6 : Organiser son développement professionnel — prise en main autonome d’un nouvel outil (Mermaid) et production de livrables documentaires exploitables par l’équipe
    
    - B1.4 : Travailler en mode projet — organisation autonome de la mission avec points de suivi auprès du tuteur, prise en compte des retours (confidentialité des noms)
""")

st.divider()

st.subheader("Production ")

st.markdown("""
    **Situation de départ** : Aucune documentation visuelle de l’organisation interne ni de la logique de données de ProCyberFlash existante toutes en restants 
    confidentielles. La connaissance du fonctionnement du module reposait uniquement sur l’expérience des développeurs.

    **Situation finale** : Deux schémas Mermaid livrés : un organigramme anonymisé de Provectio Rennes, et un flowchart complet documentant les sources et conditions de 
    remontée de chaque donnée de ProCyberFlash.

    **Bonnes pratiques & normes** : Utilisation de Mermaid pour garantir des schémas maintenables et versionnables (format texte). Respect de la confidentialité des 
    données personnelles (exclusion des noms sur décision du tuteur). Nommage des nœuds cohérent avec les intitulés réels utilisés dans le code Go d’Octopus pour faciliter 
    la correspondance entre documentation et code source.
""")

st.divider()

st.subheader("Preuves")

st.caption("_lien vers les fichiers du onedrive a faire_")
# st.page_link("...")

menu_navigation_stage1("rp3")