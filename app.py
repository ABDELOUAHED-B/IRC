# ============================================================
#   DASHBOARD STREAMLIT — Prédiction Insuffisance Rénale
#   Groupe 1 — NextGen AI: Morocco Tech Series 2026
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import joblib
import os

# ============================================================
# CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="Prédiction IRC",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé
st.markdown("""
<style>
    .main { background-color: #0f0f1a; }
    .stApp { background-color: #0f0f1a; }
    h1, h2, h3 { color: #ecf0f1 !important; }
    .metric-card {
        background-color: #1a1a2e;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
        border: 1px solid #2c3e50;
    }
    .result-sick {
        background-color: #2d1515;
        border: 2px solid #e74c3c;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
    }
    .result-healthy {
        background-color: #152d15;
        border: 2px solid #2ecc71;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# CHARGEMENT DU MODÈLE
# ============================================================
@st.cache_resource
def load_model():
    try:
        data = joblib.load('best_model_kidney.pkl')
        return data
    except:
        return None

model_data = load_model()

# ============================================================
# HEADER
# ============================================================
st.markdown("""
<h1 style='text-align:center; color:#3498db; font-size:2.5em;'>
    🏥 Système de Prédiction de l'Insuffisance Rénale Chronique
</h1>
<p style='text-align:center; color:#bdc3c7; font-size:1.1em;'>
    NextGen AI: Morocco Tech Series 2026 — Groupe 1
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# NAVIGATION
# ============================================================
tab1, tab2 = st.tabs([
    "🔍 Diagnostic Patient",
    "ℹ️ À propos"
])

# ============================================================
# TAB 1 — DIAGNOSTIC
# ============================================================
with tab1:
    st.markdown("## 📋 Saisie des données du patient")
    st.markdown("*Remplissez les analyses médicales du patient pour obtenir un diagnostic.*")

    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.markdown("### 🩸 Analyses sanguines")
        age    = st.slider("Âge (ans)", 1, 100, 45)
        bp     = st.slider("Pression artérielle (mm/Hg)", 50, 180, 80)
        bgr    = st.slider("Glycémie aléatoire (mg/dL)", 70, 490, 120)
        bu     = st.slider("Urée sanguine (mg/dL)", 1, 400, 40)
        sc     = st.slider("Créatinine sérique (mg/dL)", 0.4, 15.0, 1.2)
        hemo   = st.slider("Hémoglobine (g/dL)", 3.1, 17.8, 13.5)
        sod    = st.slider("Sodium (mEq/L)", 100, 160, 137)
        pot    = st.slider("Potassium (mEq/L)", 2.5, 7.5, 4.5)
        pcv    = st.slider("Volume globulaire (%)", 9, 54, 44)
        wbc    = st.slider("Globules blancs (cellules/cmm)", 2200, 26400, 7800)
        rc     = st.slider("Globules rouges (millions/cmm)", 2.1, 8.0, 5.2)
        sg     = st.selectbox("Densité urinaire", [1.005, 1.010, 1.015, 1.020, 1.025])

    with col_right:
        st.markdown("### 🔬 Analyses urinaires & cliniques")
        al     = st.selectbox("Albumine (0-5)", [0, 1, 2, 3, 4, 5])
        su     = st.selectbox("Sucre urinaire (0-5)", [0, 1, 2, 3, 4, 5])
        rbc    = st.selectbox("Globules rouges urinaires", ["Normal", "Anormal"])
        pc     = st.selectbox("Cellules de pus", ["Normal", "Anormal"])
        pcc    = st.selectbox("Amas de cellules de pus", ["Absent", "Présent"])
        ba     = st.selectbox("Bactéries", ["Absent", "Présent"])

        st.markdown("### 🏥 Antécédents médicaux")
        htn    = st.selectbox("Hypertension artérielle", ["Non", "Oui"])
        dm     = st.selectbox("Diabète sucré", ["Non", "Oui"])
        cad    = st.selectbox("Coronaropathie", ["Non", "Oui"])
        appet  = st.selectbox("Appétit", ["Bon", "Mauvais"])
        pe     = st.selectbox("Œdème des pieds", ["Non", "Oui"])
        ane    = st.selectbox("Anémie", ["Non", "Oui"])

    st.markdown("---")

    # Bouton diagnostic
    col_btn = st.columns([1, 2, 1])
    with col_btn[1]:
        diagnose = st.button("🔍 Lancer le Diagnostic",
                              use_container_width=True,
                              type="primary")

    if diagnose:
        # Encodage des valeurs
        input_dict = {
            'age': age, 'blood_pressure': bp,
            'specific_gravity': sg, 'albumine_urines': al,
            'sucre_urines': su,
            'red_blood_cells': 1 if rbc == "Normal" else 0,
            'pus_cells': 1 if pc == "Normal" else 0,
            'pus_cell_clumps': 1 if pcc == "Présent" else 0,
            'bacteria': 1 if ba == "Présent" else 0,
            'blood_glucose_random': bgr, 'blood_urea': bu,
            'serum_creatinine': sc, 'packed_cell_volume': pcv,
            'white_blood_cell_count': wbc, 'red_cell_count': rc,
            'hémoglobine': hemo, 'sodium': sod, 'potassium': pot,
            'hypertension_arterielle': 1 if htn == "Oui" else 0,
            'diabetes_mellitus': 1 if dm == "Oui" else 0,
            'coronary_artery_disease': 1 if cad == "Oui" else 0,
            'appétit': 1 if appet == "Bon" else 0,
            'pedal_edema': 1 if pe == "Oui" else 0,
            'anémie': 1 if ane == "Oui" else 0,
        }

        if model_data:
            model   = model_data['model']
            scaler  = model_data['scaler']
            features = model_data['feature_names']

            # Aligner les features
            input_df = pd.DataFrame([input_dict])
            for col in features:
                if col not in input_df.columns:
                    input_df[col] = 0
            input_df = input_df[features]

            # Scaling si nécessaire
            if scaler is not None:
                input_scaled = scaler.transform(input_df)
            else:
                input_scaled = input_df.values

            prediction = model.predict(input_scaled)[0]
            probability = model.predict_proba(input_scaled)[0]

        else:
            # Mode démo si modèle absent
            prediction  = 1 if sc > 3.0 or bu > 100 else 0
            probability = [0.85, 0.15] if prediction == 0 else [0.15, 0.85]

        st.markdown("---")
        st.markdown("## 📊 Résultat du Diagnostic")

        r1, r2, r3 = st.columns(3)

        with r1:
            if prediction == 1:
                st.markdown("""
                <div class='result-sick'>
                    <h2>⚠️ IRC Détectée</h2>
                    <p style='color:#e74c3c; font-size:1.2em;'>
                    Risque d'insuffisance rénale chronique élevé
                    </p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class='result-healthy'>
                    <h2>✅ Pas d'IRC</h2>
                    <p style='color:#2ecc71; font-size:1.2em;'>
                    Aucun indicateur d'insuffisance rénale chronique
                    </p>
                </div>
                """, unsafe_allow_html=True)

        with r2:
            st.metric("Probabilité IRC",
                      f"{probability[1]*100:.1f}%")
            st.metric("Probabilité Sain",
                      f"{probability[0]*100:.1f}%")

        with r3:
            # Gauge
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=probability[1] * 100,
                title={'text': "Risque IRC (%)"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "#e74c3c"},
                    'steps': [
                        {'range': [0, 30],   'color': "#1a2e1a"},
                        {'range': [30, 70],  'color': "#2e2a1a"},
                        {'range': [70, 100], 'color': "#2e1a1a"}
                    ],
                    'threshold': {
                        'line': {'color': "white", 'width': 4},
                        'thickness': 0.75,
                        'value': 50
                    }
                }
            ))
            fig_gauge.update_layout(
                height=220,
                margin=dict(t=30, b=0, l=20, r=20),
                paper_bgcolor='rgba(0,0,0,0)',
                font={'color': '#ecf0f1'}
            )
            st.plotly_chart(fig_gauge, use_container_width=True)

        # Recommandation
        st.markdown("### 💡 Recommandation")
        if prediction == 1:
            st.error("""
            ⚠️ **Consultation médicale urgente recommandée.**
            Les résultats indiquent des signes d'insuffisance rénale chronique.
            Veuillez consulter un néphrologue dans les plus brefs délais.
            """)
        else:
            st.success("""
            ✅ **Aucun signe d'IRC détecté.**
            Les résultats sont dans les limites normales.
            Un suivi médical régulier reste conseillé.
            """)

        st.caption("⚠️ Ce système est un outil d'aide à la décision. "
                   "Il ne remplace pas l'avis d'un médecin qualifié.")



