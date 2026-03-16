# ⚡ Smart Energy Theft Detection System


---
## 📌 Project Overview

Electricity theft is a major challenge faced by power distribution companies worldwide. It results in significant financial losses and affects the reliability of power grids. Traditional methods for detecting energy theft often rely on manual inspections or rule-based systems, which are inefficient and time-consuming.

This project proposes a machine learning–based anomaly detection system to automatically detect suspicious electricity consumption patterns that may indicate energy theft. The system analyzes energy usage data and identifies abnormal patterns using the Isolation Forest algorithm. The results are visualized through an interactive Streamlit dashboard, enabling real-time monitoring and analysis.

---
## 🎯 Objectives
- Detect abnormal electricity consumption patterns using machine learning.
- Identify potential electricity theft cases from smart meter data.
- Build a user-friendly dashboard for monitoring and visualization.
- Provide insights through charts and data analytics.

---
## 🧠 Key Features
- Machine Learning–based anomaly detection
- Real-time monitoring dashboard
- Interactive visualizations and alerts
- Data preprocessing and feature engineering
- Scalable solution for smart grid systems

---
## 🗂 Datasets Used

1️⃣ SGCC Electricity Theft Dataset
- Source: State Grid Corporation of China
- Contains electricity consumption records of multiple consumers
- Includes labeled theft and non-theft cases
- Dataset Link:
https://www.kaggle.com/datasets/robikscube/electricity-theft-detection

2️⃣ Household Electric Power Consumption Dataset
- Source: UCI Machine Learning Repository
- Contains detailed electricity consumption measurements from households
- Includes voltage, current, and power readings
- Dataset Link:
https://archive.ics.uci.edu/ml/datasets/individual+household+electric+power+consumption

3️⃣ Synthetic Factory Energy Dataset
- Custom-generated dataset simulating industrial electricity consumption
- Includes features such as voltage, current, power, and energy consumption
- Used to simulate energy theft scenarios

---
## ⚙️ Technologies Used
1. **Programming Language**
- Python

2. **Libraries**
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Joblib
- Streamlit

3. **Machine Learning**
- Isolation Forest (Anomaly Detection)
- StandardScaler (Data Normalization)

---
## 🧩 System Architecture

Datasets (SGCC + Household + Factory) <br>
↓ <br>
Data Preprocessing (Cleaning & Normalization) <br>
↓ <br>
Feature Selection (Voltage, Current, Power, Energy) <br>
↓ <br>
Machine Learning Model (Isolation Forest) <br>
↓ <br>
Anomaly Detection (Detect Suspicious Consumption) <br>
↓ <br>
Streamlit Dashboard (Visualization & Alerts)

---
## 🔍 Machine Learning Approach
The project uses Isolation Forest, an unsupervised anomaly detection algorithm.<br>

**How Isolation Forest Works**
- Randomly selects features and split values
- Isolates anomalies faster than normal points
 -Points that are isolated quickly are considered anomalies<br>

This method is effective for detecting unusual electricity consumption behavior that may indicate energy theft.

---
## 📊 Dashboard Features
The Streamlit dashboard includes:<br>

**Real-Time Detection**
- Displays electricity consumption records
- Highlights suspicious entries

**Filters**
- Show all records
- Show only theft records
- Show only safe records

**Visualizations**
- Scatter plot of power vs energy consumption
- Distribution of theft cases
- Energy usage patterns

**Alerts**
- Automatically highlights suspicious electricity usage

---
## 🚀 Installation

**Clone the repository:**<br>
git clone https://github.com/yourusername/energy-theft-detection.git<br>

**Navigate to the project directory:**<br>
cd energy-theft-detection<br>

**Install dependencies:**<br>
pip install -r requirements.txt

---
## ▶️ Running the Application

**Run the Streamlit dashboard:**<br>
streamlit run app.py<br>

**The application will open at:**<br>
http://localhost:8501

---
## 🌐 Deployment Link
**Deployment link:**
https://energy-theft-dashbaord.streamlit.app/

---
## 📈 Results

The system successfully identifies abnormal electricity consumption patterns.<br>
Suspicious records are flagged and visualized through the dashboard, enabling easy monitoring for utility providers.

---
## 🔮 Future Work
- Integrate with IoT smart meters for real-time data
- Implement deep learning models such as Autoencoders
- Train with larger real-world electricity datasets
- Develop mobile applications for monitoring
- Integrate with smart grid infrastructure

---
## 📚 References

1. Liu, F.T., Ting, K.M., & Zhou, Z.H. (2008). Isolation Forest for Anomaly Detection.<br>
2. UCI Machine Learning Repository – Household Electric Power Consumption Dataset<br>
3. Kaggle – SGCC Electricity Theft Dataset<br>
4. Scikit-learn Documentation – https://scikit-learn.org<br>
5. Streamlit Documentation – https://docs.streamlit.io<br>

---
## 👩‍💻 Team

1. Mayuri Bhaladhare
2. Omkar Bangar
3. Asmit Lohakare
4. Sejal Bogawar
5. Mohit Raut


Project: Smart Energy Theft Detection Using Machine Learning
