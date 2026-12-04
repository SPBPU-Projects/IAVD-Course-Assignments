import pandas as pd
import joblib
import plotly.graph_objects as go
import taipy.gui.builder as tgb
from taipy.gui import Gui
import os
import numpy as np
import threading
import time

# ==========================================
# 1. بارگذاری داده‌ها و مدل
# ==========================================
print("Loading model and data for the dashboard...")
model_path = "src/iavd_soc_dashboard/rf_model.joblib"
shap_data_path = "src/iavd_soc_dashboard/shap_data.joblib"
data_path = "data/iavd_1000_incidents_raw_target.parquet"

model = joblib.load(model_path)
X_test, shap_values = joblib.load(shap_data_path)
df_raw = pd.read_parquet(data_path)

# ==========================================
# 2. آماده‌سازی داده‌ها و شاخص‌های KPI
# ==========================================
df_display = df_raw.head(100).copy()
cols_to_show = ['EntityId', 'Дата', 'Вердикт', 'Критичность', 'Источник инцидента']
cols_to_show = [col for col in cols_to_show if col in df_display.columns]
df_display = df_display[cols_to_show].fillna("").astype(str)

# شاخص‌های کلیدی (KPI) - مقادیر به صورت داینامیک یا استاتیک برای نمایش
kpi_total_incidents = len(df_raw)
kpi_model_accuracy = "91.0%" 
kpi_features = len(X_test.columns)
kpi_avg_confidence = "95.2%" 

test_indices = [str(i) for i in range(len(X_test))]
selected_index = "0"

# ==========================================
# 3. توابع ساخت نمودارها (Plotly)
# ==========================================

# --- نمودار روند زمانی (Calendar) ---
def create_trend_chart():
    df_trend = df_raw.copy()
    df_trend['Дата'] = pd.to_datetime(df_trend['Дата'], errors='coerce')
    trend_df = df_trend['Дата'].dt.date.value_counts().reset_index()
    trend_df.columns = ['Date', 'Incident Count']
    trend_df = trend_df.sort_values(by='Date')

    fig = go.Figure(go.Scatter(
        x=trend_df['Date'], y=trend_df['Incident Count'],
        mode='lines+markers', 
        name='Incidents',
        line=dict(color='#00ffcc', width=3, shape='spline'), # خط نئونی سبز و منحنی
        marker=dict(size=7, color='#ffffff', line=dict(width=2, color='#00ffcc'))
    ))
    
    # استایل تم تاریک و حذف خطوط اضافی
    fig.update_layout(
        title=dict(text="📅 Incident Trend Over Time", font=dict(color='#e2e8f0')),
        xaxis_title="Date", 
        yaxis_title="Incidents",
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#a0aec0', size=12),
        margin=dict(l=40, r=20, t=50, b=40),
        height=300,
        hovermode="x unified",
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=False)
    )
    fig.update_traces(hovertemplate="<b>Date:</b> %{x}<br><b>Incidents:</b> %{y}<extra></extra>")
    return fig

# --- نمودار SHAP (توضیح‌پذیری) ---
def create_shap_chart(idx):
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
    
    # رنگ‌های نئونی: قرمز برای تاثیر مثبت، آبی برای تاثیر منفی
    colors = ['#ff3366' if val > 0 else '#00e5ff' for val in shap_df["SHAP Value"]]
    
    fig = go.Figure(go.Bar(
        x=shap_df["SHAP Value"],
        y=shap_df["Feature"],
        orientation='h',
        marker=dict(color=colors, line=dict(width=1, color='rgba(255,255,255,0.2)'))
    ))
    
    fig.update_layout(
        title=dict(text=f"🎯 Feature Impact (Sample {idx})", font=dict(color='#e2e8f0')),
        xaxis_title="SHAP Value (Impact on Model Output)",
        yaxis_title="",
        margin=dict(l=150, r=20, t=50, b=40),
        height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#a0aec0', size=12),
        xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=True, zerolinecolor='rgba(255,255,255,0.2)'),
        yaxis=dict(showgrid=False)
    )
    fig.update_traces(hovertemplate="<b>%{y}</b><br>Impact: %{x:.3f}<extra></extra>")
    
    confidence = max(prob) * 100
    text = f"Predicted Class: {pred} | Confidence: {confidence:.1f}%"
    return fig, text

# ==========================================
# 4. مقداردهی اولیه
# ==========================================
trend_fig = create_trend_chart()
shap_fig, prediction_text = create_shap_chart(0)

