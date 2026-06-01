from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from app.repositories.reference_repository import get_reference_bundle
from app.repositories.request_repository import RequestRepository
from app.ui.reports_window import ReportsWindow
from app.ui.request_form import RequestFormWindow


class MainWindow:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.repository = RequestRepository()
        self.references = get_reference_bundle()
        self.status_map = {"Все статусы": None, **{item["name"]: item["id"] for item in self.references["statuses"]}}
        self.phone_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Все статусы")

        self._build_layout()
        self.refresh_table()

    def _build_layout(self) -> None:
        self.root.geometry("1500x820")
        self.root.minsize(1200, 700)

        container = ttk.Frame(self.root, padding=14)
        container.pack(fill="both", expand=True)
        container.columnconfigure(0, weight=1)
        container.rowconfigure(2, weight=1)

        filter_frame = ttk.LabelFrame(container, text="Фильтры и навигация", padding=12)
        filter_frame.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        filter_frame.columnconfigure(1, weight=1)

        ttk.Label(filter_frame, text="Поиск по телефону").grid(row=0, column=0, sticky="w", padx=(0, 12))
        ttk.Entry(filter_frame, textvariable=self.phone_var).grid(row=0, column=1, sticky="ew", padx=(0, 12))
        ttk.Label(filter_frame, text="Статус").grid(row=0, column=2, sticky="w", padx=(0, 12))
        ttk.Combobox(
            filter_frame,
            textvariable=self.status_var,
            values=list(self.status_map),
            state="readonly",
            width=24,
        ).grid(row=0, column=3, sticky="w", padx=(0, 12))
        ttk.Button(filter_frame, text="Применить", command=self.refresh_table).grid(row=0, column=4, sticky="w")
        ttk.Button(filter_frame, text="Отчеты", command=self.open_reports).grid(row=0, column=5, sticky="w", padx=(10, 0))

        button_frame = ttk.Frame(container)
        button_frame.grid(row=1, column=0, sticky="w", pady=(0, 12))
        buttons = [
            ("Добавить заявку", self.open_create_form),
            ("Редактировать", self.open_edit_form),
            ("Удалить", self.delete_selected),
            ("Изменить статус", self.change_status_dialog),
            ("Комментарии", self.comments_dialog),
            ("История", self.history_dialog),
            ("Обновить список", self.refresh_table),
        ]
        for index, (caption, handler) in enumerate(buttons):
            ttk.Button(button_frame, text=caption, command=handler).grid(row=0, column=index, padx=(0, 10))

        columns = ("request_number", "client_name", "phone", "service_name", "status_name", "manager_name")
        self.tree = ttk.Treeview(container, columns=columns, show="headings")
        headings = {
            "request_number": "Номер",
            "client_name": "Клиент",
            "phone": "Телефон",
            "service_name": "Услуга",
            "status_name": "Статус",
            "manager_name": "Менеджер",
        }
        widths = {
            "request_number": 220,
            "client_name": 280,
            "phone": 160,
            "service_name": 260,
            "status_name": 180,
            "manager_name": 260,
        }
        for column in columns:
            self.tree.heading(column, text=headings[column])
            self.tree.column(column, width=widths[column], anchor="w")
        self.tree.grid(row=2, column=0, sticky="nsew")
        self.tree.bind("<Double-1>", lambda _event: self.open_edit_form())

        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=2, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=scrollbar.set)

    def refresh_table(self) -> None:
        for item in self.tree.get_children():
            self.tree.delete(item)

        rows = self.repository.list_requests(
            phone_query=self.phone_var.get(),
            status_id=self.status_map[self.status_var.get()],
        )
        for row in rows:
            self.tree.insert(
                "",
                "end",
                iid=str(row["id"]),
                values=(
                    row["request_number"],
                    row["client_name"],
                    row["phone"],
                    row["service_name"],
                    row["status_name"],
                    row["manager_name"],
                ),
            )

    def _selected_request_id(self) -> int | None:
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Сначала выберите заявку.")
            return None
        return int(selection[0])

    def open_create_form(self) -> None:
        RequestFormWindow(self.root, self.references, self.repository, on_saved=self.refresh_table)

    def open_edit_form(self) -> None:
        request_id = self._selected_request_id()
        if request_id is None:
            return
        RequestFormWindow(self.root, self.references, self.repository, request_id=request_id, on_saved=self.refresh_table)

    def delete_selected(self) -> None:
        request_id = self._selected_request_id()
        if request_id is None:
            return
        if not messagebox.askyesno("Подтверждение", "Удалить выбранную заявку?"):
            return
        self.repository.delete_request(request_id)
        self.refresh_table()

    def change_status_dialog(self) -> None:
        request_id = self._selected_request_id()
        if request_id is None:
            return

        window = tk.Toplevel(self.root)
        window.title("Изменить статус")
        window.geometry("420x260")

        status_var = tk.StringVar(value=next(iter(self.status_map)))
        comment_text = tk.Text(window, height=6, wrap="word")
        ttk.Label(window, text="Новый статус").pack(anchor="w", padx=16, pady=(16, 6))
        ttk.Combobox(
            window,
            textvariable=status_var,
            values=[item["name"] for item in self.references["statuses"]],
            state="readonly",
        ).pack(fill="x", padx=16)
        ttk.Label(window, text="Комментарий").pack(anchor="w", padx=16, pady=(12, 6))
        comment_text.pack(fill="both", expand=True, padx=16)

        def apply_status() -> None:
            status_id = self.status_map[status_var.get()]
            self.repository.change_status(request_id, status_id, comment_text.get("1.0", "end").strip())
            window.destroy()
            self.refresh_table()

        ttk.Button(window, text="Сохранить", command=apply_status).pack(anchor="e", padx=16, pady=12)

    def comments_dialog(self) -> None:
        request_id = self._selected_request_id()
        if request_id is None:
            return

        window = tk.Toplevel(self.root)
        window.title("Комментарии")
        window.geometry("700x480")
        frame = ttk.Frame(window, padding=16)
        frame.pack(fill="both", expand=True)
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)

        comment_list = tk.Listbox(frame)
        comment_list.grid(row=0, column=0, sticky="nsew")
        text = tk.Text(frame, height=6, wrap="word")
        text.grid(row=1, column=0, sticky="ew", pady=(12, 0))

        def refresh_comments() -> None:
            comment_list.delete(0, "end")
            for item in self.repository.list_comments(request_id):
                comment_list.insert("end", f'{item["created_at"]} | {item["author_name"]}: {item["comment_text"]}')

        def add_comment() -> None:
            value = text.get("1.0", "end").strip()
            if not value:
                return
            self.repository.add_comment(request_id, value)
            text.delete("1.0", "end")
            refresh_comments()
            self.refresh_table()

        ttk.Button(frame, text="Добавить комментарий", command=add_comment).grid(row=2, column=0, sticky="e", pady=12)
        refresh_comments()

    def history_dialog(self) -> None:
        request_id = self._selected_request_id()
        if request_id is None:
            return

        window = tk.Toplevel(self.root)
        window.title("История статусов")
        window.geometry("900x420")
        tree = ttk.Treeview(window, columns=("prev", "new", "comment", "date"), show="headings")
        tree.heading("prev", text="Было")
        tree.heading("new", text="Стало")
        tree.heading("comment", text="Комментарий")
        tree.heading("date", text="Дата")
        tree.column("prev", width=140)
        tree.column("new", width=140)
        tree.column("comment", width=420)
        tree.column("date", width=160)
        tree.pack(fill="both", expand=True, padx=16, pady=16)

        for item in self.repository.list_history(request_id):
            tree.insert(
                "",
                "end",
                values=(
                    item["previous_status"] or "—",
                    item["new_status"],
                    item["comment_text"] or "",
                    item["changed_at"],
                ),
            )

    def open_reports(self) -> None:
        ReportsWindow(self.root)
