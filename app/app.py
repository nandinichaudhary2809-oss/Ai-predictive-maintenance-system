import streamlit as st
import pandas as pd
import joblib
import json
import os
import google.generativeai as genai
from PIL import Image
import plotly.express as px
import plotly.graph_objects as go

import os

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

chat_model = genai.GenerativeModel("gemini-2.5-flash")

with open("app/users.json", "r") as file:
    users = json.load(file)
model = joblib.load("models/predictive_model.pkl")
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if not st.session_state.logged_in:

    st.title(" AI Predictive Maintenance System")
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username in users and users[username] == password:

            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()

        else:
            st.error("Invalid Username or Password")
else:

    st.sidebar.success(f"Welcome {st.session_state.username}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    page = st.sidebar.radio(
        "Select Page",
        [
            "Dashboard",
            "Prediction",
            "AI Chatbot",
            "Prediction History",
            "About"
        ]
    )
    if page == "Dashboard":

        st.title("📊 IndianOil AI Dashboard")

        if os.path.exists("report/history.csv"):

           history = pd.read_csv("report/history.csv")

           total = len(history)
           normal = len(history[history["Prediction"] == "Normal"])
           failure = len(history[history["Prediction"] == "Failure"])

           c1, c2, c3 = st.columns(3)

           c1.metric("🏭 Total Predictions", total)
           c2.metric("🟢 Healthy", normal)
           c3.metric("🔴 Failures", failure)
           accuracy = (normal / total) * 100 if total > 0 else 0

           c4 = st.columns(1)[0]
           c4.metric("🎯 System Accuracy", f"{accuracy:.1f}%")

        else:
           st.info("No Prediction History Available")

    elif page == "Prediction":
        if page == "Prediction":

           logo = Image.open("assets/iocl_logo.png")

           col1, col2 = st.columns([1,5])

        with col1:
           st.image(logo, width=90)

        with col2:
         st.markdown("""
         <h1 style='color:#F58220;'>IndianOil AI Predictive Maintenance System</h1>
         <h4 style='color:gray;'>Industrial Equipment Monitoring Dashboard</h4>
         """, unsafe_allow_html=True)

        air_temp = st.number_input(
            "Air Temperature [K]",
            value=300.0
        )

        process_temp = st.number_input(
            "Process Temperature [K]",
            value=310.0
        )

        rot_speed = st.number_input(
            "Rotational Speed [rpm]",
            value=1500
        )

        torque = st.number_input(
            "Torque [Nm]",
            value=40.0
        )

        tool_wear = st.number_input(
            "Tool Wear [min]",
            value=100
        )
        import os

        if os.path.exists("report/history.csv"):

         history = pd.read_csv("report/history.csv")

        total = len(history)
        normal = len(history[history["Prediction"] == "Normal"])
        failure = len(history[history["Prediction"] == "Failure"])

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Predictions", total)
        c2.metric("Healthy", normal)
        c3.metric("Failures", failure)
        if st.button("Predict Failure"):

            data = pd.DataFrame({

                "Air temperature [K]":[air_temp],
                "Process temperature [K]":[process_temp],
                "Rotational speed [rpm]":[rot_speed],
                "Torque [Nm]":[torque],
                "Tool wear [min]":[tool_wear]

            })

            prediction = model.predict(data)
            confidence = max(model.predict_proba(input_data)[0]) * 100

            st.write(f"Confidence: {confidence:.2f}%")
            st.progress(int(confidence))
            probability = model.predict_proba(data)

            confidence = max(probability[0])*100

            result = "Failure" if prediction[0]==1 else "Normal"

            history = pd.DataFrame({

                "Air Temperature":[air_temp],
                "Process Temperature":[process_temp],
                "RPM":[rot_speed],
                "Torque":[torque],
                "Tool Wear":[tool_wear],
                "Prediction":[result]

            })

            history.to_csv(
                "report/history.csv",
                mode="a",
                header=not os.path.exists("report/history.csv"),
                index=False
            )

            if prediction[0]==1:
                st.error("Machine Failure Predicted!")
            else:
                st.success("Machine Working Normally")

            st.write(f"Confidence : **{confidence:.2f}%**")
    elif page == "AI Chatbot":

        st.title("🤖 AI Maintenance Assistant")

        user_question = st.text_area(
            "Ask anything about Machine Maintenance or AI:"
        )

        if st.button("Ask AI"):

            if user_question.strip() == "":
                st.warning("Please enter a question.")

            else:

                try:

                    response = chat_model.generate_content(
                        f"""
                        You are an AI assistant for an AI Predictive Maintenance System.

                        Answer only questions related to:
                        - Predictive Maintenance
                        - Machine Failure
                        - AI
                        - Machine Learning
                        - Sensors
                        - Temperature
                        - Torque
                        - RPM
                        - Industrial Equipment

                        User Question:
                        {user_question}
                        """
                    )

                    st.success(response.text)

                except Exception as e:
                    st.error(e)
    elif page == "Prediction History":

        st.title("📊 Prediction History")

        if os.path.exists("report/history.csv"):

            history = pd.read_csv("report/history.csv")
            st.dataframe(history, use_container_width=True)
            csv = history.to_csv(index=False).encode("utf-8")

            st.download_button(
            label="📥 Download Prediction History",
            data=csv,
            file_name="prediction_history.csv",
            mime="text/csv"
            )

        else:

            st.info("No Prediction History Available")
    elif page == "About":

        st.title("ℹ About")

        st.write("""
### AI Predictive Maintenance System

This project predicts whether a machine is likely to fail based on parameters such as:

- Air Temperature
- Process Temperature
- Rotational Speed (RPM)
- Torque
- Tool Wear

### Features

 Secure Login

 Machine Failure Prediction

 Prediction Confidence

 Prediction History

 AI Chatbot using Google Gemini

Developed using:

- Python
- Streamlit
- Scikit-learn
- Google Gemini API
""")