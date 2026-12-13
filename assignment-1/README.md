<div align="center">
  <h1>🛡️ IAVD SOC Incident Analysis Dashboard</h1>
  <p><strong>Interactive Business Intelligence (BI) Dashboard for SOC Incidents</strong></p>

  ![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
  ![Taipy](https://img.shields.io/badge/Taipy-4.x-FF4B4B?style=for-the-badge)
  ![Plotly](https://img.shields.io/badge/Plotly-Data_Visualization-3F4F75?style=for-the-badge&logo=plotly)
  ![Pandas](https://img.shields.io/badge/Pandas-Data_Processing-150458?style=for-the-badge&logo=pandas)
</div>

---

## 📖 Project Overview
This project is the first assignment for the **Intelligent Data Analysis and Visualization** course. It implements a fully interactive, enterprise-grade BI Dashboard to analyze 240,000+ SOC (Security Operations Center) incident cards.

The dashboard answers **5 practical questions** essential for SOC management, using dynamic KPIs, interactive filtering, and Plotly visualizations. It features a modern dark-mode UI with responsive KPI cards and a searchable incident queue.

## 📊 Key Analytical Questions (Q1 - Q5)
1. **Card Flow Dynamics:** Weekly volume of incidents, split into True Positives (TP), False Positives (FP), and Others.
2. **Noisy Rules:** Top-10 correlation rules generating the most False Positives (noise).
3. **Risk by Incident Type:** Which incident types carry the highest risk (Critical + High severity).
4. **Handling Times:** Median and P90 time-to-take and resolution time by criticality (using a log scale for long tails).
5. **SLA Breach vs. Volume:** How SLA violation rates correlate with spikes in incident volume over time.

## ✨ Features
* **Dynamic KPIs:** Total Cards, Open Queue, Critical Cards, SLA Violation Rate, and Median Take Time (all computed dynamically based on active filters).
* **Interactive Filters:** Filter by Date range, Verdict, and Criticality with Apply/Reset buttons.
* **Responsive Charts:** Fully interactive Plotly charts with unified hover tooltips and dark-mode styling.
* **Incident Queue:** A searchable, paginated data table. Clicking a row opens a detailed dialog.
* **Data Cleaning:** Automated handling of missing values and extreme time outliers (e.g., excluding >30 days for time-to-take).
* **Empty States:** Graceful handling when filters return zero results.

## 📸 Dashboard Preview

### Main Dashboard & KPIs
![Main Dashboard](./images/Screenshot%202026-12-14%20010116.png)
*Overview of KPI metrics, Card Flow Dynamics (Q1), and Noisy Rules (Q2).*

### Risk & Handling Times
![Risk and Times](./images/Screenshot%202026-12-14%20010144.png)
*Risk by Incident Type (Q3) and Handling Times on a log scale (Q4).*

---

## 🛠️ Tech Stack
* **Framework:** Taipy GUI Builder (`tgb`)
* **Data Processing:** Pandas, PyArrow
* **Visualization:** Plotly (Dark Mode)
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
   poetry run python app.py


📂 Project Structure  
 ```text
assignment-1/
├── data/                  # Parquet datasets (Ignored by Git)
├── images/                # Screenshots for README
├── src/
│   ├── data/              # Data loading and cleaning (loader.py)
│   ├── analytics/         # Metrics and Plotly chart generation (metrics.py, charts.py)
│   └── ui/                # Taipy pages and callbacks (pages.py, callbacks.py)
├── app.py                 # Main entry point
├── config.py              # Configuration and column names
├── styles.css             # Custom CSS (Dark/Light mode)
└── README.md