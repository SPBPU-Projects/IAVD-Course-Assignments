import taipy.gui.builder as tgb

def get_page():
    with tgb.Page() as page:
        with tgb.part(class_name="{theme_mode}"):
            
            # هدر
            with tgb.layout("4 1"):
                with tgb.part():
                    tgb.text("🛡️ SOC Incident Analysis Dashboard", class_name="h1")
                    tgb.text("Data Snapshot Date: {snapshot_date}", class_name="subtitle")
                with tgb.part():
                    tgb.toggle(value="{theme_mode}", lov=["dark", "light"], label="Theme Mode")

            # فیلترها
            with tgb.part(class_name="filter-panel"):
                with tgb.layout("1 1 1 1 1", gap="1rem"):
                    tgb.date(value="{filter_date_from}", label="From Date")
                    tgb.date(value="{filter_date_to}", label="To Date")
                    tgb.selector(value="{filter_verdict}", lov="{verdict_options}", multiple=True, label="Verdict", height="120px")
                    tgb.selector(value="{filter_criticality}", lov="{criticality_options}", multiple=True, label="Criticality", height="120px")
                    
                    with tgb.layout("1 1", gap="0.5rem", style="margin-top: 1.5rem;"):
                        tgb.button("Apply Filters", on_action="apply_filters", class_name="btn-primary")
                        tgb.button("Reset", on_action="reset_filters", class_name="btn-secondary")

            # حالت خالی
            with tgb.part(render="{show_empty_state}"):
                tgb.text("⚠️ No cards found matching your filters.", class_name="empty-state")

            # محتوای اصلی
            with tgb.part(render="{not show_empty_state}"):
                
                # کارت‌های KPI
                with tgb.layout("1 1 1 1 1", gap="1rem", style="margin-bottom: 2rem;"):
                    with tgb.part(class_name="kpi-card"):
                        tgb.text("Total Cards", class_name="kpi-title")
                        tgb.text("{kpi_total}", class_name="kpi-value")
                    with tgb.part(class_name="kpi-card"):
                        tgb.text("Open Queue", class_name="kpi-title")
                        tgb.text("{kpi_open_queue}", class_name="kpi-value")
                    with tgb.part(class_name="kpi-card"):
                        tgb.text("Critical Cards", class_name="kpi-title")
                        tgb.text("{kpi_critical}", class_name="kpi-value")
                    with tgb.part(class_name="kpi-card"):
                        tgb.text("SLA Violation Rate", class_name="kpi-title")
                        tgb.text("{kpi_sla_rate}", class_name="kpi-value")
                    with tgb.part(class_name="kpi-card"):
                        tgb.text("Median Take Time (h)", class_name="kpi-title")
                        tgb.text("{kpi_median_take}", class_name="kpi-value")

                # نمودارها
                with tgb.layout("1 1", gap="2rem"):
                    with tgb.part():
                        tgb.text("Q1: Card Flow Dynamics", class_name="h3")
                        tgb.chart(figure="{q1_fig}")
                        tgb.text("{q1_why}", class_name="why-text")
                        tgb.text("{q1_conclusion}", class_name="conclusion-text")
                    with tgb.part():
                        tgb.text("Q2: Noisy Rules (False Positives)", class_name="h3")
                        tgb.chart(figure="{q2_fig}")
                        tgb.text("{q2_why}", class_name="why-text")
                        tgb.text("{q2_conclusion}", class_name="conclusion-text")

                with tgb.layout("1 1", gap="2rem"):
                    with tgb.part():
                        tgb.text("Q3: Risk by Incident Type", class_name="h3")
                        tgb.chart(figure="{q3_fig}")
                        tgb.text("{q3_why}", class_name="why-text")
                        tgb.text("{q3_conclusion}", class_name="conclusion-text")
                    with tgb.part():
                        tgb.text("Q4: Handling Times (Log Scale)", class_name="h3")
                        tgb.chart(figure="{q4_fig}")
                        tgb.text("{q4_why}", class_name="why-text")
                        tgb.text("{q4_conclusion}", class_name="conclusion-text")

                with tgb.part(style="margin-bottom: 2rem;"):
                    tgb.text("Q5: SLA Breach vs. Volume", class_name="h3")
                    tgb.chart(figure="{q5_fig}")
                    tgb.text("{q5_why}", class_name="why-text")
                    tgb.text("{q5_conclusion}", class_name="conclusion-text")

                # جدول
                tgb.text("📋 Incident Queue", class_name="h3")
                tgb.table(data="{table_data}", page_size=10, filter=True, on_change="show_details", height="400px")

        # دیالوگ
        with tgb.dialog(open="{show_dialog}", on_action="close_dialog", title="Incident Card Details", width="80%"):
            with tgb.part(class_name="dialog-content"):
                tgb.text("{selected_details}")

    return page