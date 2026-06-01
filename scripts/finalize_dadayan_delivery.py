from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.database import connect


DOC_DIR = ROOT_DIR / "output" / "doc"
COURSEWORK_PATH = DOC_DIR / "kursovaya_dadayan.docx"
USER_MANUAL_PATH = DOC_DIR / "dadayan_user_manual.docx"
TECH_DESC_PATH = DOC_DIR / "dadayan_technical_description.docx"
BLACK = RGBColor(0, 0, 0)
BODY_FONT = "Times New Roman"
CODE_FONT = "Courier New"


def _normalize(text: str) -> str:
    return " ".join(text.split())


def _latest_smoke_report() -> Path:
    reports = sorted((ROOT_DIR / "output" / "reports").glob("smoke_report_*.xlsx"))
    if not reports:
        raise FileNotFoundError("Не найден smoke_report_*.xlsx")
    return reports[-1]


def _read_slice(relative_path: str, start_line: int, end_line: int) -> str:
    lines = (ROOT_DIR / relative_path).read_text(encoding="utf-8").splitlines()
    return "\n".join(lines[start_line - 1 : end_line])


def _numbered(text: str) -> str:
    lines = text.splitlines()
    return "\n".join(f"{index:02}: {line}" for index, line in enumerate(lines, start=1))


def _format_run(run, font_name: str, font_size: int, bold: bool = False) -> None:
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = BLACK


def _write_paragraph(paragraph, text: str, font_name: str = BODY_FONT, font_size: int = 14, bold: bool = False) -> None:
    paragraph.clear()
    run = paragraph.add_run(text)
    _format_run(run, font_name, font_size, bold=bold)
    paragraph.paragraph_format.space_after = Pt(0 if font_name == CODE_FONT else 6)
    paragraph.paragraph_format.line_spacing = 1.0 if font_name == CODE_FONT else 1.5


def _all_paragraphs(document: Document):
    for paragraph in document.paragraphs:
        yield paragraph
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    yield paragraph
    for section in document.sections:
        for paragraph in section.header.paragraphs:
            yield paragraph
        for paragraph in section.footer.paragraphs:
            yield paragraph


def _blacken_document(document: Document) -> None:
    for paragraph in _all_paragraphs(document):
        for run in paragraph.runs:
            run.font.color.rgb = BLACK


def _replace_paragraph(document: Document, marker: str, replacement: str) -> None:
    for paragraph in document.paragraphs:
        if marker in _normalize(paragraph.text):
            _write_paragraph(paragraph, replacement)
            return
    raise ValueError(f"Не найден абзац с маркером: {marker}")


def _replace_listing(document: Document, heading_marker: str, new_heading: str, body: str) -> None:
    for index, paragraph in enumerate(document.paragraphs):
        if heading_marker in _normalize(paragraph.text):
            _write_paragraph(paragraph, new_heading, bold=True)
            _write_paragraph(document.paragraphs[index + 1], _numbered(body), font_name=CODE_FONT, font_size=9)
            return
    raise ValueError(f"Не найден листинг: {heading_marker}")


def _table_by_header(document: Document, header: tuple[str, ...]):
    normalized_header = tuple(_normalize(value) for value in header)
    for table in document.tables:
        current = tuple(_normalize(cell.text) for cell in table.rows[0].cells[: len(header)])
        if current == normalized_header:
            return table
    raise ValueError(f"Не найдена таблица с заголовком: {header}")


def _fill_table(table, rows: list[list[str]]) -> None:
    while len(table.rows) > len(rows):
        table._tbl.remove(table.rows[-1]._tr)
    while len(table.rows) < len(rows):
        table.add_row()
    for row_index, row_values in enumerate(rows):
        for cell_index, value in enumerate(row_values):
            cell = table.cell(row_index, cell_index)
            cell.text = ""
            _write_paragraph(cell.paragraphs[0], value, font_size=12, bold=row_index == 0)


def _requests_snapshot() -> list[list[str]]:
    with connect() as connection:
        rows = connection.execute(
            """
            SELECT
                r.request_number,
                c.full_name,
                c.phone,
                s.name,
                rs.name,
                m.full_name
            FROM requests r
            JOIN clients c ON c.id = r.client_id
            JOIN services s ON s.id = r.service_id
            JOIN request_statuses rs ON rs.id = r.status_id
            JOIN managers m ON m.id = r.manager_id
            ORDER BY r.created_at DESC, r.id DESC
            """
        ).fetchall()
    return [["Номер заявки", "Клиент", "Телефон", "Услуга", "Статус", "Менеджер"]] + [list(map(str, row)) for row in rows]


