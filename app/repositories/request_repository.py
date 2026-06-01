from __future__ import annotations

import random
from datetime import datetime
from pathlib import Path

from app.config import TIMESTAMP_FORMAT
from app.database import connect


class RequestRepository:
    def __init__(self, db_path: Path | None = None):
        self.db_path = db_path

    def list_requests(self, phone_query: str = "", status_id: int | None = None) -> list[dict]:
        filters = ["1 = 1"]
        params: list[object] = []
        if phone_query.strip():
            filters.append("c.phone LIKE ?")
            params.append(f"%{phone_query.strip()}%")
        if status_id:
            filters.append("r.status_id = ?")
            params.append(status_id)

        query = f"""
            SELECT
                r.id,
                r.request_number,
                c.full_name AS client_name,
                c.phone,
                s.name AS service_name,
                rs.name AS status_name,
                m.full_name AS manager_name,
                r.created_at
            FROM requests r
            JOIN clients c ON c.id = r.client_id
            JOIN services s ON s.id = r.service_id
            JOIN request_statuses rs ON rs.id = r.status_id
            JOIN managers m ON m.id = r.manager_id
            WHERE {" AND ".join(filters)}
            ORDER BY r.created_at DESC, r.id DESC
        """
        with connect(self.db_path) as connection:
            rows = connection.execute(query, params).fetchall()
        return [dict(row) for row in rows]

    def get_request(self, request_id: int) -> dict | None:
        with connect(self.db_path) as connection:
            row = connection.execute(
                """
                SELECT
                    r.id,
                    r.client_id,
                    r.request_number,
                    r.service_id,
                    r.priority_id,
                    r.status_id,
                    r.manager_id,
                    r.channel_id,
                    r.subject,
                    r.description,
                    r.callback_at,
                    c.full_name AS client_name,
                    c.phone,
                    c.email,
                    c.company
                FROM requests r
                JOIN clients c ON c.id = r.client_id
                WHERE r.id = ?
                """,
                (request_id,),
            ).fetchone()
        return dict(row) if row else None

    def _save_client(self, connection, payload: dict, client_id: int | None = None) -> int:
        client_data = (
            payload["client_name"].strip(),
            payload["phone"].strip(),
            payload.get("email", "").strip(),
            payload.get("company", "").strip(),
        )
        if client_id:
            connection.execute(
                """
                UPDATE clients
                SET full_name = ?, phone = ?, email = ?, company = ?
                WHERE id = ?
                """,
                (*client_data, client_id),
            )
            return client_id

        existing = connection.execute(
            "SELECT id FROM clients WHERE phone = ?",
            (payload["phone"].strip(),),
        ).fetchone()
        if existing:
            connection.execute(
                """
                UPDATE clients
                SET full_name = ?, email = ?, company = ?
                WHERE id = ?
                """,
                (payload["client_name"].strip(), payload.get("email", "").strip(), payload.get("company", "").strip(), existing["id"]),
            )
            return existing["id"]

        cursor = connection.execute(
            """
            INSERT INTO clients (full_name, phone, email, company)
            VALUES (?, ?, ?, ?)
            """,
            client_data,
        )
        return cursor.lastrowid

    def _now(self) -> str:
        return datetime.now().strftime(TIMESTAMP_FORMAT)

    def _generate_request_number(self) -> str:
        now = datetime.now()
        return f"REQ-{now:%Y%m%d}-{now:%H%M%S}-{random.randint(1000, 9999)}"

    def create_request(self, payload: dict) -> int:
        now = self._now()
        with connect(self.db_path) as connection:
            client_id = self._save_client(connection, payload)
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
                    self._generate_request_number(),
                    client_id,
                    payload["service_id"],
                    payload["priority_id"],
                    payload["status_id"],
                    payload["manager_id"],
                    payload["channel_id"],
                    payload["subject"].strip(),
                    payload["description"].strip(),
                    payload.get("callback_at", "").strip(),
                    now,
                    now,
                ),
            )
            request_id = cursor.lastrowid
            comment_text = payload.get("comment_text", "").strip()
            if comment_text:
                connection.execute(
                    """
                    INSERT INTO request_comments (request_id, comment_text, author_name, created_at)
                    VALUES (?, ?, ?, ?)
                    """,
                    (request_id, comment_text, "Менеджер", now),
                )
            connection.execute(
                """
                INSERT INTO request_history (
                    request_id, previous_status_id, new_status_id, comment_text, changed_at
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (request_id, None, payload["status_id"], comment_text or "Создание заявки", now),
            )
            return request_id

    def update_request(self, request_id: int, payload: dict) -> None:
        now = self._now()
        with connect(self.db_path) as connection:
            current = self.get_request(request_id)
            if not current:
                raise ValueError("Заявка не найдена")
            self._save_client(connection, payload, current["client_id"])
            previous_status_id = current["status_id"]
            connection.execute(
                """
                UPDATE requests
                SET service_id = ?, priority_id = ?, status_id = ?, manager_id = ?,
                    channel_id = ?, subject = ?, description = ?, callback_at = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    payload["service_id"],
                    payload["priority_id"],
                    payload["status_id"],
                    payload["manager_id"],
                    payload["channel_id"],
                    payload["subject"].strip(),
                    payload["description"].strip(),
                    payload.get("callback_at", "").strip(),
                    now,
                    request_id,
                ),
            )
            comment_text = payload.get("comment_text", "").strip()
            if comment_text:
                connection.execute(
                    """
                    INSERT INTO request_comments (request_id, comment_text, author_name, created_at)
                    VALUES (?, ?, ?, ?)
                    """,
                    (request_id, comment_text, "Менеджер", now),
                )
            if previous_status_id != payload["status_id"]:
                connection.execute(
                    """
                    INSERT INTO request_history (
                        request_id, previous_status_id, new_status_id, comment_text, changed_at
                    )
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (request_id, previous_status_id, payload["status_id"], comment_text or "Изменение статуса", now),
                )

    def delete_request(self, request_id: int) -> None:
        with connect(self.db_path) as connection:
            connection.execute("DELETE FROM requests WHERE id = ?", (request_id,))

    def change_status(self, request_id: int, new_status_id: int, comment_text: str = "") -> None:
        current = self.get_request(request_id)
        if not current:
            raise ValueError("Заявка не найдена")
        payload = {
            "client_name": current["client_name"],
            "phone": current["phone"],
            "email": current["email"],
            "company": current["company"],
            "service_id": current["service_id"],
            "priority_id": current["priority_id"],
            "status_id": new_status_id,
            "manager_id": current["manager_id"],
            "channel_id": current["channel_id"],
            "subject": current["subject"],
            "description": current["description"],
            "callback_at": current["callback_at"] or "",
            "comment_text": comment_text,
        }
        self.update_request(request_id, payload)

    def list_comments(self, request_id: int) -> list[dict]:
        with connect(self.db_path) as connection:
            rows = connection.execute(
                """
                SELECT id, comment_text, author_name, created_at
                FROM request_comments
                WHERE request_id = ?
                ORDER BY created_at DESC, id DESC
                """,
                (request_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    def add_comment(self, request_id: int, comment_text: str, author_name: str = "Менеджер") -> None:
        now = self._now()
        with connect(self.db_path) as connection:
            connection.execute(
                """
                INSERT INTO request_comments (request_id, comment_text, author_name, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (request_id, comment_text.strip(), author_name, now),
            )
            connection.execute(
                "UPDATE requests SET updated_at = ? WHERE id = ?",
                (now, request_id),
            )

    def list_history(self, request_id: int) -> list[dict]:
        with connect(self.db_path) as connection:
            rows = connection.execute(
                """
                SELECT
                    rh.id,
                    prev.name AS previous_status,
                    next.name AS new_status,
                    rh.comment_text,
                    rh.changed_at
                FROM request_history rh
                LEFT JOIN request_statuses prev ON prev.id = rh.previous_status_id
                JOIN request_statuses next ON next.id = rh.new_status_id
                WHERE rh.request_id = ?
                ORDER BY rh.changed_at DESC, rh.id DESC
                """,
                (request_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    def count_requests(self) -> int:
        with connect(self.db_path) as connection:
            return connection.execute("SELECT COUNT(*) FROM requests").fetchone()[0]

    def count_history(self) -> int:
        with connect(self.db_path) as connection:
            return connection.execute("SELECT COUNT(*) FROM request_history").fetchone()[0]
