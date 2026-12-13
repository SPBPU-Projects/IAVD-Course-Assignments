from taipy.gui import Gui
from src.ui import pages, callbacks
from pathlib import Path

apply_filters = callbacks.apply_filters
reset_filters = callbacks.reset_filters
show_details = callbacks.show_details
close_dialog = callbacks.close_dialog
on_init = callbacks.on_init

state_vars = callbacks.init_variables()
globals().update(state_vars)

page = pages.get_page()
css_path = Path(__file__).resolve().parent / "styles.css"

if __name__ == "__main__":
    print(f"Starting dashboard...")
    gui = Gui(page=page, css_file=str(css_path))
    gui.on_init = on_init
    gui.run(title="SOC Incident Dashboard", dark_mode=True, port=5001, use_reloader=False, run_browser=True)