def update_dashboard(state):
    idx = int(state.selected_index)
    fig, text = create_shap_chart(idx)
    state.shap_fig = fig
    state.prediction_text = text

# ==========================================
# 5. رابط کاربری Taipy (UI)
# ==========================================
with tgb.Page() as page:
    # هدر داشبورد
    tgb.text("🛡️ SOC Incident Analysis Dashboard", class_name="h1")
    tgb.text("Interactive threat intelligence and ML explainability.", class_name="subtitle")
    
    # --- بخش 1: کارت‌های KPI ---
    # استفاده از layout 4 ستونه و استایل‌دهی سفارشی برای ظاهر سایبری
    with tgb.layout("1 1 1 1", gap="1rem", class_name="kpi-row", style="margin-bottom: 2rem;"):
        
        with tgb.part(style="background: linear-gradient(135deg, #1e293b, #0f172a); border-left: 4px solid #00e5ff; padding: 1rem; border-radius: 8px;"):
            tgb.text("TOTAL INCIDENTS", style="color: #a0aec0; font-size: 0.8rem; letter-spacing: 1px;")
            tgb.text("{kpi_total_incidents}", style="color: #ffffff; font-size: 1.8rem; font-weight: bold;")
            
        with tgb.part(style="background: linear-gradient(135deg, #1e293b, #0f172a); border-left: 4px solid #00ffcc; padding: 1rem; border-radius: 8px;"):
            tgb.text("MODEL ACCURACY", style="color: #a0aec0; font-size: 0.8rem; letter-spacing: 1px;")
            tgb.text("{kpi_model_accuracy}", style="color: #00ffcc; font-size: 1.8rem; font-weight: bold;")
            
        with tgb.part(style="background: linear-gradient(135deg, #1e293b, #0f172a); border-left: 4px solid #ff3366; padding: 1rem; border-radius: 8px;"):
            tgb.text("ACTIVE FEATURES", style="color: #a0aec0; font-size: 0.8rem; letter-spacing: 1px;")
            tgb.text("{kpi_features}", style="color: #ffffff; font-size: 1.8rem; font-weight: bold;")
            
        with tgb.part(style="background: linear-gradient(135deg, #1e293b, #0f172a); border-left: 4px solid #8b5cf6; padding: 1rem; border-radius: 8px;"):
            tgb.text("AVG CONFIDENCE", style="color: #a0aec0; font-size: 0.8rem; letter-spacing: 1px;")
            tgb.text("{kpi_avg_confidence}", style="color: #ffffff; font-size: 1.8rem; font-weight: bold;")

    # --- بخش 2: جدول و مدل ---
    with tgb.layout("1 1", gap="2rem"):
        
        # سمت چپ: جدول داده‌ها با قابلیت جستجو
        with tgb.part():
            tgb.text("📊 Incident Data Overview", class_name="h3")
            # filter=True به Taipy می‌گوید که فیلترهای جستجو را روی هدر ستون‌ها فعال کند
            tgb.table(data="{df_display}", page_size=10, height="500px", filter=True)
            
        # سمت راست: مدل و SHAP
        with tgb.part():
            tgb.text("🤖 ML Explainability (SHAP)", class_name="h3")
            
            with tgb.layout("1 1"):
                tgb.selector(
                    value="{selected_index}",
                    lov="{test_indices}",
                    label="Select Incident Sample",
                    on_change=update_dashboard,
                    dropdown=True,
                    width="100%"
                )
                # باکس نمایش پیش‌بینی
                with tgb.part(style="background-color: rgba(0, 229, 255, 0.1); border: 1px solid #00e5ff; padding: 10px; border-radius: 8px; text-align: center; margin-top: 20px;"):
                    tgb.text("{prediction_text}", style="margin: 0; color: #00e5ff; font-weight: bold;")
            
            # نمایش نمودار SHAP با پارامتر figure برای جلوگیری از هشدار
            tgb.chart(figure="{shap_fig}")

    # --- بخش 3: نمودار تقویم در پایین ---
    with tgb.part(style="margin-top: 2rem;"):
        tgb.chart(figure="{trend_fig}")

# ==========================================
# 6. اجرا
# ==========================================
def open_chrome():
    time.sleep(1.5)
    os.system("start chrome http://127.0.0.1:5000")

if __name__ == "__main__":
    threading.Timer(1.5, open_chrome).start()
    
    gui = Gui(page=page)
    gui.run(title="IAVD SOC Dashboard", dark_mode=True, port=5000, use_reloader=False, run_browser=False)