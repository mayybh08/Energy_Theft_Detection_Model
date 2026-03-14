import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

st.set_page_config(page_title="Energy Theft Detection", layout="wide")

st.title("⚡ Smart Grid Energy Theft Detection Dashboard")

# Load model
model = joblib.load(r"C:\Users\MAYURI\Downloads\energy_theft_model.pkl")
scaler = joblib.load(r"C:\Users\MAYURI\Downloads\energy_scaler.pkl")

# Load dataset
data = pd.read_csv(r"C:\Users\MAYURI\Downloads\factory_energy_dataset_1000.csv")

# Features
features = data[['voltage','current','power','energy_consumption']]

scaled = scaler.transform(features)

predictions = model.predict(scaled)

data['status'] = predictions
data['status'] = data['status'].map({1:'Safe', -1:'Theft'})

# Sidebar Filters
st.sidebar.header("Filters")

show_theft = st.sidebar.checkbox("Show Theft Records")
show_safe = st.sidebar.checkbox("Show Safe Records")
show_all = st.sidebar.checkbox("Show All Records", value=True)

filtered_data = data

if show_theft:
    filtered_data = data[data['status']=="Theft"]

elif show_safe:
    filtered_data = data[data['status']=="Safe"]

elif show_all:
    filtered_data = data

# Metrics
col1,col2,col3 = st.columns(3)

col1.metric("Total Records", len(data))
col2.metric("Theft Detected", len(data[data['status']=="Theft"]))
col3.metric("Safe Records", len(data[data['status']=="Safe"]))

# Data Table
st.subheader("Real-Time Detection Records")
st.dataframe(filtered_data)

# Scatter Plot
st.subheader("Energy Consumption Analysis")

fig = px.scatter(
    data,
    x="power",
    y="energy_consumption",
    color="status",
    color_discrete_map={
        "Safe":"green",
        "Theft":"red"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Bar Chart
st.subheader("Theft Distribution")

bar = px.histogram(
    data,
    x="status",
    color="status",
    color_discrete_map={
        "Safe":"green",
        "Theft":"red"
    }
)

st.plotly_chart(bar)

# Alerts
st.subheader("🚨 Theft Alerts")

theft_cases = data[data['status']=="Theft"]

if len(theft_cases) > 0:
    st.error("Suspicious electricity consumption detected!")
    st.dataframe(theft_cases.head(10))
else:
    st.success("No theft detected.")