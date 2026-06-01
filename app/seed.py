from __future__ import annotations

from pathlib import Path
from typing import Iterable

from app.database import connect


REFERENCE_DATA = {
    "contact_channels": ["Сайт", "Телефон", "Email", "Офис"],
    "services": [
        "Подключение мобильной связи",
        "Смена тарифного плана",
        "Подключение домашнего интернета",
        "Подключение IPTV",
    ],
    "priorities": ["Низкий", "Средний", "Высокий", "Критический"],
    "request_statuses": ["Новая", "В работе", "Ожидает клиента", "Закрыта"],
}

MANAGERS = [
    ("Антонов Илья Сергеевич", "Абонентский отдел", "+79000000001"),
    ("Егорова Алина Викторовна", "Абонентский отдел", "+79000000002"),
    ("Поляков Дмитрий Андреевич", "Абонентский отдел", "+79000000003"),
    ("Савина Мария Константиновна", "Абонентский отдел", "+79000000004"),
]

CLIENTS = [
    ("Кузнецова Марина Олеговна", "+79631234570", "kuznetsova@example.test", "ООО Контур"),
    ("Петрова Анастасия Сергеевна", "+79851234568", "petrova@example.test", "ООО Спектр"),
    ("Иванов Илья Петрович", "+79991234567", "ivanov@example.test", "АО Старт"),
    ("Сидоров Максим Дмитриевич", "+79771234569", "sidorov@example.test", "ООО Гамма"),
    ("Смирнова Елена Павловна", "+79681234561", "smirnova@example.test", "ООО Орбита"),
]

REQUESTS = [
    {
        "request_number": "REQ-20260523-044227-0372",
        "client_phone": "+79631234570",
        "service": "Подключение мобильной связи",
        "priority": "Средний",
        "status": "Ожидает клиента",
        "manager": "Антонов Илья Сергеевич",
        "channel": "Офис",
        "subject": "Подключение новых SIM-карт для сотрудников",
        "description": "Нужно подключить 15 SIM-карт и согласовать корпоративный тариф.",
        "callback_at": "",
        "created_at": "2026-05-23 04:42:27",
        "updated_at": "2026-05-23 11:30:00",
        "comment": "Клиент ожидает согласование бюджета с бухгалтерией.",
    },
    {
        "request_number": "REQ-20260521-044227-0372",
        "client_phone": "+79851234568",
        "service": "Смена тарифного плана",
        "priority": "Высокий",
        "status": "В работе",
        "manager": "Егорова Алина Викторовна",
        "channel": "Телефон",
        "subject": "Переход на безлимитный тариф",
        "description": "Потребовалось обновить корпоративный тариф для отдела продаж.",
        "callback_at": "2026-05-24 16:00",
        "created_at": "2026-05-21 04:42:27",
        "updated_at": "2026-05-22 10:20:00",
        "comment": "Подготовлено коммерческое предложение и отправлено клиенту.",
    },
    {
        "request_number": "REQ-20260519-044227-0372",
        "client_phone": "+79991234567",
        "service": "Подключение домашнего интернета",
        "priority": "Средний",
        "status": "Новая",
        "manager": "Антонов Илья Сергеевич",
        "channel": "Сайт",
        "subject": "Подключение нового офиса к интернету",
        "description": "Нужно подключить офис на 35 рабочих мест.",
        "callback_at": "",
        "created_at": "2026-05-19 04:42:27",
        "updated_at": "2026-05-19 04:42:27",
        "comment": "Заявка зарегистрирована через корпоративный сайт.",
    },
    {
        "request_number": "REQ-20260515-044227-0372",
        "client_phone": "+79771234569",
        "service": "Подключение IPTV",
        "priority": "Низкий",
        "status": "Закрыта",
        "manager": "Поляков Дмитрий Андреевич",
        "channel": "Email",
        "subject": "Подключение IPTV в переговорную",
        "description": "Клиент запросил подключение ТВ-пакета для переговорной комнаты.",
        "callback_at": "",
        "created_at": "2026-05-15 04:42:27",
        "updated_at": "2026-05-18 09:15:00",
        "comment": "Услуга подключена, акт выполненных работ отправлен по почте.",
    },
]

HISTORY = [
    ("REQ-20260523-044227-0372", None, "Ожидает клиента", "Создание заявки"),
    ("REQ-20260521-044227-0372", None, "Новая", "Создание заявки"),
    ("REQ-20260521-044227-0372", "Новая", "В работе", "Заявка передана менеджеру"),
    ("REQ-20260519-044227-0372", None, "Новая", "Создание заявки"),
    ("REQ-20260515-044227-0372", "В работе", "Закрыта", "Услуга оказана"),
]


