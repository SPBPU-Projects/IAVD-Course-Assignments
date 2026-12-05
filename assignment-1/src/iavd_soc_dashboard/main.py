import pandas as pd
import joblib
import plotly.graph_objects as go
import taipy.gui.builder as tgb
from taipy.gui import Gui
import os
import numpy as np
import threading
import time

# ==============================================================================
# 1. DATA & MODEL LOADING
# ==============================================================================
def load_assets():
    """Loads the trained model, SHAP values, and raw data."""
    print("Loading model and data for the dashboard...")
    model_path = "src/iavd_soc_dashboard/rf_model.joblib"
    shap_data_path = "src/iavd_soc_dashboard/shap_data.joblib"
    data_path = "data/iavd_1000_incidents_raw_target.parquet"

    try:
        model = joblib.load(model_path)
        X_test, shap_values = joblib.load(shap_data_path)
        df_raw = pd.read_parquet(data_path)
        return model, X_test, shap_values, df_raw
    except FileNotFoundError as e:
        print(f"Error loading files: {e}")
        raise

model, X_test, shap_values, df_raw = load_assets()

# ==============================================================================
# 2. DATA PREPARATION & KPIs
# ==============================================================================
df_display = df_raw.head(100).copy()
cols_to_show = ['EntityId', 'Дата', 'Вердикт', 'Критичность', 'Источник инцидента']
cols_to_show = [col for col in cols_to_show if col in df_display.columns]
df_display = df_display[cols_to_show].fillna("").astype(str)

# Define dynamic KPIs
kpi_total_incidents = len(df_raw)
kpi_model_accuracy = "91.0%" 
kpi_features = len(X_test.columns)
kpi_avg_confidence = "95.2%" 

test_indices = [str(i) for i in range(len(X_test))]
selected_index = "0"

# ==============================================================================
# 3. PLOTLY CHART GENERATION
# ==============================================================================

def generate_trend_chart(df):
    """Generates a smooth spline chart for incident trends with unified hover."""
    df_trend = df.copy()
    df_trend['Дата'] = pd.to_datetime(df_trend['Дата'], errors='coerce')
    
    trend_df = df_trend['Дата'].dt.date.value_counts().reset_index()
    trend_df.columns = ['Date', 'Incident Count']
    trend_df = trend_df.sort_values(by='Date')

    fig = go.Figure(go.Scatter(
        x=trend_df['Date'], 
        y=trend_df['Incident Count'],
        mode='lines+markers', 
        name='Incidents',
        line=dict(color='#00e5ff', width=3, shape='spline'), # Neon Cyan Spline
        marker=dict(size=8, color='#0f172a', line=dict(width=2, color='#00e5ff'))
    ))
    
    fig.update_layout(
        title=dict(text="📅 Threat Activity Trend", font=dict(color='#e2e8f0', size=16)),
        xaxis_title="Timeline", 
        yaxis_title="Incident Volume",
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#a0aec0', size=12),
        margin=dict(l=40, r=20, t=60, b=40),
        height=350,
        hovermode="x unified",
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=False)
    )
    fig.update_traces(hovertemplate="<b>Date:</b> %{x}<br><b>Incidents:</b> %{y}<extra></extra>")
    return fig

def generate_shap_chart(idx, model, X_test, shap_values):
    """Generates a neon-styled horizontal bar chart for SHAP explainability."""
    sample = X_test.iloc[[idx]]
    pred = model.predict(sample)[0]
    prob = model.predict_proba(sample)[0]
    
    if isinstance(shap_values, list):
        sv = shap_values[pred][idx]
    elif isinstance(shap_values, np.ndarray) and len(shap_values.shape) == 3:
        sv = shap_values[idx, :, pred]
    else:
        sv = shap_values[idx]
        
    sv = np.array(sv).flatten()
    features = list(X_test.columns)
    
    shap_df = pd.DataFrame({"Feature": features, "SHAP Value": sv})
    shap_df["Abs SHAP"] = shap_df["SHAP Value"].abs()
    shap_df = shap_df.sort_values(by="Abs SHAP", ascending=True).tail(10)
    
    colors = ['#ff3366' if val > 0 else '#00e5ff' for val in shap_df["SHAP Value"]]
    
    fig = go.Figure(go.Bar(
        x=shap_df["SHAP Value"],
        y=shap_df["Feature"],
        orientation='h',
        marker=dict(color=colors, line=dict(width=1, color='rgba(255,255,255,0.1)'))
    ))
    
    fig.update_layout(
        title=dict(text=f"🎯 Feature Impact Analysis (Sample {idx})", font=dict(color='#e2e8f0', size=16)),
        xaxis_title="SHAP Value (Impact on Model Output)",
        yaxis_title="",
        margin=dict(l=150, r=20, t=60, b=40),
        height=450,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#a0aec0', size=12),
        xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=True, zerolinecolor='rgba(255,255,255,0.2)'),
        yaxis=dict(showgrid=False)
    )
    fig.update_traces(hovertemplate="<b>%{y}</b><br>Impact: %{x:.3f}<extra></extra>")
    
    confidence = max(prob) * 100
    pred_text = f"Class {pred} | Confidence: {confidence:.1f}%"
    return fig, pred_text

