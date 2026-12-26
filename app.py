import os, sys, subprocess
import pandas as pd
import streamlit as st

st.set_page_config(page_title="NIDS", layout="wide")

@st.cache_resource
def state():
    return {"proc": None}

def running():
    p = state()["proc"]
    return p is not None and p.poll() is None

def load():
    if os.path.exists("results.csv"):
        return pd.read_csv("results.csv")
    return pd.DataFrame()

page = st.sidebar.radio("Menu", ["Home", "Live traffic", "Alerts"])

if st.sidebar.button("Start monitoring") and not running():
    state()["proc"] = subprocess.Popen([sys.executable, "producer.py"])
if st.sidebar.button("Stop") and running():
    state()["proc"].terminate()
    state()["proc"].wait()

@st.fragment(run_every=2)
def show():
    if running():
        st.success("Monitoring: ON")
    else:
        st.warning("Monitoring: OFF")
    df = load()

    if page == "Home":
        st.write("Scapy → Kafka → PySpark → Naive Bayes")
        st.write("Click **Start monitoring**, then open **Live traffic**.")
        return
    if df.empty:
        st.info("Waiting for data...")
        return

    attacks = df[df["result"] == "attack"]
    if page == "Live traffic":
        a, b, c = st.columns(3)
        a.metric("Total windows", len(df))
        b.metric("Normal", len(df) - len(attacks))
        c.metric("Attacks", len(attacks))
        if df["result"].iloc[-1] == "attack":
            st.error("Attack detected!")
        else:
            st.success("Latest: Normal")
        st.line_chart(df[["packets", "syn", "ports"]].tail(50))
        st.dataframe(df.tail(15).iloc[::-1], hide_index=True)
    else:
        st.metric("Total alerts", len(attacks))
        if attacks.empty:
            st.success("No attacks so far")
        else:
            st.dataframe(attacks.iloc[::-1], hide_index=True)
            st.download_button("Download alerts",
                               attacks.to_csv(index=False), "alerts.csv")

st.title("Network Intrusion Detection System")
show()
