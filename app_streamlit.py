import streamlit as st
import dill
from aml_fraud_detector.pipeline.prediction_pipeline import (
    CustomData,
    PredictionPipeline,
)
from aml_fraud_detector.exception import CustomerException
from aml_fraud_detector.logger import logging
import pandas as pd
import matplotlib.pyplot as plt


def main():
    logging.info(f"Lancement de l'application Streamlit")

    # Titre et description de l'application
    st.title("Détection de fraude de type blanchiment d'argent (AML)")
    st.markdown("""
        Cette application prédit si une transaction est **frauduleuse** ou **non frauduleuse**.
        Veuillez fournir les informations nécessaires dans la barre latérale et cliquer sur le bouton **Prédire**.
        """)
    st.write("---")

    # Barre latérale pour les entrées utilisateur
    st.sidebar.header("Spécifier les caractéristiques d'entrée")

    def user_input_features():
        st.sidebar.subheader("Détails de la transaction")
        from_bank = st.sidebar.number_input(
            "Banque émettrice",
            min_value=0,
            help="ID de la banque d'origine de la transaction.",
        )
        account = st.sidebar.text_input(
            "Compte (expéditeur)", help="Numéro de compte de l'expéditeur."
        )
        to_bank = st.sidebar.number_input(
            "Banque destinataire", min_value=0, help="ID de la banque destinataire."
        )
        account_1 = st.sidebar.text_input(
            "Compte (destinataire)", help="Numéro de compte du destinataire."
        )
        amount_received = st.sidebar.number_input(
            "Montant reçu", min_value=0.0, help="Montant reçu dans la transaction."
        )
        receiving_currency = st.sidebar.text_input(
            "Devise reçue", help="Devise dans laquelle le montant est reçu."
        )
        payment_currency = st.sidebar.text_input(
            "Devise de paiement", help="Devise utilisée pour le paiement."
        )
        payment_format = st.sidebar.text_input(
            "Format de paiement", help="Ex : virement, chèque, etc."
        )
        day = st.sidebar.text_input("Jour", help="Jour de la transaction.")

        data = CustomData(
            from_bank=from_bank,
            account=account,
            to_bank=to_bank,
            account_1=account_1,
            amount_received=amount_received,
            receiving_currency=receiving_currency,
            payment_currency=payment_currency,
            payment_format=payment_format,
            day=day,
        )
        features_df = data.get_data_as_DataFrame()
        return features_df

    df = user_input_features()

    # Affichage des données saisies
    st.header("Paramètres d'entrée")
    st.dataframe(df)
    st.write("---")

    # Section de prédiction
    st.header("Résultat de la prédiction")
    predict_pipeline = PredictionPipeline()

    if st.button("Prédire"):
        # Faire la prédiction
        prediction = predict_pipeline.predict(df)
        prediction_proba = predict_pipeline.predict_proba(df)

        # Affichage des classes
        st.subheader("Classes du modèle détecteur de fraude")
        class_labels_df = pd.DataFrame({"Non Fraude": [0], "Fraude": [1]})
        class_labels_df.index = ["Classes"]
        st.dataframe(class_labels_df.T)

        st.subheader("Résultat de la transaction")
        if prediction[0] == 1:
            st.error("**Transaction frauduleuse**")
        else:
            st.success("**Transaction non frauduleuse**")

        st.subheader("Probabilités de prédiction")
        proba_df = pd.DataFrame(prediction_proba, columns=["Non Fraude", "Fraude"])
        st.dataframe(proba_df)

        # Visualisation des probabilités
        st.subheader("Distribution des probabilités")
        fig, ax = plt.subplots()
        ax.bar(proba_df.columns, proba_df.iloc[0], color=["green", "red"])
        ax.set_ylabel("Probabilité")
        ax.set_title("Fraude vs Non Fraude")
        st.pyplot(fig)

    st.write("---")
    st.markdown("""
        **Remarque :** Cette application est uniquement à but démonstratif. Les prédictions sont générées par un modèle de machine learning.
        """)
    logging.info(f"Exécution de l'application Streamlit terminée")


if __name__ == "__main__":
    main()
