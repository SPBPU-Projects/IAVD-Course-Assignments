import pandas as pd
from pathlib import Path

# تنظیم مسیر نسبی
base_dir = Path(__file__).resolve().parent
data_path = base_dir / "data" / "iavd_incidents_raw_target.parquet"

if not data_path.exists():
    print(f"ERROR: File not found at {data_path}")
    exit(1)

print("Loading dataset...")
df = pd.read_parquet(data_path)

print(f"\n--- SHAPE ---")
print(f"Rows: {len(df)}, Columns: {len(df.columns)}")

print(f"\n--- DTYPES (Data Types) ---")
print(df.dtypes)

# ستون‌های کلیدی که در سوالات به آن‌ها نیاز داریم
cols_to_check = [
    'Вердикт', 
    'Наименование', 
    'Тип инцидента', 
    'Критичность', 
    'Период взятия в работу', 
    'Время Решения', 
    'Время решения', 
    'SLA просрочен (взятие в работу)', 
    'Фаза реагирования',
    'Создан',
    'Дата'
]

print("\n--- TOP VALUES & SAMPLES ---")
for col in cols_to_check:
    if col in df.columns:
        print(f"\n[Column: {col}]")
        print(f"Data Type: {df[col].dtype}")
        
        # نمایش مقادیر منحصربه‌فرد برای ستون‌های متنی/طبقه‌بندی
        if df[col].dtype == 'object' or df[col].dtype == 'bool':
            print(f"Top 5 Values (value_counts):")
            print(df[col].value_counts(dropna=False).head(5))
            print(f"Sample raw values: {df[col].dropna().head(3).tolist()}")
            
        # نمایش نمونه برای ستون‌های عددی
        elif pd.api.types.is_numeric_dtype(df[col]):
            print(f"Min: {df[col].min()}, Max: {df[col].max()}, Median: {df[col].median()}")
            print(f"Sample: {df[col].dropna().head(3).tolist()}")
    else:
        print(f"\n[WARNING] Column '{col}' NOT FOUND in dataset!")

# بررسی مقادیر چندگانه برای ستون نام‌ها
print("\n--- MULTI-VALUE CHECK ('Наименование' containing '~~||~~') ---")
if 'Наименование' in df.columns:
    multi_val_count = df['Наименование'].astype(str).str.contains('~~\|\|~~').sum()
    print(f"Rows with '~~||~~' in 'Наименование': {multi_val_count}")