<div align="center">

<!-- Animated Header Wave Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b132b,50:d97706,100:0284c7&height=220&section=header&text=Predictive%20Maintenance%20AI%20⚙️&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Industrial%20IoT%20Machine%20Health%20Monitoring%20%26%20Anomaly%20Detection&descAlignY=58&descSize=17" alt="Predictive Maintenance Banner" width="100%"/>

<!-- Animated Typing Subtitle -->
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3000&pause=800&color=F59E0B&center=true&vCenter=true&width=1000&height=50&lines=Industrial+Equipment+Failure+Prediction+%26+Anomaly+Detection;Random+Forest+Classifier+Trained+on+Sensor+Telemetry+Data;Real-Time+REST+API+with+Flask%2C+CORS+%26+JSON+Inference+Pipeline;Predicting+Failures+Before+Downtime%3A+Temp%2C+Vibration+%26+Pressure+%F0%9F%9A%80" alt="Predictive Maintenance Typing SVG" />

<br>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12"/>
  <img src="https://img.shields.io/badge/ML-scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/Model-Random_Forest_Classifier-10B981?style=for-the-badge" alt="Random Forest"/>
  <img src="https://img.shields.io/badge/API_Framework-Flask_3-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"/>
  <img src="https://img.shields.io/badge/Data-Pandas_%26_NumPy-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"/>
</p>

<!-- Live Operational Indicators -->
<p align="center">
  <img src="https://img.shields.io/badge/Inference_Speed-%3C10ms_Instant-10B981?style=flat-square&logo=speedtest&logoColor=white"/>
  <img src="https://img.shields.io/badge/Model_Type-Binary_Classifier-8B5CF6?style=flat-square&logo=scikitlearn&logoColor=white"/>
  <img src="https://img.shields.io/badge/Telemetry_Inputs-Temp_%7C_Vibration_%7C_Pressure-0284C7?style=flat-square&logo=sensirion&logoColor=white"/>
  <img src="https://img.shields.io/badge/Downtime_Prevention-Proactive_Alerts-F59E0B?style=flat-square"/>
</p>

<p align="center">
  <b>An end-to-end industrial IoT predictive maintenance system designed to prevent catastrophic equipment breakdowns, minimize factory downtime, and detect mechanical anomalies before failure occurs.</b>
</p>

</div>

---

### ⚡ Live Telemetry & Failure Prediction Simulation

<div align="center">

