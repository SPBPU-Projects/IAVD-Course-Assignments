from src.data.loader import get_processed_data
from src.analytics import metrics, charts

print("Loading and cleaning data...")
df = get_processed_data()

print("\nGenerating charts and texts...")
fig1, why1, concl1 = charts.create_q1_chart(metrics.get_q1_card_flow(df))
fig2, why2, concl2 = charts.create_q2_chart(metrics.get_q2_noisy_rules(df))
fig3, why3, concl3 = charts.create_q3_chart(metrics.get_q3_risk_by_type(df))
fig4, why4, concl4 = charts.create_q4_chart(metrics.get_q4_handling_time(df))
fig5, why5, concl5 = charts.create_q5_chart(metrics.get_q5_sla_breach(df))

print("\n--- Q4 Check (Should no longer be in billions) ---")
print(metrics.get_q4_handling_time(df).head(3))

print("\n--- Russian Texts Check ---")
print("Q1:", why1[:50], "... |", concl1)
print("Q2:", why2[:50], "... |", concl2)
print("Q3:", why3[:50], "... |", concl3)
print("Q4:", why4[:50], "... |", concl4)
print("Q5:", why5[:50], "... |", concl5)

print("\nAll charts generated successfully!")