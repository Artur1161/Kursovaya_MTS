# CRM Lite

Курсовой проект по теме автоматизации учета клиентских заявок абонентского отдела.

## Запуск

```powershell
start_crm_lite.bat
```

Требуется Python 3.
При первом запуске `start_crm_lite.bat` автоматически установит пакет `openpyxl`.

## Состав

- `app/` — исходный код приложения на Python/Tkinter.
- `sql/schema.sql` — схема базы данных SQLite.
- `data/crm_lite.db` — рабочая база данных после первого запуска.
- `docs/diagrams/` — исходники диаграмм Mermaid и PlantUML.
- `output/screenshots/` — скриншоты интерфейса для курсовой.
- `output/reports/` — Excel-отчеты.
