import streamlit as st
from google.cloud import bigquery
import os

# 1. Configuration de la connexion
path = "/Users/Ingolud/.config/gcloud/application_default_credentials.json"
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = path

# Initialisation du client BigQuery
client = bigquery.Client(project="scuse-mvp0")

# 2. Interface Streamlit
st.set_page_config(page_title="SCUSE™ - Dashboard", layout="wide")
st.title("🛡️ SCUSE™ | Analyse de Faisabilité")

# 3. Formulaire de recherche
user_id = st.text_input("Rechercher un ID Candidat :", placeholder="Ex: 10234")

if user_id:
    try:
        # Requête SQL
        query = f"SELECT * FROM `scuse-mvp0.prod_mvp0.v_dashboard_xai_final` WHERE user_id = '{user_id}'"
        df = client.query(query).to_dataframe()

        if not df.empty:
            st.success(f"Dossier trouvé pour le candidat {user_id}")
            
            # Affichage en colonnes
            col1, col2 = st.columns(2)
            score = df['score_adequation_competences'].iloc[0]
            
            with col1:
                st.metric(label="Score d'Adéquation", value=f"{score}%")
                st.progress(int(score))
                
            with col2:
                st.write("**Métier ciblé :**")
                st.info(df['libelle_metier'].iloc[0])
            
            st.divider()
            st.subheader("Détail des données")
            st.dataframe(df)
            
        else:
            st.warning("Aucun résultat pour cet ID.")
            
    except Exception as e:
        st.error(f"Erreur technique : {e}")
else:
    st.info("Entrez un ID pour commencer l'analyse.")