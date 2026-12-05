<div align="center">
  <h1>🛡️ IAVD SOC Incident Analysis Dashboard</h1>
  <p><strong>Enterprise Threat Intelligence & Explainable AI (XAI)</strong></p>

  ![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
  ![Taipy](https://img.shields.io/badge/Taipy-4.x-FF4B4B?style=for-the-badge)
  ![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.5-F7931E?style=for-the-badge&logo=scikit-learn)
  ![SHAP](https://img.shields.io/badge/SHAP-Explainable_AI-00e5ff?style=for-the-badge)
</div>

---

## 📖 Project Overview
This project is a portfolio-grade, interactive SOC (Security Operations Center) Dashboard built for the **Intelligent Data Analysis and Visualization** university course. It reads large-scale Parquet datasets, processes cyber threat incidents, and visualizes both raw data and Machine Learning model predictions.

The application uses a **Random Forest Classifier** to predict incident severity/verdicts and leverages **SHAP (SHapley Additive exPlanations)** to provide full transparency into *why* the model made a specific decision.

## ✨ Key Features
* **Cyberpunk/SOC UI:** Deep navy backgrounds with glassmorphism KPI cards and neon accents.
* **Explainable AI (XAI):** Interactive SHAP bar charts showing feature impacts for any selected incident.
* **Interactive Data Table:** Searchable and filterable table of raw incidents.
* **Calendar Trend Analysis:** Smooth spline charts showing incident volume over time.
* **State Management:** Seamless dropdown selection updating charts in real-time without page reloads.

## 📸 Dashboard Preview

### Main Dashboard & KPIs
![Main Dashboard](./images/dashboard.png)
*Overview of the incident data table, KPI metrics, and ML explainability panel.*

### SHAP Explainability Chart
![SHAP Chart](./images/shap_chart.png)
*Visualizing how different features impact the Random Forest model's prediction for a specific sample.*

---

## 🛠️ Tech Stack
* **Framework:** Taipy GUI Builder (`tgb`)
* **ML & Data:** Scikit-Learn, Pandas, NumPy, PyArrow
* **Explainability:** SHAP
* **Visualization:** Plotly (Dark Mode, Neon Styling)
* **Dependency Management:** Poetry

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/SPBPU-Projects/IAVD-Course-Assignments.git
   cd assignment-1

2. **Install dependencies (Poetry required):**
   ```bash
   poetry install

3. **Data Placement:**
   Ensure your .parquet files are placed in the data/ directory. (Note: raw data files are ignored by Git due to size limits)

4. **Run the Dashboard:**
   ```bash
   poetry run python src/iavd_soc_dashboard/main.py


📂 Project Structure  
 ```text
assignment-1/
├── data/                  # Parquet datasets (Ignored by Git)
├── images/                # Screenshots for README
├── src/
│   └── iavd_soc_dashboard/
│       ├── main.py        # Taipy Dashboard Application
│       ├── ml_model.py    # Random Forest Training & SHAP generation
│       ├── rf_model.joblib
│       └── shap_data.joblib
├── pyproject.toml         # Poetry dependencies
└── README.md