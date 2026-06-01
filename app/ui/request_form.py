from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk


class RequestFormWindow(tk.Toplevel):
    def __init__(self, master, references: dict, repository, request_id: int | None = None, on_saved=None):
        super().__init__(master)
        self.references = references
        self.repository = repository
        self.request_id = request_id
        self.on_saved = on_saved
        self.title("Карточка заявки")
        self.geometry("980x700")
        self.resizable(True, True)

        self.name_maps = {
            "services": {item["name"]: item["id"] for item in references["services"]},
            "priorities": {item["name"]: item["id"] for item in references["priorities"]},
            "statuses": {item["name"]: item["id"] for item in references["statuses"]},
            "channels": {item["name"]: item["id"] for item in references["channels"]},
            "managers": {item["full_name"]: item["id"] for item in references["managers"]},
        }
        self.reverse_maps = {
            "services": {item["id"]: item["name"] for item in references["services"]},
            "priorities": {item["id"]: item["name"] for item in references["priorities"]},
            "statuses": {item["id"]: item["name"] for item in references["statuses"]},
            "channels": {item["id"]: item["name"] for item in references["channels"]},
            "managers": {item["id"]: item["full_name"] for item in references["managers"]},
        }

        self.client_name_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.company_var = tk.StringVar()
        self.subject_var = tk.StringVar()
        self.callback_var = tk.StringVar()
        self.service_var = tk.StringVar()
        self.priority_var = tk.StringVar()
        self.status_var = tk.StringVar()
        self.manager_var = tk.StringVar()
        self.channel_var = tk.StringVar()

        self._build_layout()
        if request_id:
            self._load_request()

    def _build_layout(self) -> None:
        container = ttk.Frame(self, padding=18)
        container.pack(fill="both", expand=True)
        container.columnconfigure(0, weight=2)
        container.columnconfigure(1, weight=1)

        fields = [
            ("ФИО клиента", ttk.Entry(container, textvariable=self.client_name_var), 0, 0),
            ("Телефон", ttk.Entry(container, textvariable=self.phone_var), 0, 1),
            ("Email", ttk.Entry(container, textvariable=self.email_var), 1, 0),
            ("Компания", ttk.Entry(container, textvariable=self.company_var), 1, 1),
            ("Тема заявки", ttk.Entry(container, textvariable=self.subject_var), 2, 0),
            ("Желаемый обратный звонок", ttk.Entry(container, textvariable=self.callback_var), 2, 1),
            ("Услуга", ttk.Combobox(container, textvariable=self.service_var, values=list(self.name_maps["services"]), state="readonly"), 3, 0),
            ("Приоритет", ttk.Combobox(container, textvariable=self.priority_var, values=list(self.name_maps["priorities"]), state="readonly"), 3, 1),
            ("Статус", ttk.Combobox(container, textvariable=self.status_var, values=list(self.name_maps["statuses"]), state="readonly"), 4, 0),
            ("Менеджер", ttk.Combobox(container, textvariable=self.manager_var, values=list(self.name_maps["managers"]), state="readonly"), 4, 1),
            ("Канал обращения", ttk.Combobox(container, textvariable=self.channel_var, values=list(self.name_maps["channels"]), state="readonly"), 5, 0),
        ]

        for label_text, widget, row, column in fields:
            ttk.Label(container, text=label_text).grid(row=row * 2, column=column, sticky="w", padx=6, pady=(0, 4))
            widget.grid(row=row * 2 + 1, column=column, sticky="ew", padx=6, pady=(0, 12))

        ttk.Label(container, text="Описание заявки").grid(row=12, column=0, sticky="w", padx=6, pady=(0, 4))
        ttk.Label(container, text="Стартовый комментарий").grid(row=12, column=1, sticky="w", padx=6, pady=(0, 4))

        self.description_text = tk.Text(container, wrap="word", height=10)
        self.description_text.grid(row=13, column=0, sticky="nsew", padx=6, pady=(0, 12))
        self.comment_text = tk.Text(container, wrap="word", height=10)
        self.comment_text.grid(row=13, column=1, sticky="nsew", padx=6, pady=(0, 12))
        container.rowconfigure(13, weight=1)

        buttons = ttk.Frame(container)
        buttons.grid(row=14, column=0, columnspan=2, sticky="e", pady=(6, 0))
        ttk.Button(buttons, text="Сохранить", command=self._save).pack(side="right", padx=(8, 0))
        ttk.Button(buttons, text="Отмена", command=self.destroy).pack(side="right")

        if not self.priority_var.get():
            self.priority_var.set("Средний")
        if not self.status_var.get():
            self.status_var.set("Новая")
        if not self.channel_var.get():
            self.channel_var.set("Телефон")
        if not self.manager_var.get() and self.name_maps["managers"]:
            self.manager_var.set(next(iter(self.name_maps["managers"])))
        if not self.service_var.get() and self.name_maps["services"]:
            self.service_var.set(next(iter(self.name_maps["services"])))

    def _load_request(self) -> None:
        request_data = self.repository.get_request(self.request_id)
        if not request_data:
            messagebox.showerror("Ошибка", "Заявка не найдена.")
            self.destroy()
            return

        self.client_name_var.set(request_data["client_name"])
        self.phone_var.set(request_data["phone"])
        self.email_var.set(request_data["email"] or "")
        self.company_var.set(request_data["company"] or "")
        self.subject_var.set(request_data["subject"])
        self.callback_var.set(request_data["callback_at"] or "")
        self.service_var.set(self.reverse_maps["services"][request_data["service_id"]])
        self.priority_var.set(self.reverse_maps["priorities"][request_data["priority_id"]])
        self.status_var.set(self.reverse_maps["statuses"][request_data["status_id"]])
        self.manager_var.set(self.reverse_maps["managers"][request_data["manager_id"]])
        self.channel_var.set(self.reverse_maps["channels"][request_data["channel_id"]])
        self.description_text.insert("1.0", request_data["description"])

    def _build_payload(self) -> dict:
        description = self.description_text.get("1.0", "end").strip()
        comment_text = self.comment_text.get("1.0", "end").strip()
        payload = {
            "client_name": self.client_name_var.get(),
            "phone": self.phone_var.get(),
            "email": self.email_var.get(),
            "company": self.company_var.get(),
            "subject": self.subject_var.get(),
            "callback_at": self.callback_var.get(),
            "service_id": self.name_maps["services"][self.service_var.get()],
            "priority_id": self.name_maps["priorities"][self.priority_var.get()],
            "status_id": self.name_maps["statuses"][self.status_var.get()],
            "manager_id": self.name_maps["managers"][self.manager_var.get()],
            "channel_id": self.name_maps["channels"][self.channel_var.get()],
            "description": description,
            "comment_text": comment_text,
        }
        required = [
            payload["client_name"].strip(),
            payload["phone"].strip(),
            payload["subject"].strip(),
            payload["description"].strip(),
        ]
        if not all(required):
            raise ValueError("Заполните обязательные поля клиента, телефона, темы и описания.")
        return payload

    def _save(self) -> None:
        try:
            payload = self._build_payload()
            if self.request_id:
                self.repository.update_request(self.request_id, payload)
            else:
                self.repository.create_request(payload)
        except Exception as error:
            messagebox.showerror("Ошибка", str(error))
            return

        if self.on_saved:
            self.on_saved()
        self.destroy()
