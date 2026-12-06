"""Storage of catalogue in the branch database (tables in sql/catalogue.sql)."""
from loans.catalogue.models import Subject, Work, Series, Edition, Copy
from loans.storage import branch_db


class SubjectStore:
    """Subject records in table catalogue_subjects."""

    def add(self, subject: Subject) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO catalogue_subjects (id, code, label, parent_id) "
                "VALUES (?, ?, ?, ?)",
                subject.as_row(),
            )

    def get(self, subject_id: str) -> Subject | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, parent_id FROM catalogue_subjects WHERE id = ?", (subject_id,)).fetchone()
        return Subject.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Subject]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, parent_id FROM catalogue_subjects ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Subject.from_row(r) for r in rows]

    def by_parent_id(self, value: str) -> list[Subject]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, parent_id FROM catalogue_subjects WHERE parent_id = ? ORDER BY id", (value,)).fetchall()
        return [Subject.from_row(r) for r in rows]

    def remove(self, subject_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM catalogue_subjects WHERE id = ?", (subject_id,))


class WorkStore:
    """Work records in table catalogue_works."""

    def add(self, work: Work) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO catalogue_works (id, title, author_name, subject_id, first_published, language_code) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                work.as_row(),
            )

    def get(self, work_id: str) -> Work | None:
        with branch_db() as db:
            row = db.execute("SELECT id, title, author_name, subject_id, first_published, language_code FROM catalogue_works WHERE id = ?", (work_id,)).fetchone()
        return Work.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Work]:
        with branch_db() as db:
            rows = db.execute("SELECT id, title, author_name, subject_id, first_published, language_code FROM catalogue_works ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Work.from_row(r) for r in rows]

    def by_subject_id(self, value: str) -> list[Work]:
        with branch_db() as db:
            rows = db.execute("SELECT id, title, author_name, subject_id, first_published, language_code FROM catalogue_works WHERE subject_id = ? ORDER BY id", (value,)).fetchall()
        return [Work.from_row(r) for r in rows]

    def remove(self, work_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM catalogue_works WHERE id = ?", (work_id,))


class SeriesStore:
    """Series records in table catalogue_series."""

    def add(self, series: Series) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO catalogue_series (id, name, publisher, planned_volumes) "
                "VALUES (?, ?, ?, ?)",
                series.as_row(),
            )

    def get(self, series_id: str) -> Series | None:
        with branch_db() as db:
            row = db.execute("SELECT id, name, publisher, planned_volumes FROM catalogue_series WHERE id = ?", (series_id,)).fetchone()
        return Series.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Series]:
        with branch_db() as db:
            rows = db.execute("SELECT id, name, publisher, planned_volumes FROM catalogue_series ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Series.from_row(r) for r in rows]

    def remove(self, series_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM catalogue_series WHERE id = ?", (series_id,))


class EditionStore:
    """Edition records in table catalogue_editions."""

    def add(self, edition: Edition) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO catalogue_editions (id, work_id, publisher, published_year, format_code, page_count, series_id) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                edition.as_row(),
            )

    def get(self, edition_id: str) -> Edition | None:
        with branch_db() as db:
            row = db.execute("SELECT id, work_id, publisher, published_year, format_code, page_count, series_id FROM catalogue_editions WHERE id = ?", (edition_id,)).fetchone()
        return Edition.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Edition]:
        with branch_db() as db:
            rows = db.execute("SELECT id, work_id, publisher, published_year, format_code, page_count, series_id FROM catalogue_editions ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Edition.from_row(r) for r in rows]

    def by_work_id(self, value: str) -> list[Edition]:
        with branch_db() as db:
            rows = db.execute("SELECT id, work_id, publisher, published_year, format_code, page_count, series_id FROM catalogue_editions WHERE work_id = ? ORDER BY id", (value,)).fetchall()
        return [Edition.from_row(r) for r in rows]

    def by_series_id(self, value: str) -> list[Edition]:
        with branch_db() as db:
            rows = db.execute("SELECT id, work_id, publisher, published_year, format_code, page_count, series_id FROM catalogue_editions WHERE series_id = ? ORDER BY id", (value,)).fetchall()
        return [Edition.from_row(r) for r in rows]

    def remove(self, edition_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM catalogue_editions WHERE id = ?", (edition_id,))


class CopyStore:
    """Copy records in table catalogue_copies."""

    def add(self, copy: Copy) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO catalogue_copies (id, edition_id, branch_code, shelf_mark, acquired_on, status) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                copy.as_row(),
            )

    def get(self, copy_id: str) -> Copy | None:
        with branch_db() as db:
            row = db.execute("SELECT id, edition_id, branch_code, shelf_mark, acquired_on, status FROM catalogue_copies WHERE id = ?", (copy_id,)).fetchone()
        return Copy.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Copy]:
        with branch_db() as db:
            rows = db.execute("SELECT id, edition_id, branch_code, shelf_mark, acquired_on, status FROM catalogue_copies ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Copy.from_row(r) for r in rows]

    def by_edition_id(self, value: str) -> list[Copy]:
        with branch_db() as db:
            rows = db.execute("SELECT id, edition_id, branch_code, shelf_mark, acquired_on, status FROM catalogue_copies WHERE edition_id = ? ORDER BY id", (value,)).fetchall()
        return [Copy.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[Copy]:
        with branch_db() as db:
            rows = db.execute("SELECT id, edition_id, branch_code, shelf_mark, acquired_on, status FROM catalogue_copies WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [Copy.from_row(r) for r in rows]

    def set_status(self, copy_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE catalogue_copies SET status = ? WHERE id = ?", (status, copy_id))
