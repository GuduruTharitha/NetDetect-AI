
# 🌐 NetDetect AI

An intelligent network fault classification and connectivity
monitoring system that combines machine learning, network
diagnostics and rule-based troubleshooting recommendations.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red)
![Machine Learning](https://img.shields.io/badge/ML-Random_Forest-green)
![Status](https://img.shields.io/badge/Status-Deployed-brightgreen)

## 🌍 Live Demo

[Launch NetDetect AI](https://tharitha-netdetect-ai.streamlit.app)

## 📌 Problem Statement

Network connectivity problems can arise from high latency,
packet loss, DNS failures and network congestion.

NetDetect AI analyzes network performance measurements,
classifies potential faults and provides actionable
troubleshooting recommendations through an interactive dashboard.

## ✨ Key Features

- Machine learning-based network fault classification
- Local network connectivity monitoring
- ICMP, DNS and TCP connectivity diagnostics
- Multiple monitoring rounds and CSV export
- Interactive network performance dashboard
- Comparison of four machine learning algorithms
- Rule-based fault prioritization
- Possible causes and troubleshooting recommendations
- Downloadable network diagnosis reports
- Manual input and predefined network scenarios

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Streamlit | Interactive web application |
| Joblib | Model serialization |
| ICMP, DNS and TCP | Network diagnostics |

## 📊 Dataset

The project uses a balanced synthetic dataset containing
1,500 network records across five network status classes.

| Network Status | Records |
|---|---:|
| Normal Network | 300 |
| High Latency | 300 |
| Packet Loss | 300 |
| DNS Failure | 300 |
| Network Congestion | 300 |
| Total | 1500 |

### Input Features

1. Latency (ms)
2. Packet Loss (%)
3. Jitter (ms)
4. DNS Response Time (ms)
5. DNS Success Rate (%)
6. Download Speed (Mbps)
7. Upload Speed (Mbps)

### Dataset Split

- Training records: 1200 (80%)
- Testing records: 300 (20%)

## 🤖 Machine Learning Model Comparison

Five-fold cross-validation was performed on the training data.

| Algorithm | Mean CV Accuracy |
|---|---:|
| Random Forest | 98.67% |
| Decision Tree | 97.75% |
| Support Vector Machine | 97.17% |
| Logistic Regression | 97.00% |

Random Forest was selected as the best-performing model.

## 📈 Model Evaluation

Results on the held-out synthetic test dataset:

| Metric | Result |
|---|---:|
| Test Accuracy | 98.67% |
| Precision (Macro) | 0.9875 |
| Recall (Macro) | 0.9867 |
| F1 Score (Macro) | 0.9867 |
| Correct Predictions | 296 |
| Incorrect Predictions | 4 |

### Confusion Matrix

![Confusion Matrix](visualizations/confusion_matrix.png)

### Model Comparison

![Model Comparison](visualizations/model_comparison.png)

### Correlation Heatmap

![Correlation Heatmap](visualizations/correlation_heatmap.png)

## ⚙️ System Workflow

```mermaid
flowchart TD
    A[Network Measurements or Sample Inputs] --> B[Data Validation]
    B --> C[Preprocessing Pipeline]
    C --> D[Random Forest Model]
    D --> E[Network Fault Classification]
    E --> F[Rule-Based Troubleshooting]
    F --> G[Interactive Dashboard]
    G --> H[Downloadable Diagnosis Report]
```

## 📂 Project Structure

```text
NetDetect_AI/
├── .streamlit/
│   └── config.toml
├── dataset/
│   ├── network_data.csv
│   └── processed/
├── models/
├── visualizations/
├── app.py
├── generate_dataset.py
├── network_features.py
├── network_monitor.py
├── live_monitor.py
├── preprocess_data.py
├── eda_analysis.py
├── train_model.py
├── compare_models.py
├── evaluate_model.py
├── fault_predictor.py
├── troubleshooting.py
├── diagnosis_dashboard.py
├── test_setup.py
├── requirements.txt
└── README.md
```

## 🚀 Run Locally

Clone the repository:

```bash
git clone https://github.com/GuduruTharitha/NetDetect-AI.git
cd NetDetect-AI
```

Create a virtual environment on Windows with Python 3.14:

```powershell
py -3.14 -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run the application:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### Collect Local Network Measurements

Run on your own Windows computer:

```powershell
.\.venv\Scripts\python.exe network_monitor.py
```

For multiple monitoring rounds:

```powershell
.\.venv\Scripts\python.exe live_monitor.py
```

Upload the generated `dataset/live_session_data.csv`
in the Network Monitoring tab.

## 🔒 Privacy and Limitations

- The machine learning model is trained on synthetic data.
- Reported accuracy does not establish real-world fault
  detection accuracy.
- Model scores are not verified diagnostic confidence.
- Troubleshooting suggestions are possible causes and
  recommended actions, not confirmed root causes.
- ICMP failure alone does not establish internet failure.
- Bandwidth measurements must be supplied separately.
- The hosted dashboard does not directly monitor the
  visitor's Wi-Fi network.
- Personal monitoring records are excluded from GitHub.

## 🔮 Future Enhancements

- Training with labelled real-world network datasets
- Automated bandwidth measurement
- Historical network performance analysis
- Network anomaly detection
- Predictive fault alerts

## 👩‍💻 Developer

**Guduru Tharitha**

B.Tech - Computer Science and Engineering (AI & ML)

KIIT University

[GitHub Profile](https://github.com/GuduruTharitha)

---

## 📸 Application Screenshots

### NetDetect AI Dashboard

![Homepage](screenshots/homepage.png)

### AI Network Fault Prediction

![Fault Prediction](screenshots/prediction.png)

### Intelligent Troubleshooting

![Troubleshooting](screenshots/troubleshooting.png)

### Network Monitoring

![Network Monitoring](screenshots/monitoring.png)

### Machine Learning Performance

![Model Performance](screenshots/model_performance.png)

### Confusion Matrix

![Confusion Matrix](screenshots/confusion_matrix.png)

Developed as a practical portfolio project integrating
Machine Learning, Computer Networks and Software Development.
