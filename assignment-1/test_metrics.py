from src.data.loader import get_processed_data
from src.analytics.metrics import calculate_kpis, get_q1_card_flow, get_q2_noisy_rules, get_q3_risk_by_type, get_q4_handling_time, get_q5_sla_breach
import config

print("Loading data...")
df = get_processed_data()

print("\n--- KPIs ---")
print(calculate_kpis(df))

print("\n--- Q1: Card Flow (Last 3 weeks) ---")
print(get_q1_card_flow(df).tail(3))

print("\n--- Q2: Top 3 Noisy Rules ---")
print(get_q2_noisy_rules(df, top_n=3))

print("\n--- Q3: Top 3 Risk Types ---")
print(get_q3_risk_by_type(df, top_n=3))

print("\n--- Q4: Handling Times (Hours) ---")
print(get_q4_handling_time(df).head(3))

print("\n--- Q5: SLA Trend (Last 3 weeks) ---")
print(get_q5_sla_breach(df).tail(3))