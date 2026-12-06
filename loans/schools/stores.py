"""Storage of schools library service in the branch database (tables in sql/schools.sql)."""
from loans.schools.models import SchoolAccount, ExchangeRound, TopicBox, TopicBoxItem, SchoolVisit
from loans.storage import branch_db


class SchoolAccountStore:
    """SchoolAccount records in table schools_school_accounts."""

    def add(self, school_account: SchoolAccount) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO schools_school_accounts (id, school_code, name, pupils, subscribed_until) "
                "VALUES (?, ?, ?, ?, ?)",
                school_account.as_row(),
            )

    def get(self, school_account_id: str) -> SchoolAccount | None:
        with branch_db() as db:
            row = db.execute("SELECT id, school_code, name, pupils, subscribed_until FROM schools_school_accounts WHERE id = ?", (school_account_id,)).fetchone()
        return SchoolAccount.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SchoolAccount]:
        with branch_db() as db:
            rows = db.execute("SELECT id, school_code, name, pupils, subscribed_until FROM schools_school_accounts ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SchoolAccount.from_row(r) for r in rows]

    def remove(self, school_account_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM schools_school_accounts WHERE id = ?", (school_account_id,))


class ExchangeRoundStore:
    """ExchangeRound records in table schools_exchange_rounds."""

    def add(self, exchange_round: ExchangeRound) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO schools_exchange_rounds (id, term_code, starts_on, ends_on) "
                "VALUES (?, ?, ?, ?)",
                exchange_round.as_row(),
            )

    def get(self, exchange_round_id: str) -> ExchangeRound | None:
        with branch_db() as db:
            row = db.execute("SELECT id, term_code, starts_on, ends_on FROM schools_exchange_rounds WHERE id = ?", (exchange_round_id,)).fetchone()
        return ExchangeRound.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ExchangeRound]:
        with branch_db() as db:
            rows = db.execute("SELECT id, term_code, starts_on, ends_on FROM schools_exchange_rounds ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ExchangeRound.from_row(r) for r in rows]

    def remove(self, exchange_round_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM schools_exchange_rounds WHERE id = ?", (exchange_round_id,))


class TopicBoxStore:
    """TopicBox records in table schools_topic_boxes."""

    def add(self, topic_box: TopicBox) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO schools_topic_boxes (id, school_account_id, exchange_round_id, topic_code, status) "
                "VALUES (?, ?, ?, ?, ?)",
                topic_box.as_row(),
            )

    def get(self, topic_box_id: str) -> TopicBox | None:
        with branch_db() as db:
            row = db.execute("SELECT id, school_account_id, exchange_round_id, topic_code, status FROM schools_topic_boxes WHERE id = ?", (topic_box_id,)).fetchone()
        return TopicBox.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[TopicBox]:
        with branch_db() as db:
            rows = db.execute("SELECT id, school_account_id, exchange_round_id, topic_code, status FROM schools_topic_boxes ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [TopicBox.from_row(r) for r in rows]

    def by_school_account_id(self, value: str) -> list[TopicBox]:
        with branch_db() as db:
            rows = db.execute("SELECT id, school_account_id, exchange_round_id, topic_code, status FROM schools_topic_boxes WHERE school_account_id = ? ORDER BY id", (value,)).fetchall()
        return [TopicBox.from_row(r) for r in rows]

    def by_exchange_round_id(self, value: str) -> list[TopicBox]:
        with branch_db() as db:
            rows = db.execute("SELECT id, school_account_id, exchange_round_id, topic_code, status FROM schools_topic_boxes WHERE exchange_round_id = ? ORDER BY id", (value,)).fetchall()
        return [TopicBox.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[TopicBox]:
        with branch_db() as db:
            rows = db.execute("SELECT id, school_account_id, exchange_round_id, topic_code, status FROM schools_topic_boxes WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [TopicBox.from_row(r) for r in rows]

    def set_status(self, topic_box_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE schools_topic_boxes SET status = ? WHERE id = ?", (status, topic_box_id))


class TopicBoxItemStore:
    """TopicBoxItem records in table schools_topic_box_items."""

    def add(self, topic_box_item: TopicBoxItem) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO schools_topic_box_items (id, topic_box_id, copy_id) "
                "VALUES (?, ?, ?)",
                topic_box_item.as_row(),
            )

    def get(self, topic_box_item_id: str) -> TopicBoxItem | None:
        with branch_db() as db:
            row = db.execute("SELECT id, topic_box_id, copy_id FROM schools_topic_box_items WHERE id = ?", (topic_box_item_id,)).fetchone()
        return TopicBoxItem.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[TopicBoxItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, topic_box_id, copy_id FROM schools_topic_box_items ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [TopicBoxItem.from_row(r) for r in rows]

    def by_topic_box_id(self, value: str) -> list[TopicBoxItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, topic_box_id, copy_id FROM schools_topic_box_items WHERE topic_box_id = ? ORDER BY id", (value,)).fetchall()
        return [TopicBoxItem.from_row(r) for r in rows]

    def by_copy_id(self, value: str) -> list[TopicBoxItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, topic_box_id, copy_id FROM schools_topic_box_items WHERE copy_id = ? ORDER BY id", (value,)).fetchall()
        return [TopicBoxItem.from_row(r) for r in rows]

    def remove(self, topic_box_item_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM schools_topic_box_items WHERE id = ?", (topic_box_item_id,))


class SchoolVisitStore:
    """SchoolVisit records in table schools_school_visits."""

    def add(self, school_visit: SchoolVisit) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO schools_school_visits (id, school_account_id, visit_date, classes_seen) "
                "VALUES (?, ?, ?, ?)",
                school_visit.as_row(),
            )

    def get(self, school_visit_id: str) -> SchoolVisit | None:
        with branch_db() as db:
            row = db.execute("SELECT id, school_account_id, visit_date, classes_seen FROM schools_school_visits WHERE id = ?", (school_visit_id,)).fetchone()
        return SchoolVisit.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SchoolVisit]:
        with branch_db() as db:
            rows = db.execute("SELECT id, school_account_id, visit_date, classes_seen FROM schools_school_visits ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SchoolVisit.from_row(r) for r in rows]

    def by_school_account_id(self, value: str) -> list[SchoolVisit]:
        with branch_db() as db:
            rows = db.execute("SELECT id, school_account_id, visit_date, classes_seen FROM schools_school_visits WHERE school_account_id = ? ORDER BY id", (value,)).fetchall()
        return [SchoolVisit.from_row(r) for r in rows]

    def remove(self, school_visit_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM schools_school_visits WHERE id = ?", (school_visit_id,))
