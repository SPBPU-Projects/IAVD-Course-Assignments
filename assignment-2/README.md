<div align="center">
  <h1>🧠 IAVD Model Inference Analysis Dashboard</h1>
  <p><strong>Evaluating Machine Learning Model Performance on SOC Incidents</strong></p>

  ![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
  ![Taipy](https://img.shields.io/badge/Taipy-4.x-FF4B4B?style=for-the-badge)
  ![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=for-the-badge&logo=plotly)
</div>

---

## 📖 Project Overview
This project is the second assignment for the **Intelligent Data Analysis and Visualization** university course. It focuses on **Model Inference Evaluation**. 

The application ingests a pre-trained model's inference log (`MODEL_PREDICTIONS_target.parquet`) and visualizes its performance against the actual ground truth (`y`). It provides a comprehensive overview of the model's accuracy, precision, recall, and F1-score, helping SOC analysts understand the model's reliability.

## 📊 Key Metrics Analysis
Based on the evaluation dataset, the model exhibits:
*   **High Recall (79.9%):** The model is highly sensitive and successfully catches the majority of true incidents (minimizing False Negatives).
*   **Lower Precision (34.2%):** This indicates a high rate of False Positives. In a real-world SOC, this is a common trade-off where analysts prefer to investigate false alarms rather than miss a real attack.
*   **F1-Score (47.9%):** The harmonic mean of precision and recall.

## ✨ Dashboard Features
*   **KPI Cards:** Instantly view Accuracy, Precision, Recall, and F1-Score.
*   **Confusion Matrix:** A neon heatmap visualizing True Positives, True Negatives, False Positives, and False Negatives.
*   **Confidence Distribution:** An overlaid histogram showing the model's predicted probabilities (`y_pred_proba`) separated by actual class (FP vs. Incident). This helps identify if the model is overconfident or underconfident.
*   **Inference Log:** A searchable, filterable data table showing individual predictions alongside risk levels.

## 📸 Dashboard Preview
![Inference Dashboard](./images/dashboard2.png)
*Evaluation dashboard showing KPIs, Confusion Matrix, Confidence Distribution, and the Inference Log.*

---

## 🛠️ Tech Stack
*   **Framework:** Taipy GUI Builder (`tgb`)
*   **Data Processing:** Pandas, PyArrow
*   **Visualization:** Plotly (Dark Mode, Neon Styling)
*   **Metrics:** Scikit-Learn
*   **Dependency Management:** Poetry

## 🚀 Installation & Usage

1. **Navigate to the project directory:**
   ```bash
   cd assignment-2

2. **Install dependencies:**
   ```bash
   poetry install

3. **Run the Dashboard:**
   ```bash
   poetry run python src/iavd_inference_dashboard/main.py

📂 Project Structure
```text
assignment-2/
├── data/                        # Parquet datasets (Ignored by Git)
├── images/                      
├── src/
│   └── iavd_inference_dashboard/
│       └── main.py              # Taipy Inference Dashboard Application
├── pyproject.toml               # Poetry dependencies
└── README.md