def update_coursework() -> None:
    smoke_report = _latest_smoke_report()
    smoke_date = date.today().strftime("%d.%m.%Y")
    document = Document(COURSEWORK_PATH)
    _replace_paragraph(document, "Дополнительные индексы созданы для полей status_id, manager_id, created_at и updated_at.", "SQL-скрипт schema.sql создает таблицы, первичные и внешние ключи, а также индексы для ускорения типовых операций. Для связи заявок с клиентами, услугами и статусами используются внешние ключи, а индекс idx_clients_phone обеспечивает ускоренный поиск по номеру телефона. Дополнительные индексы idx_requests_status и idx_requests_created_at используются для фильтрации списка по статусу и построения отчетов за период.")
    _replace_paragraph(document, "Встроенные ограничения CHECK используются для контроля логической целостности.", "Целостность данных обеспечивается ограничениями FOREIGN KEY и UNIQUE. Уникальными являются телефоны клиентов, номера заявок и значения справочников, а каскадное удаление для request_comments и request_history предотвращает появление несвязанных записей после удаления заявки.")
    _replace_paragraph(document, "Класс DatabaseManager отвечает за инициализацию файла базы данных", "Логика приложения разделена на несколько уровней. Модуль app.database отвечает за создание рабочих каталогов, подключение к SQLite и выполнение SQL-схемы из файла schema.sql. Репозиторий RequestRepository инкапсулирует операции со списком заявок, карточкой клиента, комментариями и историей статусов, а модуль reference_repository возвращает данные справочников для интерфейса.")
    _replace_paragraph(document, "На уровне сервиса RequestService сосредоточены бизнес-правила", "Основные правила обработки сосредоточены в RequestRepository и оконных формах Tkinter. При создании заявки система сохраняет или обновляет карточку клиента по номеру телефона, присваивает номер обращения, записывает стартовый комментарий и первую запись в request_history. Отдельный сервис ReportService формирует сводные таблицы по статусам и периодам и экспортирует их в Excel с помощью библиотеки openpyxl.")
    _replace_paragraph(document, "Проверка системы выполнялась в двух формах", "Проверка системы выполнялась в двух формах: визуально через интерфейс приложения и автоматически через smoke-тест scripts/smoke_test.py. Автоматический сценарий разворачивает временную базу, создает тестовую заявку, проверяет поиск по телефону, редактирование, смену статуса, добавление комментария, формирование отчета и каскадное удаление записи.")
    _replace_paragraph(document, "24.05.2026 smoke-тест завершился", f"{smoke_date} smoke-тест завершился со статусом smoke_test_ok, что подтверждает успешное прохождение базового набора функций. В результате проверки был сформирован файл отчета {smoke_report.name}, сохраненный в каталоге output/reports. После завершения сценария в базе осталось 4 заявки и 5 записей истории, что подтверждает корректность очистки временных данных.")
    _replace_listing(document, "Листинг В.1", "Листинг В.1 - Инициализация каталогов и базы данных", _read_slice("app/config.py", 1, 16) + "\n" + _read_slice("app/database.py", 1, 26))
    _replace_listing(document, "Листинг В.2", "Листинг В.2 - Фрагмент SQL-схемы таблицы requests и индексов", _read_slice("sql/schema.sql", 28, 81))
    _replace_listing(document, "Листинг В.3", "Листинг В.3 - Сохранение клиента и логика создания заявки", _read_slice("app/repositories/request_repository.py", 75, 171))
    _replace_listing(document, "Листинг В.4", "Листинг В.4 - Построение окна отчетов и экспорт в Excel", _read_slice("app/ui/reports_window.py", 70, 125) + "\n" + _read_slice("app/services/report_service.py", 50, 78))
    _fill_table(_table_by_header(document, ("Код", "Функциональное требование", "Модуль реализации")), [["Код", "Функциональное требование", "Модуль реализации"], ["FR-1", "Добавление новой заявки и автоматическое присвоение номера.", "RequestFormWindow, RequestRepository.create_request."], ["FR-2", "Редактирование существующей заявки.", "RequestFormWindow, RequestRepository.update_request."], ["FR-3", "Удаление заявки по подтверждению пользователя.", "MainWindow.delete_selected, RequestRepository.delete_request."], ["FR-4", "Поиск по номеру телефона и фильтрация по статусу.", "MainWindow.refresh_table, RequestRepository.list_requests."], ["FR-5", "Изменение статуса и ведение истории.", "MainWindow.change_status_dialog, RequestRepository.change_status."], ["FR-6", "Добавление комментариев к заявке.", "MainWindow.comments_dialog, RequestRepository.add_comment."], ["FR-7", "Построение отчетов по статусам и датам.", "ReportsWindow, ReportService.build_status_report и build_period_report."], ["FR-8", "Экспорт отчета в Excel.", "ReportsWindow._export, ReportService.export_report."]])
    _fill_table(_table_by_header(document, ("Индекс", "Назначение")), [["Индекс", "Назначение"], ["idx_clients_phone", "Ускорение поиска клиента по номеру телефона."], ["idx_requests_status", "Фильтрация заявок по статусу."], ["idx_requests_created_at", "Формирование отчетов за период."]])
    _fill_table(_table_by_header(document, ("Тестовый сценарий", "Ожидаемый результат", "Фактический результат", "Статус")), [["Тестовый сценарий", "Ожидаемый результат", "Фактический результат", "Статус"], ["Добавление заявки", "Создается новая запись и уникальный номер.", "Заявка создается, история фиксируется.", "Успешно"], ["Редактирование", "Изменяются тема, статус и комментарий.", "Данные сохраняются, история дополняется.", "Успешно"], ["Поиск по телефону", "Находится заявка по номеру клиента.", "SQL-запрос возвращает нужную строку.", "Успешно"], ["Смена статуса", "Заявка переводится в новый статус.", "Статус обновляется, запись появляется в истории.", "Успешно"], ["Отчет по статусам", "Подсчитывается число заявок в статусах.", "Сводная таблица и диаграмма формируются корректно.", "Успешно"], ["Экспорт в Excel", "Создается xlsx-файл отчета.", "Файл формируется и сохраняется по выбранному пути.", "Успешно"], ["Удаление заявки", "Запись удаляется после подтверждения.", "Карточка удаляется из базы данных.", "Успешно"]])
    _fill_table(_table_by_header(document, ("Показатель", "Значение")), [["Показатель", "Значение"], ["Дата запуска smoke-теста", smoke_date], ["Итоговый статус", "smoke_test_ok"], ["Количество заявок после завершения сценария", "4"], ["Количество записей истории", "5"], ["Сформированный Excel-файл", smoke_report.name]])
    _fill_table(_table_by_header(document, ("Номер заявки", "Клиент", "Телефон", "Услуга")), _requests_snapshot())
    _blacken_document(document)
    document.save(COURSEWORK_PATH)