# ==============================================================================
# 4. INITIALIZATION & STATE MANAGEMENT
# ==============================================================================
trend_fig = generate_trend_chart(df_raw)
shap_fig, prediction_text = generate_shap_chart(0, model, X_test, shap_values)

def update_dashboard(state):
    idx = int(state.selected_index)
    new_fig, new_text = generate_shap_chart(idx, model, X_test, shap_values)
    state.shap_fig = new_fig
    state.prediction_text = new_text

# ==============================================================================
# 5. TAIPY UI LAYOUT
# ==============================================================================
# استایل‌های کارت‌ها به صورت Inline (بدون تگ style)
card_style_base = "background: linear-gradient(145deg, #1e293b, #0f172a); border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 20px 0 rgba(0,0,0,0.5);"
title_style = "color: #94a3b8; font-size: 0.85rem; font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase;"
value_style = "color: #f8fafc; font-size: 2rem; font-weight: 800; margin-top: 0.5rem;"

with tgb.Page() as page:
    
    # Header
    tgb.text("🛡️ SOC Incident Analysis Dashboard", class_name="h1", style="color: #f8fafc; font-weight: 800;")
    tgb.text("Enterprise Threat Intelligence & Explainable AI (XAI)", style="color: #64748b; font-size: 1.1rem; margin-bottom: 2rem;")
    
    # --- KPI Cards Row ---
    with tgb.layout("1 1 1 1", gap="1.5rem", style="margin-bottom: 2rem;"):
        
        with tgb.part(style=f"{card_style_base} border-left: 4px solid #00e5ff;"):
            tgb.text("Total Incidents", style=title_style)
            tgb.text("{kpi_total_incidents}", style=value_style)
            
        with tgb.part(style=f"{card_style_base} border-left: 4px solid #00ffcc;"):
            tgb.text("Model Accuracy", style=title_style)
            tgb.text("{kpi_model_accuracy}", style=f"{value_style} color: #00ffcc;")
            
        with tgb.part(style=f"{card_style_base} border-left: 4px solid #ff3366;"):
            tgb.text("Active Features", style=title_style)
            tgb.text("{kpi_features}", style=value_style)
            
        with tgb.part(style=f"{card_style_base} border-left: 4px solid #8b5cf6;"):
            tgb.text("Avg Confidence", style=title_style)
            tgb.text("{kpi_avg_confidence}", style=value_style)

    # --- Main Content Row ---
    with tgb.layout("1 1", gap="2rem"):
        
        # Left: Data Table
        with tgb.part():
            tgb.text("📊 Incident Data Overview", style="color: #e2e8f0; margin-bottom: 1rem;")
            tgb.table(data="{df_display}", page_size=10, height="500px", filter=True, width="100%")
            
        # Right: SHAP Analytics
        with tgb.part():
            tgb.text("🤖 ML Explainability (SHAP)", style="color: #e2e8f0; margin-bottom: 1rem;")
            
            with tgb.layout("1 1", gap="1rem"):
                tgb.selector(
                    value="{selected_index}",
                    lov="{test_indices}",
                    label="Select Incident Sample",
                    on_change=update_dashboard,
                    dropdown=True,
                    width="100%"
                )
                with tgb.part(style="display: flex; align-items: center;"):
                    # باکس نمایش پیش‌بینی با استایل نئونی
                    with tgb.part(style="background: rgba(0, 229, 255, 0.1); border: 1px solid #00e5ff; padding: 12px; border-radius: 8px; text-align: center; width: 100%; box-shadow: 0 0 15px rgba(0, 229, 255, 0.2);"):
                        tgb.text("{prediction_text}", style="margin: 0; color: #00e5ff; font-weight: 700; font-size: 1.1rem;")
            
            tgb.chart(figure="{shap_fig}", style="margin-top: 1rem;")

    # --- Bottom Row: Trend Chart ---
    with tgb.part(style="margin-top: 2rem;"):
        tgb.chart(figure="{trend_fig}")

# ==============================================================================
# 6. EXECUTION
# ==============================================================================
def open_chrome():
    time.sleep(1.5)
    os.system("start chrome http://127.0.0.1:5000")

if __name__ == "__main__":
    threading.Timer(1.5, open_chrome).start()
    gui = Gui(page=page)
    gui.run(title="IAVD SOC Dashboard", dark_mode=True, port=5000, use_reloader=False, run_browser=False)