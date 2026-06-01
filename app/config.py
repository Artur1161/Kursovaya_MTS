from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "output"
DB_PATH = DATA_DIR / "crm_lite.db"
SCHEMA_PATH = ROOT_DIR / "sql" / "schema.sql"
REPORTS_DIR = OUTPUT_DIR / "reports"
SCREENSHOTS_DIR = OUTPUT_DIR / "screenshots"
DIAGRAMS_DIR = OUTPUT_DIR / "diagrams"
DOC_DIR = OUTPUT_DIR / "doc"

APP_TITLE = "CRM Lite - учет заявок абонентского отдела"
WINDOW_BG = "#e6e2db"
DATE_FORMAT = "%Y-%m-%d"
TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"
