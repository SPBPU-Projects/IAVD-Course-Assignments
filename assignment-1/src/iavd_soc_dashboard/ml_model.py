import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import shap
import os

def train_model():
    print("1. Loading data...")
    # مسیر فایل داده‌ها (از نسخه 1000 رکوردی برای تست سریع‌تر استفاده می‌کنیم)
    data_path = os.path.join("data", "iavd_1000_incidents_raw_target.parquet")
    
    if not os.path.exists(data_path):
        print(f"Error: File not found at {data_path}")
        return

    # خواندن داده‌ها
    df = pd.read_parquet(data_path)
    
    # طبق دیکشنری، ستون عددی verdict نسخه عددی هدف است
    target_column = "verdict" 
    
    if target_column not in df.columns:
        print(f"Error: Target column '{target_column}' not found.")
        return

    # 🛑 جلوگیری از نشت داده (Data Leakage)
    # ستون Вердикт (متنی) و Решение (نزدیک به هدف) باید از ویژگی‌ها حذف شوند
    cols_to_drop = [target_column, "Вердикт", "Решение"]
    
    # جدا کردن ویژگی‌ها (X) و هدف (y)
    # فقط ستون‌های عددی و بولی را برای مدل انتخاب می‌کنیم
    X = df.drop(columns=cols_to_drop, errors='ignore').select_dtypes(include=['number', 'bool'])
    y = df[target_column]

    # تقسیم داده به آموزش (80%) و تست (20%)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print(f"2. Training Random Forest model on {X.shape[1]} features...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # ارزیابی مدل
    y_pred = model.predict(X_test)
    print("\n--- Model Evaluation ---")
    print(classification_report(y_test, y_pred))

    # ذخیره مدل آموزش‌دیده
    model_path = "src/iavd_soc_dashboard/rf_model.joblib"
    joblib.dump(model, model_path)
    print(f"3. Model saved successfully at {model_path}")

    # محاسبه مقادیر SHAP برای توضیح‌پذیری
    print("4. Calculating SHAP values for explainability...")
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X_test)
    
    # ذخیره داده تست و مقادیر SHAP برای استفاده در داشبورد Taipy
    shap_data_path = "src/iavd_soc_dashboard/shap_data.joblib"
    joblib.dump((X_test, shap_values), shap_data_path)
    print(f"5. SHAP data saved successfully at {shap_data_path}")
    print("Process finished successfully!")

if __name__ == "__main__":
    train_model()