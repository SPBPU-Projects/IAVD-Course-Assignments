import pandas as pd
from src.data.loader import get_processed_data
from src.analytics import metrics, charts

print("Loading data for the UI...")
df_raw = get_processed_data()
snapshot_date = df_raw['Создан'].max().strftime('%Y-%m-%d')

verdict_options = df_raw['Вердикт'].dropna().unique().tolist()
criticality_options = df_raw['Критичность'].dropna().unique().tolist()

def init_variables():
    return {
        "theme_mode": "dark",
        "snapshot_date": snapshot_date,
        "show_empty_state": False,
        "filter_date_from": df_raw['Создан'].min().date(),
        "filter_date_to": df_raw['Создан'].max().date(),
        "filter_verdict": verdict_options,
        "filter_criticality": criticality_options,
        "verdict_options": verdict_options,
        "criticality_options": criticality_options,
        "show_dialog": False,
        "selected_details": "",
        "kpi_total": "0", "kpi_open_queue": 0, "kpi_critical": "0", "kpi_sla_rate": "0%", "kpi_median_take": "0",
        "q1_fig": None, "q1_why": "", "q1_conclusion": "",
        "q2_fig": None, "q2_why": "", "q2_conclusion": "",
        "q3_fig": None, "q3_why": "", "q3_conclusion": "",
        "q4_fig": None, "q4_why": "", "q4_conclusion": "",
        "q5_fig": None, "q5_why": "", "q5_conclusion": "",
        "table_data": pd.DataFrame()
    }

def update_dashboard(state, df):
    if df.empty:
        state.show_empty_state = True
        return
    state.show_empty_state = False
    
    kpis = metrics.calculate_kpis(df)
    state.kpi_total = f"{kpis['total_cards']:,}"
    state.kpi_open_queue = kpis['open_queue']
    state.kpi_critical = f"{kpis['critical_cards']:,}"
    state.kpi_sla_rate = f"{kpis['sla_rate']:.1f}%"
    state.kpi_median_take = f"{kpis['median_take_time_hours']:.1f}"
    
    fig1, why1, con1 = charts.create_q1_chart(metrics.get_q1_card_flow(df))
    state.q1_fig, state.q1_why, state.q1_conclusion = fig1, why1, con1
    
    fig2, why2, con2 = charts.create_q2_chart(metrics.get_q2_noisy_rules(df))
    state.q2_fig, state.q2_why, state.q2_conclusion = fig2, why2, con2
    
    fig3, why3, con3 = charts.create_q3_chart(metrics.get_q3_risk_by_type(df))
    state.q3_fig, state.q3_why, state.q3_conclusion = fig3, why3, con3
    
    fig4, why4, con4 = charts.create_q4_chart(metrics.get_q4_handling_time(df))
    state.q4_fig, state.q4_why, state.q4_conclusion = fig4, why4, con4
    
    fig5, why5, con5 = charts.create_q5_chart(metrics.get_q5_sla_breach(df))
    state.q5_fig, state.q5_why, state.q5_conclusion = fig5, why5, con5
    
    cols_to_show = ['EntityId', 'Создан', 'Вердикт', 'Критичность', 'Наименование', 'Фаза реагирования']
    state.table_data = df[cols_to_show].head(500).copy()

def apply_filters(state):
    df_filtered = df_raw.copy()
    if state.filter_date_from and state.filter_date_to:
        start = pd.to_datetime(state.filter_date_from).tz_localize('UTC')
        end = pd.to_datetime(state.filter_date_to).tz_localize('UTC') + pd.Timedelta(days=1)
        df_filtered = df_filtered[(df_filtered['Создан'] >= start) & (df_filtered['Создан'] < end)]
    if state.filter_verdict:
        df_filtered = df_filtered[df_filtered['Вердикт'].isin(state.filter_verdict)]
    if state.filter_criticality:
        df_filtered = df_filtered[df_filtered['Критичность'].isin(state.filter_criticality)]
    update_dashboard(state, df_filtered)

def reset_filters(state):
    state.filter_date_from = df_raw['Создан'].min().date()
    state.filter_date_to = df_raw['Создан'].max().date()
    state.filter_verdict = verdict_options
    state.filter_criticality = criticality_options
    update_dashboard(state, df_raw)

def on_init(state):
    init_vals = init_variables()
    for key, val in init_vals.items():
        setattr(state, key, val)
    apply_filters(state)

def show_details(state, var_name, payload):
    if payload and 'index' in payload:
        idx = payload['index']
        if idx < len(state.table_data):
            row = state.table_data.iloc[idx]
            details = f"**Card ID:** {row['EntityId']}  \n**Created:** {row['Создан']}  \n**Verdict:** {row['Вердикт']}  \n**Criticality:** {row['Критичность']}  \n**Rule:** {row['Наименование']}  \n**Phase:** {row['Фаза реагирования']}"
            state.selected_details = details
            state.show_dialog = True

def close_dialog(state):
    state.show_dialog = False