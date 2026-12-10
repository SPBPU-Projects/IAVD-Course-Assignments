<div align="center">
  <h1>🎓 IAVD Course Assignments</h1>
  <p><strong>Intelligent Data Analysis & Visualization</strong></p>
  <p>A collection of data science, machine learning, and interactive dashboard projects.</p>

  ![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
  ![Taipy](https://img.shields.io/badge/Taipy-4.x-FF4B4B?style=flat-square)
  ![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.5-F7931E?style=flat-square&logo=scikit-learn)
  ![LightGBM](https://img.shields.io/badge/LightGBM-ML_Model-2C8EBB?style=flat-square)
  ![SHAP](https://img.shields.io/badge/SHAP-Explainable_AI-00e5ff?style=flat-square)
  ![Poetry](https://img.shields.io/badge/Poetry-Dependency_Management-60A5FA?style=flat-square&logo=poetry)
</div>

---

## 📂 Repository Structure

This repository is organized into separate folders for each course assignment. Each folder contains its own source code, datasets, and a dedicated `README.md` with specific instructions.

| Folder | Project Name | Description | Status |
| :--- | :--- | :--- | :---: |
| 📁 [**`assignment-1`**](./assignment-1/) | 🛡️ **SOC Dashboard** | Enterprise Threat Intelligence Dashboard with Random Forest & Explainable AI (SHAP). | ✅ Completed |
| 📁 [**`assignment-2`**](./assignment-2/) | 🧠 **Model Inference** | Evaluation Dashboard for Machine Learning Model (Confusion Matrix, Probabilities). | ✅ Completed |
| 📁 [**`assignment-3`**](./assignment-3/) | 🤖 **Model Advisor (XAI)** | Interactive XAI prototype with SHAP waterfall plots for SOC incident analysis (Team 8). | ✅ Completed |

---

## 🚀 Quick Start

All projects are built using **Python 3.11** and managed with **Poetry**. To run any assignment locally:

1. **Navigate to the specific assignment folder:**
   ```bash
   cd assignment-1  # or assignment-2, assignment-3

2. **Install the required dependencies:**
   ```bash
   poetry install

3. **Run the application (Taipy dashboard):**
   ```bash
   # Example for Assignment 1:
   poetry run python src/iavd_soc_dashboard/main.py
   # Check individual READMEs for the exact run commands.