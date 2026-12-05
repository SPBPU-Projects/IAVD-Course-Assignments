import pandas as pd
import numpy as np
import plotly.graph_objects as go
import taipy.gui.builder as tgb
from taipy.gui import Gui
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import os
import threading
import time

# ==============================================================================
# 1. LOAD & PROCESS INFERENCE DATA
# ==============================================================================
print("Loading Inference Data...")
data_path = "data/MODEL_PREDICTIONS_target.parquet"
df = pd.read_parquet(data_path)

# Filter valid labels (0 = FP, 1 = Incident)
valid_df = df[df['y'].isin([0, 1])].copy()

# Calculate Metrics
y_true = valid_df['y']
y_pred = valid_df['y_pred']

acc = accuracy_score(y_true, y_pred)
prec = precision_score(y_true, y_pred)
rec = recall_score(y_true, y_pred)
f1 = f1_score(y_true, y_pred)

# Confusion Matrix
cm = confusion_matrix(y_true, y_pred)
tn, fp, fn, tp = cm.ravel()

# Prepare Table Data
df_display = valid_df[['incident_id', 'y', 'y_pred', 'y_pred_proba', 'risk_level', 'Вердикт']].head(100).copy()
df_display['y'] = df_display['y'].map({0: 'False Positive', 1: 'Incident'})
df_display['y_pred'] = df_display['y_pred'].map({0: 'Predicted FP', 1: 'Predicted Incident'})
df_display['y_pred_proba'] = df_display['y_pred_proba'].round(3)

# ==============================================================================
# 2. PLOTLY CHARTS
# ==============================================================================
def create_confusion_matrix_chart(cm):
    fig = go.Figure(data=go.Heatmap(
        z=cm,
        x=['Predicted FP (0)', 'Predicted Incident (1)'],
        y=['Actual FP (0)', 'Actual Incident (1)'],
        text=cm,
        texttemplate="%{text}",
        textfont={"size": 20, "color": "white"},
        colorscale=[[0, '#1e293b'], [1, '#00e5ff']],
        showscale=False
    ))
    fig.update_layout(
        title="Confusion Matrix",
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#e2e8f0'),
        height=350, margin=dict(l=40, r=20, t=50, b=40)
    )
    return fig

def create_proba_chart(df):
    fig = go.Figure()
    fig.add_trace(go.Histogram(
        x=df[df['y'] == 0]['y_pred_proba'], 
        name='Actual: FP', 
        marker_color='#ff3366', opacity=0.7, nbinsx=30
    ))
    fig.add_trace(go.Histogram(
        x=df[df['y'] == 1]['y_pred_proba'], 
        name='Actual: Incident', 
        marker_color='#00ffcc', opacity=0.7, nbinsx=30
    ))
    fig.update_layout(
        title="Model Confidence Distribution",
        barmode='overlay',
        xaxis_title="Probability of Incident (y_pred_proba)",
        yaxis_title="Count",
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#e2e8f0'),
        height=350, margin=dict(l=40, r=20, t=50, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    return fig

conf_matrix_fig = create_confusion_matrix_chart(cm)
proba_fig = create_proba_chart(valid_df)

# ==============================================================================
# 3. TAIPY UI
# ==============================================================================
card_style_base = "background: linear-gradient(145deg, #1e293b, #0f172a); border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 20px 0 rgba(0,0,0,0.5);"
title_style = "color: #94a3b8; font-size: 0.85rem; font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase;"
value_style = "color: #f8fafc; font-size: 2rem; font-weight: 800; margin-top: 0.5rem;"

with tgb.Page() as page:
    tgb.text("🧠 Model Inference Analysis Dashboard", class_name="h1", style="color: #f8fafc; font-weight: 800;")
    tgb.text("Evaluating Machine Learning Model Performance on SOC Incidents", style="color: #64748b; font-size: 1.1rem; margin-bottom: 2rem;")
    
    # KPI Cards
    with tgb.layout("1 1 1 1", gap="1.5rem", style="margin-bottom: 2rem;"):
        with tgb.part(style=f"{card_style_base} border-left: 4px solid #00e5ff;"):
            tgb.text("Accuracy", style=title_style)
            tgb.text(f"{acc*100:.1f}%", style=value_style)
        with tgb.part(style=f"{card_style_base} border-left: 4px solid #00ffcc;"):
            tgb.text("Precision", style=title_style)
            tgb.text(f"{prec*100:.1f}%", style=f"{value_style} color: #00ffcc;")
        with tgb.part(style=f"{card_style_base} border-left: 4px solid #ff3366;"):
            tgb.text("Recall", style=title_style)
            tgb.text(f"{rec*100:.1f}%", style=f"{value_style} color: #ff3366;")
        with tgb.part(style=f"{card_style_base} border-left: 4px solid #8b5cf6;"):
            tgb.text("F1-Score", style=title_style)
            tgb.text(f"{f1*100:.1f}%", style=value_style)

    # Charts & Table
    with tgb.layout("1 1", gap="2rem", style="margin-bottom: 2rem;"):
        with tgb.part(style=card_style_base):
            tgb.chart(figure="{conf_matrix_fig}")
        with tgb.part(style=card_style_base):
            tgb.chart(figure="{proba_fig}")

    # Data Table
    with tgb.part(style=f"{card_style_base} margin-top: 1rem;"):
        tgb.text("📄 Inference Log Sample", style="color: #e2e8f0; font-size: 1.2rem; margin-bottom: 1rem;")
        tgb.table(data="{df_display}", page_size=10, filter=True, height="400px")

# ==============================================================================
# 4. EXECUTION
# ==============================================================================
def open_chrome():
    time.sleep(1.5)
    os.system("start chrome http://127.0.0.1:5000")

if __name__ == "__main__":
    threading.Timer(1.5, open_chrome).start()
    gui = Gui(page=page)
    gui.run(title="Model Inference Dashboard", dark_mode=True, port=5000, use_reloader=False, run_browser=False)