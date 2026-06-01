from __future__ import annotations

from app.database import connect


def list_reference(table_name: str) -> list[dict]:
    if table_name not in {"contact_channels", "services", "priorities", "request_statuses"}:
        raise ValueError(f"Unknown reference table: {table_name}")
    with connect() as connection:
        rows = connection.execute(f"SELECT id, name FROM {table_name} ORDER BY id").fetchall()
    return [dict(row) for row in rows]


def list_managers() -> list[dict]:
    with connect() as connection:
        rows = connection.execute(
            "SELECT id, full_name, department, phone FROM managers ORDER BY full_name"
        ).fetchall()
    return [dict(row) for row in rows]


def get_reference_bundle() -> dict[str, list[dict]]:
    return {
        "channels": list_reference("contact_channels"),
        "services": list_reference("services"),
        "priorities": list_reference("priorities"),
        "statuses": list_reference("request_statuses"),
        "managers": list_managers(),
    }
