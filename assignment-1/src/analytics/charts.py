import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import config

LAYOUT_TEMPLATE = dict(
    paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#e2e8f0', size=12), margin=dict(l=40, r=20, t=50, b=40),
    hovermode="x unified"
)

def create_q1_chart(flow_df: pd.DataFrame) -> tuple[go.Figure, str, str]:
    fig = go.Figure()
    colors = {'FP': config.COLOR_FP, 'TP': config.COLOR_TP, 'Other': config.COLOR_OTHER}
    for col in ['FP', 'TP', 'Other']:
        if col in flow_df.columns:
            fig.add_trace(go.Bar(x=flow_df.index, y=flow_df[col], name=col, marker_color=colors.get(col, '#ccc')))
    fig.update_layout(title="Q1: Динамика потока карточек (TP/FP/Другие)", barmode='stack', **LAYOUT_TEMPLATE)
    why = "Почему этот график: Столбчатая диаграмма с накоплением позволяет увидеть общий объем карточек за каждую неделю и одновременно оценить долю ложных срабатываний (FP) в этом объеме."
    if len(flow_df) > 0:
        last_week = flow_df.iloc[-1]
        total = last_week.sum()
        fp_share = (last_week.get('FP', 0) / total) * 100 if total > 0 else 0
        conclusion = f"Вывод: На последней неделе зафиксировано {int(total)} карточек, из которых {fp_share:.1f}% составляют ложные срабатывания (FP)."
    else:
        conclusion = "Вывод: Недостаточно данных для анализа."
    return fig, why, conclusion

def create_q2_chart(noisy_df: pd.DataFrame) -> tuple[go.Figure, str, str]:
    fig = go.Figure(go.Bar(x=noisy_df['FP_Count'], y=noisy_df[config.COL_RULE_NAME], orientation='h', marker_color=config.COLOR_FP))
    fig.update_layout(title="Q2: Топ-10 правил-генераторов ложных срабатываний (FP)", xaxis_title="Количество FP", yaxis_title="", **LAYOUT_TEMPLATE)
    why = "Почему этот график: Горизонтальная диаграмма лучше всего подходит для отображения длинных названий правил корреляции, а сортировка по убыванию сразу показывает главные источники шума."
    if len(noisy_df) > 0:
        top_rule = noisy_df.iloc[0]
        total_fp = noisy_df['FP_Count'].sum()
        top_share = (top_rule['FP_Count'] / total_fp) * 100
        conclusion = f"Вывод: Правило '{top_rule[config.COL_RULE_NAME]}' создает больше всего шума ({int(top_rule['FP_Count'])} FP), что составляет {top_share:.1f}% от топ-10."
    else:
        conclusion = "Вывод: Нет данных."
    return fig, why, conclusion

def create_q3_chart(risk_df: pd.DataFrame) -> tuple[go.Figure, str, str]:
    fig = go.Figure()
    colors = {'Критическая': config.COLOR_CRITICAL, 'Высокая': config.COLOR_HIGH}
    for col in ['Критическая', 'Высокая']:
        if col in risk_df.columns:
            fig.add_trace(go.Bar(x=risk_df.index, y=risk_df[col], name=col, marker_color=colors.get(col)))
    fig.update_layout(title="Q3: Топ-10 типов инцидентов по уровню риска", barmode='stack', xaxis_tickangle=-45, **LAYOUT_TEMPLATE)
    why = "Почему этот график: Вертикальные столбцы с накоплением показывают, какие типы инцидентов чаще всего имеют высокую и критическую степень опасности."
    if len(risk_df) > 0:
        top_type = risk_df.index[0]
        top_total = int(risk_df.iloc[0]['Total'])
        conclusion = f"Вывод: Наибольшую угрозу представляет '{top_type}', так как у него больше всего карточек с высоким/критическим риском ({top_total} шт.)."
    else:
        conclusion = "Вывод: Нет данных."
    return fig, why, conclusion

def create_q4_chart(metrics_df: pd.DataFrame) -> tuple[go.Figure, str, str]:
    fig = go.Figure()
    if 'Take_Time_Median' in metrics_df.columns:
        fig.add_trace(go.Bar(name='Медиана (Взятие в работу)', x=metrics_df.index, y=metrics_df['Take_Time_Median'], marker_color='#3b82f6'))
    if 'Take_Time_P90' in metrics_df.columns:
        fig.add_trace(go.Bar(name='P90 (Взятие в работу)', x=metrics_df.index, y=metrics_df['Take_Time_P90'], marker_color='#93c5fd'))
    if 'Resolution_Time_Median' in metrics_df.columns:
        fig.add_trace(go.Bar(name='Медиана (Решение)', x=metrics_df.index, y=metrics_df['Resolution_Time_Median'], marker_color='#10b981'))
    fig.update_layout(title="Q4: Время обработки карточек по критичности (часы, лог-шкала)", barmode='group', yaxis_type="log", yaxis_title="Часы", **LAYOUT_TEMPLATE)
    why = "Почему этот график: Время обработки имеет длинный хвост. Логарифмическая шкала позволяет видеть и типичные значения, и экстремальные задержки (P90)."
    if 'Критическая' in metrics_df.index:
        crit_median = metrics_df.loc['Критическая', 'Take_Time_Median']
        crit_p90 = metrics_df.loc['Критическая', 'Take_Time_P90']
        conclusion = f"Вывод: Медианное время взятия в работу критического инцидента составляет {crit_median:.1f} ч., но в 10% случаев оно превышает {crit_p90:.1f} ч."
    else:
        conclusion = "Вывод: Недостаточно данных."
    return fig, why, conclusion

def create_q5_chart(sla_df: pd.DataFrame) -> tuple[go.Figure, str, str]:
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Bar(x=sla_df.index, y=sla_df['Card_Volume'], name="Объем карточек", marker_color='#64748b', opacity=0.5), secondary_y=False)
    fig.add_trace(go.Scatter(x=sla_df.index, y=sla_df['SLA_Violation_Rate (%)'], name="Нарушение SLA (%)", mode='lines+markers', line=dict(color=config.COLOR_FP, width=3)), secondary_y=True)
    fig.update_layout(title="Q5: Динамика нарушений SLA на фоне объема инцидентов", **LAYOUT_TEMPLATE)
    fig.update_yaxes(title_text="Кол-во карточек", secondary_y=False)
    fig.update_yaxes(title_text="Нарушение SLA (%)", secondary_y=True, range=[0, 100])
    why = "Почему этот график: Комбинированный график позволяет визуально сопоставить пики нагрузки с процентом просроченных SLA."
    if len(sla_df) > 0:
        max_sla_week = sla_df['SLA_Violation_Rate (%)'].idxmax()
        max_sla_val = sla_df['SLA_Violation_Rate (%)'].max()
        conclusion = f"Вывод: Пик нарушений SLA пришелся на период {max_sla_week.strftime('%Y-%m-%d')} и составил {max_sla_val:.1f}%."
    else:
        conclusion = "Вывод: Нет данных."
    return fig, why, conclusion