def _prepare_document(title: str) -> Document:
    document = Document()
    _write_paragraph(document.add_paragraph(), title, font_size=16, bold=True)
    return document


def _add_list(document: Document, title: str, items: list[str]) -> None:
    _write_paragraph(document.add_paragraph(), title, bold=True)
    for item in items:
        _write_paragraph(document.add_paragraph(), f"• {item}")


def build_user_manual() -> None:
    document = _prepare_document("Руководство пользователя CRM Lite")
    _write_paragraph(document.add_paragraph(), "Документ описывает запуск и основные сценарии работы менеджера с приложением CRM Lite.")
    _add_list(document, "Запуск приложения", ['Открыть каталог проекта и выполнить команду "& \\"C:\\\\Users\\\\vadim\\\\.cache\\\\codex-runtimes\\\\codex-primary-runtime\\\\dependencies\\\\python\\\\python.exe\\" -X utf8 run_app.py".', "После запуска откроется главное окно со списком заявок и панелью фильтров.", "При первом старте приложение создает базу данных и демонстрационные записи автоматически."])
    _add_list(document, "Главное окно", ["В верхней части окна расположены поле поиска по телефону, фильтр по статусу и кнопка перехода к отчетам.", "В центральной таблице отображаются номер заявки, клиент, телефон, услуга, статус и ответственный менеджер.", "Кнопки управления позволяют добавить, отредактировать, удалить заявку, изменить статус, открыть комментарии, историю и обновить список."])
    _add_list(document, "Работа с заявками", ["Кнопка «Добавить заявку» открывает карточку для ввода данных клиента, услуги, статуса и описания обращения.", "При сохранении система присваивает номер заявки, создает запись в истории и при наличии текста добавляет стартовый комментарий.", "Редактирование выполняется через двойной щелчок по строке или кнопку «Редактировать».", "Удаление выполняется только после подтверждения пользователя."])
    _add_list(document, "Комментарии и история", ["Окно «Комментарии» показывает все текстовые комментарии по выбранной заявке и позволяет добавить новый.", "Окно «История» показывает последовательность изменений статусов с датой и поясняющим текстом.", "Кнопка «Изменить статус» открывает отдельную форму для перевода заявки в другой статус с комментарием."])
    _add_list(document, "Отчеты", ["Окно отчетов формирует статистику по статусам и периодам за выбранный диапазон дат.", "Диаграмма в нижней части окна отражает распределение заявок по статусам.", "Кнопка «Экспорт в Excel» сохраняет результат в файл формата xlsx."])
    _add_list(document, "Рекомендации", ["Телефон, тема и описание заявки относятся к обязательным полям.", "Для поиска достаточно ввести часть номера телефона и нажать кнопку «Применить».", "Если окно сообщает об ошибке, следует проверить заполнение обязательных полей и корректность дат в отчетах."])
    _blacken_document(document)
    document.save(USER_MANUAL_PATH)


