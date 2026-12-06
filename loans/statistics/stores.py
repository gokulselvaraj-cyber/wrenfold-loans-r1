"""Storage of statistics in the branch database (tables in sql/statistics.sql)."""
from loans.statistics.models import DailyFootfall, IssueTally, EnquiryTally, WifiSessionTally, MonthlyReturn
from loans.storage import branch_db


class DailyFootfallStore:
    """DailyFootfall records in table statistics_daily_footfall."""

    def add(self, daily_footfall: DailyFootfall) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO statistics_daily_footfall (id, branch_id, counted_on, visitors) "
                "VALUES (?, ?, ?, ?)",
                daily_footfall.as_row(),
            )

    def get(self, daily_footfall_id: str) -> DailyFootfall | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, counted_on, visitors FROM statistics_daily_footfall WHERE id = ?", (daily_footfall_id,)).fetchone()
        return DailyFootfall.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[DailyFootfall]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, counted_on, visitors FROM statistics_daily_footfall ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [DailyFootfall.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[DailyFootfall]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, counted_on, visitors FROM statistics_daily_footfall WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [DailyFootfall.from_row(r) for r in rows]

    def remove(self, daily_footfall_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM statistics_daily_footfall WHERE id = ?", (daily_footfall_id,))


class IssueTallyStore:
    """IssueTally records in table statistics_issue_tallies."""

    def add(self, issue_tally: IssueTally) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO statistics_issue_tallies (id, branch_id, counted_on, issues, returns) "
                "VALUES (?, ?, ?, ?, ?)",
                issue_tally.as_row(),
            )

    def get(self, issue_tally_id: str) -> IssueTally | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, counted_on, issues, returns FROM statistics_issue_tallies WHERE id = ?", (issue_tally_id,)).fetchone()
        return IssueTally.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[IssueTally]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, counted_on, issues, returns FROM statistics_issue_tallies ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [IssueTally.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[IssueTally]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, counted_on, issues, returns FROM statistics_issue_tallies WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [IssueTally.from_row(r) for r in rows]

    def remove(self, issue_tally_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM statistics_issue_tallies WHERE id = ?", (issue_tally_id,))


class EnquiryTallyStore:
    """EnquiryTally records in table statistics_enquiry_tallies."""

    def add(self, enquiry_tally: EnquiryTally) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO statistics_enquiry_tallies (id, branch_id, counted_on, enquiries, channel_code) "
                "VALUES (?, ?, ?, ?, ?)",
                enquiry_tally.as_row(),
            )

    def get(self, enquiry_tally_id: str) -> EnquiryTally | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, counted_on, enquiries, channel_code FROM statistics_enquiry_tallies WHERE id = ?", (enquiry_tally_id,)).fetchone()
        return EnquiryTally.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[EnquiryTally]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, counted_on, enquiries, channel_code FROM statistics_enquiry_tallies ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [EnquiryTally.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[EnquiryTally]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, counted_on, enquiries, channel_code FROM statistics_enquiry_tallies WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [EnquiryTally.from_row(r) for r in rows]

    def remove(self, enquiry_tally_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM statistics_enquiry_tallies WHERE id = ?", (enquiry_tally_id,))


class WifiSessionTallyStore:
    """WifiSessionTally records in table statistics_wifi_session_tallies."""

    def add(self, wifi_session_tally: WifiSessionTally) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO statistics_wifi_session_tallies (id, branch_id, counted_on, sessions) "
                "VALUES (?, ?, ?, ?)",
                wifi_session_tally.as_row(),
            )

    def get(self, wifi_session_tally_id: str) -> WifiSessionTally | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, counted_on, sessions FROM statistics_wifi_session_tallies WHERE id = ?", (wifi_session_tally_id,)).fetchone()
        return WifiSessionTally.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[WifiSessionTally]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, counted_on, sessions FROM statistics_wifi_session_tallies ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [WifiSessionTally.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[WifiSessionTally]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, counted_on, sessions FROM statistics_wifi_session_tallies WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [WifiSessionTally.from_row(r) for r in rows]

    def remove(self, wifi_session_tally_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM statistics_wifi_session_tallies WHERE id = ?", (wifi_session_tally_id,))


class MonthlyReturnStore:
    """MonthlyReturn records in table statistics_monthly_returns."""

    def add(self, monthly_return: MonthlyReturn) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO statistics_monthly_returns (id, return_month, prepared_on, status) "
                "VALUES (?, ?, ?, ?)",
                monthly_return.as_row(),
            )

    def get(self, monthly_return_id: str) -> MonthlyReturn | None:
        with branch_db() as db:
            row = db.execute("SELECT id, return_month, prepared_on, status FROM statistics_monthly_returns WHERE id = ?", (monthly_return_id,)).fetchone()
        return MonthlyReturn.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[MonthlyReturn]:
        with branch_db() as db:
            rows = db.execute("SELECT id, return_month, prepared_on, status FROM statistics_monthly_returns ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [MonthlyReturn.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[MonthlyReturn]:
        with branch_db() as db:
            rows = db.execute("SELECT id, return_month, prepared_on, status FROM statistics_monthly_returns WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [MonthlyReturn.from_row(r) for r in rows]

    def set_status(self, monthly_return_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE statistics_monthly_returns SET status = ? WHERE id = ?", (status, monthly_return_id))
