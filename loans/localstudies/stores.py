"""Storage of local studies in the branch database (tables in sql/localstudies.sql)."""
from loans.localstudies.models import ArchiveCollection, ArchiveBox, ArchiveItem, ReadingRoomRequest, DigitisationJob
from loans.storage import branch_db


class ArchiveCollectionStore:
    """ArchiveCollection records in table localstudies_archive_collections."""

    def add(self, archive_collection: ArchiveCollection) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO localstudies_archive_collections (id, code, title, date_range, access_code) "
                "VALUES (?, ?, ?, ?, ?)",
                archive_collection.as_row(),
            )

    def get(self, archive_collection_id: str) -> ArchiveCollection | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, title, date_range, access_code FROM localstudies_archive_collections WHERE id = ?", (archive_collection_id,)).fetchone()
        return ArchiveCollection.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ArchiveCollection]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, title, date_range, access_code FROM localstudies_archive_collections ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ArchiveCollection.from_row(r) for r in rows]

    def remove(self, archive_collection_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM localstudies_archive_collections WHERE id = ?", (archive_collection_id,))


class ArchiveBoxStore:
    """ArchiveBox records in table localstudies_archive_boxes."""

    def add(self, archive_box: ArchiveBox) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO localstudies_archive_boxes (id, archive_collection_id, box_label, store_location) "
                "VALUES (?, ?, ?, ?)",
                archive_box.as_row(),
            )

    def get(self, archive_box_id: str) -> ArchiveBox | None:
        with branch_db() as db:
            row = db.execute("SELECT id, archive_collection_id, box_label, store_location FROM localstudies_archive_boxes WHERE id = ?", (archive_box_id,)).fetchone()
        return ArchiveBox.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ArchiveBox]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_collection_id, box_label, store_location FROM localstudies_archive_boxes ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ArchiveBox.from_row(r) for r in rows]

    def by_archive_collection_id(self, value: str) -> list[ArchiveBox]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_collection_id, box_label, store_location FROM localstudies_archive_boxes WHERE archive_collection_id = ? ORDER BY id", (value,)).fetchall()
        return [ArchiveBox.from_row(r) for r in rows]

    def remove(self, archive_box_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM localstudies_archive_boxes WHERE id = ?", (archive_box_id,))


class ArchiveItemStore:
    """ArchiveItem records in table localstudies_archive_items."""

    def add(self, archive_item: ArchiveItem) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO localstudies_archive_items (id, archive_box_id, item_label, description, fragile) "
                "VALUES (?, ?, ?, ?, ?)",
                archive_item.as_row(),
            )

    def get(self, archive_item_id: str) -> ArchiveItem | None:
        with branch_db() as db:
            row = db.execute("SELECT id, archive_box_id, item_label, description, fragile FROM localstudies_archive_items WHERE id = ?", (archive_item_id,)).fetchone()
        return ArchiveItem.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ArchiveItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_box_id, item_label, description, fragile FROM localstudies_archive_items ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ArchiveItem.from_row(r) for r in rows]

    def by_archive_box_id(self, value: str) -> list[ArchiveItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_box_id, item_label, description, fragile FROM localstudies_archive_items WHERE archive_box_id = ? ORDER BY id", (value,)).fetchall()
        return [ArchiveItem.from_row(r) for r in rows]

    def remove(self, archive_item_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM localstudies_archive_items WHERE id = ?", (archive_item_id,))


class ReadingRoomRequestStore:
    """ReadingRoomRequest records in table localstudies_reading_room_requests."""

    def add(self, reading_room_request: ReadingRoomRequest) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO localstudies_reading_room_requests (id, archive_item_id, member_id, requested_for, status) "
                "VALUES (?, ?, ?, ?, ?)",
                reading_room_request.as_row(),
            )

    def get(self, reading_room_request_id: str) -> ReadingRoomRequest | None:
        with branch_db() as db:
            row = db.execute("SELECT id, archive_item_id, member_id, requested_for, status FROM localstudies_reading_room_requests WHERE id = ?", (reading_room_request_id,)).fetchone()
        return ReadingRoomRequest.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ReadingRoomRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_item_id, member_id, requested_for, status FROM localstudies_reading_room_requests ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ReadingRoomRequest.from_row(r) for r in rows]

    def by_archive_item_id(self, value: str) -> list[ReadingRoomRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_item_id, member_id, requested_for, status FROM localstudies_reading_room_requests WHERE archive_item_id = ? ORDER BY id", (value,)).fetchall()
        return [ReadingRoomRequest.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[ReadingRoomRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_item_id, member_id, requested_for, status FROM localstudies_reading_room_requests WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [ReadingRoomRequest.from_row(r) for r in rows]

    def set_status(self, reading_room_request_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE localstudies_reading_room_requests SET status = ? WHERE id = ?", (status, reading_room_request_id))


class DigitisationJobStore:
    """DigitisationJob records in table localstudies_digitisation_jobs."""

    def add(self, digitisation_job: DigitisationJob) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO localstudies_digitisation_jobs (id, archive_item_id, requested_on, pages, status) "
                "VALUES (?, ?, ?, ?, ?)",
                digitisation_job.as_row(),
            )

    def get(self, digitisation_job_id: str) -> DigitisationJob | None:
        with branch_db() as db:
            row = db.execute("SELECT id, archive_item_id, requested_on, pages, status FROM localstudies_digitisation_jobs WHERE id = ?", (digitisation_job_id,)).fetchone()
        return DigitisationJob.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[DigitisationJob]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_item_id, requested_on, pages, status FROM localstudies_digitisation_jobs ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [DigitisationJob.from_row(r) for r in rows]

    def by_archive_item_id(self, value: str) -> list[DigitisationJob]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_item_id, requested_on, pages, status FROM localstudies_digitisation_jobs WHERE archive_item_id = ? ORDER BY id", (value,)).fetchall()
        return [DigitisationJob.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[DigitisationJob]:
        with branch_db() as db:
            rows = db.execute("SELECT id, archive_item_id, requested_on, pages, status FROM localstudies_digitisation_jobs WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [DigitisationJob.from_row(r) for r in rows]

    def set_status(self, digitisation_job_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE localstudies_digitisation_jobs SET status = ? WHERE id = ?", (status, digitisation_job_id))
