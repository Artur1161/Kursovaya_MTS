from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from app.config import REPORTS_DIR
from app.services.report_service import ReportService


class ReportsWindow(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Отчеты по заявкам")
        self.geometry("1080x760")
        self.report_service = ReportService()

        self.start_var = tk.StringVar(value=str(date.today() - timedelta(days=30)))
        self.end_var = tk.StringVar(value=str(date.today()))
        self.period_var = tk.StringVar(value="День")

        self._build_layout()
        self._refresh_report()

    def _build_layout(self) -> None:
        container = ttk.Frame(self, padding=18)
        container.pack(fill="both", expand=True)
        container.columnconfigure(0, weight=3)
        container.columnconfigure(1, weight=2)
        container.rowconfigure(2, weight=1)
        container.rowconfigure(4, weight=1)

        ttk.Label(container, text="Дата начала").grid(row=0, column=0, sticky="w")
        ttk.Label(container, text="Дата окончания").grid(row=0, column=0, sticky="w", padx=(180, 0))
        ttk.Label(container, text="Агрегация").grid(row=0, column=0, sticky="w", padx=(360, 0))

        ttk.Entry(container, textvariable=self.start_var, width=18).grid(row=1, column=0, sticky="w")
        ttk.Entry(container, textvariable=self.end_var, width=18).grid(row=1, column=0, sticky="w", padx=(180, 0))
        ttk.Combobox(
            container,
            textvariable=self.period_var,
            values=["День", "Неделя", "Месяц"],
            state="readonly",
            width=14,
        ).grid(row=1, column=0, sticky="w", padx=(360, 0))

        ttk.Button(container, text="Сформировать", command=self._refresh_report).grid(row=1, column=0, sticky="w", padx=(520, 0))
        ttk.Button(container, text="Экспорт в Excel", command=self._export).grid(row=1, column=0, sticky="w", padx=(670, 0))

        ttk.Label(container, text="Отчет по статусам").grid(row=2, column=0, sticky="nw", pady=(16, 8))
        ttk.Label(container, text="Отчет по периодам").grid(row=2, column=1, sticky="nw", pady=(16, 8))

        self.status_tree = ttk.Treeview(container, columns=("status", "total"), show="headings", height=8)
        self.status_tree.heading("status", text="Статус")
        self.status_tree.heading("total", text="Количество")
        self.status_tree.column("status", width=260)
        self.status_tree.column("total", width=120, anchor="center")
        self.status_tree.grid(row=3, column=0, sticky="nsew", padx=(0, 12))

        self.period_tree = ttk.Treeview(container, columns=("period",), show="headings", height=8)
        self.period_tree.heading("period", text="Период")
        self.period_tree.column("period", width=240)
        self.period_tree.grid(row=3, column=1, sticky="nsew")

        ttk.Label(container, text="Диаграмма распределения заявок").grid(row=4, column=0, columnspan=2, sticky="nw", pady=(16, 8))
        self.canvas = tk.Canvas(container, bg="white", height=240, highlightthickness=1, highlightbackground="#b8b2a6")
        self.canvas.grid(row=5, column=0, columnspan=2, sticky="nsew")

    def _refresh_report(self) -> None:
        try:
            status_rows = self.report_service.build_status_report(self.start_var.get(), self.end_var.get())
            period_rows = self.report_service.build_period_report(self.start_var.get(), self.end_var.get(), self.period_var.get())
        except Exception as error:
            messagebox.showerror("Ошибка", str(error))
            return

        for tree in (self.status_tree, self.period_tree):
            for item in tree.get_children():
                tree.delete(item)

        for row in status_rows:
            self.status_tree.insert("", "end", values=(row["status_name"], row["total"]))
        for row in period_rows:
            self.period_tree.insert("", "end", values=(row["period_label"],))

        self._draw_chart(status_rows)

    def _draw_chart(self, rows: list[dict]) -> None:
        self.canvas.delete("all")
        if not rows:
            self.canvas.create_text(260, 110, text="Нет данных за выбранный период", fill="#000000", anchor="center")
            return

        max_total = max(row["total"] for row in rows) or 1
        width = max(self.canvas.winfo_width(), 900)
        top = 26
        colors = ["#19788a", "#2c78bf", "#7aa14c", "#d08f2f", "#914f95"]
        for index, row in enumerate(rows):
            y = top + index * 48
            label = row["status_name"]
            total = row["total"]
            bar_width = int((width - 280) * (total / max_total))
            self.canvas.create_text(22, y + 16, text=label, anchor="w", fill="#000000", font=("Segoe UI", 10))
            self.canvas.create_rectangle(200, y, 200 + bar_width, y + 32, fill=colors[index % len(colors)], outline="")
            self.canvas.create_text(210 + bar_width, y + 16, text=str(total), anchor="w", fill="#000000", font=("Segoe UI", 10, "bold"))

    def _export(self) -> None:
        default_name = f"report_{self.start_var.get()}_{self.end_var.get()}.xlsx"
        path = filedialog.asksaveasfilename(
            parent=self,
            title="Сохранить отчет",
            defaultextension=".xlsx",
            initialdir=REPORTS_DIR,
            initialfile=default_name,
            filetypes=[("Excel files", "*.xlsx")],
        )
        if not path:
            return
        try:
            exported = self.report_service.export_report(Path(path), self.start_var.get(), self.end_var.get(), self.period_var.get())
        except Exception as error:
            messagebox.showerror("Ошибка", str(error))
            return
        messagebox.showinfo("Готово", f"Отчет сохранен:\n{exported}")