# ============================================================
# TAB 2 — À PROPOS
# ============================================================
with tab2:
    st.markdown("## ℹ️ À propos du projet")

    st.markdown("""
    ### 🎯 Objectif
    Ce système prédit précocement l'insuffisance rénale chronique (IRC)
    à partir d'analyses médicales, en utilisant des algorithmes de Machine Learning.

    ---

    ### 👥 Équipe — Groupe 1
    | Nom | Rôle |
    |-----|------|
    | **Abdelouahed** | Exploration + Nettoyage des données |
    | **Aymen** | Modélisation + Évaluation |
    | **Arwa** | Visualisation  |

    ---

    ### 🤖 Modèles utilisés
    | Modèle | Accuracy | F1-Score | AUC-ROC |
    |--------|----------|----------|---------|
    | Random Forest | ~100% | ~100% | ~100% |
    | SVM | ~97% | ~98% | ~100% |
    | Logistic Regression | ~97% | ~98% | ~100% |

    ---

    ### 📊 Dataset
    - **Source :** UCI Machine Learning Repository
    - **Lien :** https://www.kaggle.com/datasets/mansoordaku/ckdisease
    - **Taille :** 400 patients × 24 variables

    ---

    ### ⚙️ Technologies
    `Python` `Pandas` `Scikit-learn` `Streamlit` `Plotly` `Google Colab`

    ---

    ### 📜 Contexte académique
    > Projet réalisé dans le cadre de **NextGen AI: Morocco Tech Series 2026**
    > FSBM / FSAC — Université Hassan II de Casablanca

    ---
    """)

    st.caption("⚠️ Ce système est un outil d'aide à la décision médicale. "
               "Il ne remplace pas le diagnostic d'un médecin qualifié.")

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.markdown("""
<p style='text-align:center; color:#7f8c8d; font-size:0.85em;'>
    🏥 Système de Prédiction IRC — Groupe 1 |
    NextGen AI: Morocco Tech Series 2026 |
    FSBM/FSAC — Université Hassan II de Casablanca
</p>
""", unsafe_allow_html=True)
