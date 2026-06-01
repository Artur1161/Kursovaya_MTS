from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.database import connect, initialize_database
from app.seed import seed_all
from app.repositories.request_repository import RequestRepository
from app.services.report_service import ReportService


def _reference_map(connection, table_name: str) -> dict[str, int]:
    rows = connection.execute(f"SELECT id, name FROM {table_name} ORDER BY id").fetchall()
    return {row["name"]: row["id"] for row in rows}


def _manager_map(connection) -> dict[str, int]:
    rows = connection.execute("SELECT id, full_name FROM managers ORDER BY id").fetchall()
    return {row["full_name"]: row["id"] for row in rows}


def main() -> None:
    temp_db = ROOT_DIR / "data" / "smoke_test.db"
    if temp_db.exists():
        temp_db.unlink()

    initialize_database(temp_db)
    seed_all(temp_db)

    repository = RequestRepository(temp_db)
    report_service = ReportService(temp_db)

    with connect(temp_db) as connection:
        service_ids = _reference_map(connection, "services")
        priority_ids = _reference_map(connection, "priorities")
        status_ids = _reference_map(connection, "request_statuses")
        channel_ids = _reference_map(connection, "contact_channels")
        manager_ids = _manager_map(connection)

    payload = {
        "client_name": "Тестовый Клиент",
        "phone": "+79990000010",
        "email": "smoke@example.test",
        "company": "ООО Смоук",
        "subject": "Проверка полного сценария",
        "callback_at": "2026-05-30 12:00",
        "service_id": service_ids["Подключение мобильной связи"],
        "priority_id": priority_ids["Высокий"],
        "status_id": status_ids["Новая"],
        "manager_id": manager_ids["Антонов Илья Сергеевич"],
        "channel_id": channel_ids["Телефон"],
        "description": "Автоматическая проверка CRUD-операций и отчетности.",
        "comment_text": "Первичное обращение создано в smoke-тесте.",
    }

    request_id = repository.create_request(payload)
    created_request = repository.get_request(request_id)
    assert created_request is not None

    found_rows = repository.list_requests(phone_query=payload["phone"])
    assert any(row["id"] == request_id for row in found_rows)

    update_payload = {
        "client_name": created_request["client_name"],
        "phone": created_request["phone"],
        "email": created_request["email"] or "",
        "company": created_request["company"] or "",
        "service_id": created_request["service_id"],
        "priority_id": priority_ids["Критический"],
        "status_id": status_ids["В работе"],
        "manager_id": manager_ids["Егорова Алина Викторовна"],
        "channel_id": created_request["channel_id"],
        "subject": "Проверка редактирования заявки",
        "description": "Тест обновления, поиска, смены статуса и комментариев.",
        "callback_at": created_request["callback_at"] or "",
        "comment_text": "Статус переведен в работу.",
    }
    repository.update_request(request_id, update_payload)

    filtered_rows = repository.list_requests(phone_query=payload["phone"], status_id=status_ids["В работе"])
    assert any(row["id"] == request_id for row in filtered_rows)

    repository.change_status(request_id, status_ids["Закрыта"], "Заявка закрыта в smoke-тесте.")
    repository.add_comment(request_id, "Дополнительный комментарий smoke-теста.")

    comments = repository.list_comments(request_id)
    history = repository.list_history(request_id)
    assert len(comments) >= 3
    assert any(item["new_status"] == "Закрыта" for item in history)

    export_path = ROOT_DIR / "output" / "reports" / f"smoke_report_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    report_service.export_report(export_path, "2026-05-01", "2026-05-31", "День")

    repository.delete_request(request_id)
    assert repository.count_requests() == 4
    assert repository.count_history() == 5

    print("smoke_test_ok")
    print("checked_flow=create,search,update,status,comment,report,delete")
    print(f"rows_after_smoke={repository.count_requests()}")
    print(f"history_records={repository.count_history()}")
    print(f"report_path={export_path}")


if __name__ == "__main__":
    main()