def _insert_many(connection, table_name: str, values: Iterable[str]) -> None:
    for value in values:
        connection.execute(
            f"INSERT OR IGNORE INTO {table_name} (name) VALUES (?)",
            (value,),
        )


def _seed_managers(connection) -> None:
    for full_name, department, phone in MANAGERS:
        existing = connection.execute(
            """
            SELECT id
            FROM managers
            WHERE full_name = ? AND department = ? AND COALESCE(phone, '') = COALESCE(?, '')
            ORDER BY id
            LIMIT 1
            """,
            (full_name, department, phone),
        ).fetchone()
        if existing:
            continue
        connection.execute(
            """
            INSERT INTO managers (full_name, department, phone)
            VALUES (?, ?, ?)
            """,
            (full_name, department, phone),
        )


def _deduplicate_managers(connection) -> None:
    rows = connection.execute(
        """
        SELECT id, full_name, department, phone
        FROM managers
        ORDER BY id
        """
    ).fetchall()
    canonical_ids: dict[tuple[str, str, str], int] = {}
    duplicate_ids: list[tuple[int, int]] = []
    for row in rows:
        key = (row["full_name"], row["department"], row["phone"] or "")
        if key not in canonical_ids:
            canonical_ids[key] = row["id"]
            continue
        duplicate_ids.append((row["id"], canonical_ids[key]))

    for duplicate_id, canonical_id in duplicate_ids:
        connection.execute(
            "UPDATE requests SET manager_id = ? WHERE manager_id = ?",
            (canonical_id, duplicate_id),
        )
        connection.execute("DELETE FROM managers WHERE id = ?", (duplicate_id,))


def seed_reference_data(db_path: Path | None = None) -> None:
    with connect(db_path) as connection:
        for table_name, values in REFERENCE_DATA.items():
            _insert_many(connection, table_name, values)
        _seed_managers(connection)
        _deduplicate_managers(connection)


def _name_to_id(connection, table_name: str, column_name: str = "name") -> dict[str, int]:
    rows = connection.execute(f"SELECT id, {column_name} AS key_name FROM {table_name}").fetchall()
    return {row["key_name"]: row["id"] for row in rows}


def seed_demo_data(db_path: Path | None = None) -> None:
    with connect(db_path) as connection:
        if connection.execute("SELECT COUNT(*) FROM requests").fetchone()[0]:
            return

        for full_name, phone, email, company in CLIENTS:
            connection.execute(
                """
                INSERT OR IGNORE INTO clients (full_name, phone, email, company)
                VALUES (?, ?, ?, ?)
                """,
                (full_name, phone, email, company),
            )

        status_ids = _name_to_id(connection, "request_statuses")
        priority_ids = _name_to_id(connection, "priorities")
        service_ids = _name_to_id(connection, "services")
        channel_ids = _name_to_id(connection, "contact_channels")
        manager_ids = _name_to_id(connection, "managers", "full_name")
        client_ids = _name_to_id(connection, "clients", "phone")

        request_id_by_number: dict[str, int] = {}
        for item in REQUESTS:
            cursor = connection.execute(
                """
                INSERT INTO requests (
                    request_number, client_id, service_id, priority_id, status_id,
                    manager_id, channel_id, subject, description, callback_at,
                    created_at, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    item["request_number"],
                    client_ids[item["client_phone"]],
                    service_ids[item["service"]],
                    priority_ids[item["priority"]],
                    status_ids[item["status"]],
                    manager_ids[item["manager"]],
                    channel_ids[item["channel"]],
                    item["subject"],
                    item["description"],
                    item["callback_at"],
                    item["created_at"],
                    item["updated_at"],
                ),
            )
            request_id = cursor.lastrowid
            request_id_by_number[item["request_number"]] = request_id
            connection.execute(
                """
                INSERT INTO request_comments (request_id, comment_text, author_name, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (request_id, item["comment"], "Менеджер", item["updated_at"]),
            )

        for request_number, previous_status, new_status, comment_text in HISTORY:
            request_data = next(item for item in REQUESTS if item["request_number"] == request_number)
            connection.execute(
                """
                INSERT INTO request_history (
                    request_id, previous_status_id, new_status_id, comment_text, changed_at
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    request_id_by_number[request_number],
                    status_ids.get(previous_status),
                    status_ids[new_status],
                    comment_text,
                    request_data["updated_at"],
                ),
            )


def seed_all(db_path: Path | None = None) -> None:
    seed_reference_data(db_path)
    seed_demo_data(db_path)