<!-- Animated Interactive Telemetry Terminal -->
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=15&duration=4200&pause=1200&color=38BDF8&background=0D1117&center=false&vCenter=true&width=860&height=125&lines=%24+curl+-X+POST+http%3A%2F%2Flocalhost%3A5000%2Fpredict+-d+'%7B%22temp%22%3A95.2%2C%22vibration%22%3A72.4%2C%22pressure%22%3A142.1%7D';%7B%22prediction%22%3A1%2C%22result%22%3A%22%E2%9A%A0%EF%B8%8F+High+Risk+of+Failure%22%2C%22confidence%22%3A98.42%7D;%F0%9F%9A%A8+ALERT%3A+Thermal+%26+vibration+threshold+exceeded+on+CNC-Machine+%2304!;%24+curl+-X+POST+http%3A%2F%2Flocalhost%3A5000%2Fpredict+-d+'%7B%22temp%22%3A70.0%2C%22vibration%22%3A30.0%2C%22pressure%22%3A100.0%7D';%7B%22prediction%22%3A0%2C%22result%22%3A%22%E2%9C%85+Machine+is+Safe%22%2C%22confidence%22%3A99.10%7D" alt="Terminal Telemetry Simulation"/>

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [System Architecture](#-system-architecture)
- [Key Features](#-key-features)
- [Sensor Telemetry Parameters](#-sensor-telemetry-parameters)
- [Machine Learning Pipeline](#-machine-learning-pipeline)
- [REST API Specifications](#-rest-api-specifications)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Author & Connect](#-author--connect)

---

## 💡 Overview

Unplanned industrial downtime costs manufacturing plants millions of dollars every year. Traditional maintenance relies on either **reactive fixes** (repairing after breakage) or **calendar-based schedules** (servicing machines regardless of actual condition).

**Predictive Maintenance AI** bridges physical industrial sensor telemetry with supervised machine learning:
- **Continuous Condition Monitoring:** Ingests live operational metrics including machine operating temperature, vibration frequencies, and hydraulic pressures.
- **Supervised Anomaly Classification:** Employs a trained **Random Forest Classifier** to determine machine safety states and failure likelihood.
- **Probabilistic Confidence Scoring:** Computes `predict_proba` percentage scores, enabling maintenance teams to triage equipment by urgency before mechanical destruction happens.
- **Lightweight Microservice Architecture:** Powered by **Flask** with **CORS** enabled for instant integration into SCADA systems, PLCs, web dashboards, and mobile alerts.

---

## 🏛 System Architecture

The workflow connects physical IoT sensors to predictive intelligence and alert systems:

```mermaid
flowchart TD
    subgraph IoT ["1. Industrial IoT Sensors"]
        T["Thermal Sensor (°C)"]
        V["Vibration Sensor (mm/s)"]
        P["Pressure Transducer (PSI)"]
    end

    subgraph Pipeline ["2. Data Ingestion & ML Pipeline"]
        DF["Pandas Ingestion Engine\n(machine_data.csv)"]
        Split["Feature Extraction: [temp, vibration, pressure]"]
        Model["Random Forest Classifier\n(model.pkl via Joblib)"]
        DF --> Split --> Model
    end

    subgraph Service ["3. Flask REST Microservice (Port 5000)"]
        API["POST /predict Endpoint"]
        CORS["Flask-CORS Middleware"]
        Eval["Inference & Confidence Scoring\n(model.predict + predict_proba)"]
        API --> CORS --> Eval
    end

    subgraph Output ["4. Decision & Alert Dispatch"]
        Safe["✅ Machine is Safe (Prediction: 0)\nLog Normal State"]
        Alert["⚠️ High Risk of Failure (Prediction: 1)\nTrigger Immediate Maintenance Alarm"]
    end

    T & V & P -->|JSON Payload| API
    Model -.->|Loaded by| Eval
    Eval -->|Confidence >= Threshold| Alert
    Eval -->|Normal Operating Metrics| Safe
```

---

## ✨ Key Features

| Feature | Details |
| :--- | :--- |
| ⚡ **Sub-10ms Inference** | High-throughput local scoring utilizing optimized serialized scikit-learn models. |
| 🌲 **Random Forest Core** | Ensemble learning leveraging multiple decision trees to mitigate overfitting and capture non-linear sensor correlations. |
| 📊 **Probabilistic Confidence** | Returns precise confidence percentages (`confidence: 98.42%`) using class probabilities. |
| 🌐 **CORS-Enabled REST API** | Pre-configured `flask_cors` headers allowing effortless cross-origin requests from React, Vue, or mobile dashboards. |
| 📈 **Historical Telemetry Dataset** | Trained on diverse operational sensor data simulating heavy machinery under varying load conditions. |
| 🚨 **Early Failure Detection** | Detects subtle sensor anomalies early before thermal runaways or bearing seizures happen. |

---

## 🌡 Sensor Telemetry Parameters

The model evaluates three critical physical dimensions of machine health:

| Metric | Normal Range | Failure Range | Industrial Significance |
| :--- | :---: | :---: | :--- |
| **Operating Temperature** (`temp`) | `60°C – 85°C` | `≥ 90°C` | Excess heat indicates friction, bearing wear, or coolant breakdown. |
| **Vibration Frequency** (`vibration`) | `20 – 50 mm/s` | `≥ 60 mm/s` | Mechanical misalignment, shaft imbalance, or loose mountings. |
| **System Pressure** (`pressure`) | `85 – 130 PSI` | `≥ 135 PSI` | Hydraulic blockage, valve failure, or fluid overpressurization. |

---

## 🧠 Machine Learning Pipeline

### 1. Training Setup
- **Algorithm:** `RandomForestClassifier()` from `sklearn.ensemble`
- **Features ($X$):** `temp`, `vibration`, `pressure`
- **Target ($y$):** `failure` (`0` = Safe, `1` = Failure)
- **Serialization:** Model persistence handled via `joblib.dump()` to `model.pkl`

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv('../dataset/machine_data.csv')
X = data[['temp', 'vibration', 'pressure']]
y = data['failure']

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)
joblib.dump(model, 'model.pkl')
```

### 2. Inference & Confidence Evaluation
```python
prediction = model.predict([[temp, vibration, pressure]])
prob = model.predict_proba([[temp, vibration, pressure]])
confidence = round(max(prob[0]) * 100, 2)
```

---

## 📡 REST API Specifications

The Flask service serves real-time predictions via lightweight JSON payloads:

### 1. Health Check
- **Endpoint:** `GET /`
- **Response:** `200 OK`
```text
✅ Predictive Maintenance API Running
```

### 2. Machine Failure Prediction
- **Endpoint:** `POST /predict`
- **Headers:** `Content-Type: application/json`
- **Sample Request:**
```json
{
  "temp": 92.5,
  "vibration": 65.0,
  "pressure": 138.0
}
```
- **Sample Response (`Failure Detected`):**
```json
{
  "prediction": 1,
  "result": "⚠️ High Risk of Failure",
  "confidence": 97.85
}
```
- **Sample Response (`Safe State`):**
```json
{
  "prediction": 0,
  "result": "✅ Machine is Safe",
  "confidence": 99.20
}
```

---

## 📂 Project Structure

```
predictive-maintenance-system/
├── backend/
│   ├── app.py              # Flask REST API server with /predict endpoint
│   ├── train_model.py      # Training script generating model.pkl
│   ├── model.py            # Model utility & feature definitions
│   ├── model.pkl           # Serialized Random Forest model
│   └── requirements.txt    # Python dependencies (Flask, scikit-learn, etc.)
├── dataset/
│   └── machine_data.csv    # Historical telemetry training data
└── frontend/               # UI dashboard integration layer
```

---

## 🚀 Getting Started

### Prerequisites
- Python `3.10+`
- `pip` package manager

### 1. Clone & Set Up Environment

```bash
# Clone the repository
git clone https://github.com/anish03-hub/predictive-maintenance-system.git
cd predictive-maintenance-system/backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Train Model (Optional)

If you modify `dataset/machine_data.csv` and wish to retrain:
```bash
python train_model.py
# Output: ✅ Model trained and saved as model.pkl
```

### 3. Launch Flask API

```bash
python app.py
```
The server will start on **`http://localhost:5000`**.

### 4. Test with cURL

```bash
curl -X POST http://localhost:5000/predict \
     -H "Content-Type: application/json" \
     -d '{"temp": 95, "vibration": 70, "pressure": 140}'
```

---

<div align="center">

## 👨‍💻 Author & Connect

**Anish Kumar Sah**  
*Java Developer | Spring Boot & REST APIs | B.Tech CSE @ Symbiosis Institute of Technology, Pune*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Anish%20Kumar%20Sah-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/anishsah)
[![Email](https://img.shields.io/badge/Email-sah42515%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:sah42515@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-anish03--hub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/anish03-hub)

<br>

<!-- Animated Waving Footer Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0284c7,50:d97706,100:0b132b&height=110&section=footer" alt="Footer Banner" width="100%"/>

<sub>Built with ❤️ using Python, scikit-learn, and Flask. Empowering industrial reliability through Machine Learning.</sub>

</div>