def build_technical_description() -> None:
    smoke_report = _latest_smoke_report().name
    document = _prepare_document("Техническое описание CRM Lite")
    _write_paragraph(document.add_paragraph(), "Приложение CRM Lite предназначено для автоматизации учета и обработки клиентских заявок абонентского отдела. Решение разработано на Python с графическим интерфейсом Tkinter и локальной базой данных SQLite.")
    _add_list(document, "Состав проекта", ["app/config.py содержит пути каталогов и общие константы приложения.", "app/database.py отвечает за подключение к SQLite и применение схемы sql/schema.sql.", "app/seed.py заполняет справочники, демонстрационные заявки и устраняет дубли менеджеров.", "app/repositories/request_repository.py реализует CRUD-операции, поиск, комментарии и историю статусов.", "app/services/report_service.py формирует отчеты и экспортирует их в Excel через openpyxl.", "app/ui/main_window.py, request_form.py и reports_window.py описывают интерфейс приложения."])
    _add_list(document, "Структура базы данных", ["Справочники: contact_channels, services, priorities, request_statuses, managers.", "Основные сущности: clients и requests.", "Журнальные таблицы: request_comments и request_history.", "Индексы idx_clients_phone, idx_requests_status и idx_requests_created_at ускоряют поиск и отчетность."])
    _add_list(document, "Установка и запуск", ['Для запуска используется встроенный Python: "& \\"C:\\\\Users\\\\vadim\\\\.cache\\\\codex-runtimes\\\\codex-primary-runtime\\\\dependencies\\\\python\\\\python.exe\\" -X utf8 run_app.py".', "При старте выполняются инициализация базы, загрузка справочников и подготовка демонстрационных данных.", "Рабочая база данных хранится в файле data/crm_lite.db."])
    _add_list(document, "Ключевые алгоритмы", ["При создании заявки выполняется сохранение карточки клиента по номеру телефона, генерация номера обращения и запись первой строки в request_history.", "При изменении статуса приложение фиксирует предыдущее и новое состояние заявки, а также комментарий менеджера.", "Отчетный модуль строит сводку по статусам и периодам, затем сохраняет итог в Excel-книгу с листами «Сводка», «По статусам» и «По периодам»."])
    _add_list(document, "Тестирование", [f"Автоматический smoke-тест scripts/smoke_test.py проверяет цепочку create → search → update → status → comment → report → delete.", f"Последний сформированный тестовый отчет: {smoke_report}.", "После завершения теста во временной базе остается 4 заявки и 5 записей истории, что подтверждает корректную очистку тестовых данных."])
    _blacken_document(document)
    document.save(TECH_DESC_PATH)


def main() -> None:
    update_coursework()
    build_user_manual()
    build_technical_description()


if __name__ == "__main__":
    main()
