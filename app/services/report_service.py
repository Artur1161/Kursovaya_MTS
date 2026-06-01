from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font

from app.database import connect


class ReportService:
    def __init__(self, db_path: Path | None = None):
        self.db_path = db_path

    def build_status_report(self, start_date: str, end_date: str) -> list[dict]:
        with connect(self.db_path) as connection:
            rows = connection.execute(
                """
                SELECT rs.name AS status_name, COUNT(*) AS total
                FROM requests r
                JOIN request_statuses rs ON rs.id = r.status_id
                WHERE DATE(r.created_at) BETWEEN DATE(?) AND DATE(?)
                GROUP BY rs.name
                ORDER BY rs.id
                """,
                (start_date, end_date),
            ).fetchall()
        return [dict(row) for row in rows]

    def build_period_report(self, start_date: str, end_date: str, period: str) -> list[dict]:
        period_expression = {
            "День": "strftime('%Y-%m-%d', r.created_at)",
            "Неделя": "strftime('%Y-W%W', r.created_at)",
            "Месяц": "strftime('%Y-%m', r.created_at)",
        }.get(period, "strftime('%Y-%m-%d', r.created_at)")

        with connect(self.db_path) as connection:
            rows = connection.execute(
                f"""
                SELECT {period_expression} AS period_label, COUNT(*) AS total
                FROM requests r
                WHERE DATE(r.created_at) BETWEEN DATE(?) AND DATE(?)
                GROUP BY period_label
                ORDER BY period_label
                """,
                (start_date, end_date),
            ).fetchall()
        return [dict(row) for row in rows]

    def export_report(self, target_path: Path, start_date: str, end_date: str, period: str) -> Path:
        status_rows = self.build_status_report(start_date, end_date)
        period_rows = self.build_period_report(start_date, end_date, period)

        workbook = Workbook()
        overview_sheet = workbook.active
        overview_sheet.title = "Сводка"
        overview_sheet["A1"] = "Отчет по заявкам"
        overview_sheet["A2"] = f"Период: {start_date} - {end_date}"
        overview_sheet["A3"] = f"Агрегация: {period}"
        overview_sheet["A1"].font = Font(bold=True, color="000000")

        status_sheet = workbook.create_sheet("По статусам")
        status_sheet.append(["Статус", "Количество"])
        for row in status_rows:
            status_sheet.append([row["status_name"], row["total"]])
        for cell in status_sheet[1]:
            cell.font = Font(bold=True, color="000000")

        period_sheet = workbook.create_sheet("По периодам")
        period_sheet.append(["Период", "Количество"])
        for row in period_rows:
            period_sheet.append([row["period_label"], row["total"]])
        for cell in period_sheet[1]:
            cell.font = Font(bold=True, color="000000")

        target_path.parent.mkdir(parents=True, exist_ok=True)
        workbook.save(target_path)
        return target_path
