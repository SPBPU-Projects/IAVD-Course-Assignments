from pathlib import Path

# مسیر پایه پروژه
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "iavd_incidents_raw_target.parquet"

# نام ستون‌ها
COL_VERDICT = "Вердикт"
COL_RULE_NAME = "Наименование"
COL_INCIDENT_TYPE = "Тип инцидента"
COL_CRITICALITY = "Критичность"
COL_SLA_VIOLATION = "SLA просрочен (взятие в работу)"
COL_PHASE = "Фаза реагирования"
COL_CREATED = "Создан"
COL_DATE = "Дата"
COL_TIME_TO_TAKE = "Период взятия в работу"
COL_RESOLUTION_TIME = "Время решения"

# مقادیر Verdict
VERDICT_TP = "Решён"
VERDICT_FP = "False Positive"
VERDICT_OTHER = "Не указан"

# پالت رنگی
COLOR_TP = "#00ffcc"
COLOR_FP = "#ff3366"
COLOR_OTHER = "#8b5cf6"
COLOR_CRITICAL = "#ef4444"
COLOR_HIGH = "#f97316"
COLOR_MEDIUM = "#eab308"
COLOR_LOW = "#3b82f6"