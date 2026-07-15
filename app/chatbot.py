import streamlit as st
import google.generativeai as genai

# Gemini API Key
genai.configure(api_key="YAQ.Ab8RN6JaVaE9g_qdMWyiyTDXGD6hp-QNAdn72kuqnoMI0x74NA")

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("AI Maintenance Assistant")

question = st.text_area(
    "Ask anything about Machine Maintenance or AI:"
)

if st.button("Ask AI"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:
        try:
            response = model.generate_content(
                f"""
                You are an AI Assistant for an AI Predictive Maintenance System.

                Answer only about:
                - Predictive Maintenance
                - Machine Failure
                - Machine Learning
                - AI
                - Sensors
                - Temperature
                - RPM
                - Torque

                User Question:
                {question}
                """
            )

            st.success(response.text)

        except Exception as e:
            st.error(e)