import streamlit as st
import requests
import os
import pandas as pd
import matplotlib.pyplot as plt
from PyPDF2 import PdfReader

API_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("📊 DataInsight AI (Login + Billing + AI)")

if "token" not in st.session_state:
    st.session_state.token = None

# ---------- LOGIN ----------
if not st.session_state.token:
    st.subheader("Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        res = requests.post(f"{API_URL}/login", json={"email": email, "password": password})
        if res.status_code == 200:
            st.session_state.token = res.json()["token"]
            st.success("Login successful!")
        else:
            st.error("Login failed")
    st.stop()

# ---------- MAIN APP ----------
st.success("Logged in ✅")
st.write("Now upload data & ask questions. (Requires active subscription)")

uploaded_file = st.file_uploader("Upload a CSV or PDF", type=["csv","pdf"])
question = st.text_input("Ask a question about your data:")

if uploaded_file and question:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        st.dataframe(df.head())

        st.write(f"🤖 Answer (simulated): Your top campaign is {df.loc[df['Revenue'].idxmax(),'Campaign']} with revenue ${df['Revenue'].max()}.")

        fig, ax = plt.subplots()
        df.groupby("Campaign")["Revenue"].sum().plot(kind="bar", ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

    elif uploaded_file.name.endswith(".pdf"):
        pdf = PdfReader(uploaded_file)
        text = ""
        for page in pdf.pages:
            text += page.extract_text()

        st.write("🤖 Contract Summary (simulated):")
        st.write(text[:500] + "...")
