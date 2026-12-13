import pandas as pd
import numpy as np
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent))
import config

def calculate_kpis(df: pd.DataFrame) -> dict:
    total_cards = len(df)
    open_phases = ['Новый', 'В работе', 'Ожидание']
    open_queue = df[df[config.COL_PHASE].isin(open_phases)].shape[0]
    critical_cards = df[df[config.COL_CRITICALITY] == 'Критическая'].shape[0]
    
    sla_valid = df[df[config.COL_SLA_VIOLATION].notna()]
    sla_rate = (sla_valid[config.COL_SLA_VIOLATION].sum() / len(sla_valid)) * 100 if len(sla_valid) > 0 else 0.0
    median_take_time_hours = df[config.COL_TIME_TO_TAKE].median() / 3600
    
    return {
        "total_cards": total_cards, "open_queue": open_queue,
        "critical_cards": critical_cards, "sla_rate": sla_rate,
        "median_take_time_hours": median_take_time_hours
    }

def get_q1_card_flow(df: pd.DataFrame, freq: str = 'W') -> pd.DataFrame:
    df = df.copy()
    df['Verdict_Group'] = df[config.COL_VERDICT].apply(
        lambda x: 'TP' if x == config.VERDICT_TP else ('FP' if x == config.VERDICT_FP else 'Other')
    )
    flow = df.set_index(config.COL_CREATED).groupby([
        pd.Grouper(freq=freq), 'Verdict_Group'
    ]).size().unstack(fill_value=0)
    return flow

def get_q2_noisy_rules(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    fp_df = df[df[config.COL_VERDICT] == config.VERDICT_FP]
    rule_counts = fp_df[config.COL_RULE_NAME].value_counts().head(top_n)
    return rule_counts.reset_index(name='FP_Count')

def get_q3_risk_by_type(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    high_risk = df[df[config.COL_CRITICALITY].isin(['Критическая', 'Высокая'])]
    risk_types = high_risk.groupby([config.COL_INCIDENT_TYPE, config.COL_CRITICALITY]).size().unstack(fill_value=0)
    risk_types['Total'] = risk_types.sum(axis=1)
    return risk_types.sort_values(by='Total', ascending=False).head(top_n)

def get_q4_handling_time(df: pd.DataFrame) -> pd.DataFrame:
    df_hours = df.copy()
    df_hours[config.COL_TIME_TO_TAKE] = df_hours[config.COL_TIME_TO_TAKE] / 3600
    df_hours[config.COL_RESOLUTION_TIME] = df_hours[config.COL_RESOLUTION_TIME] / 3600
    
    metrics = df_hours.groupby(config.COL_CRITICALITY)[[config.COL_TIME_TO_TAKE, config.COL_RESOLUTION_TIME]].agg(
        ['median', lambda x: x.quantile(0.9)]
    )
    metrics.columns = ['Take_Time_Median', 'Take_Time_P90', 'Resolution_Time_Median', 'Resolution_Time_P90']
    order = ['Критическая', 'Высокая', 'Средняя', 'Низкая', 'Отсутствует']
    return metrics.reindex([x for x in order if x in metrics.index])

def get_q5_sla_breach(df: pd.DataFrame, freq: str = 'W') -> pd.DataFrame:
    sla_df = df[df[config.COL_SLA_VIOLATION].notna()].copy()
    sla_trend = sla_df.set_index(config.COL_CREATED).groupby(pd.Grouper(freq=freq))[config.COL_SLA_VIOLATION].mean() * 100
    volume = df.set_index(config.COL_CREATED).groupby(pd.Grouper(freq=freq)).size()
    return pd.DataFrame({'SLA_Violation_Rate (%)': sla_trend, 'Card_Volume': volume}).dropna()