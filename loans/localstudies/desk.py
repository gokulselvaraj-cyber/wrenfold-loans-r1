"""What the desks can do with local studies; every change is checked against its rules first."""
from loans.localstudies.errors import LocalstudiesNotFound
from loans.localstudies.models import ArchiveCollection, ArchiveBox, ArchiveItem, ReadingRoomRequest, DigitisationJob
from loans.localstudies.rules import check_digitisation_job_move, check_max_items_per_archive_box, check_max_reading_room_requests_per_item, check_reading_room_request_move
from loans.localstudies.stores import ArchiveCollectionStore, ArchiveBoxStore, ArchiveItemStore, ReadingRoomRequestStore, DigitisationJobStore


class LocalstudiesDesk:
    """Operations on local studies."""

    def __init__(self) -> None:
        self.archive_collections = ArchiveCollectionStore()
        self.archive_boxes = ArchiveBoxStore()
        self.archive_items = ArchiveItemStore()
        self.reading_room_requests = ReadingRoomRequestStore()
        self.digitisation_jobs = DigitisationJobStore()

    def add_archive_collection(self, archive_collection: ArchiveCollection) -> ArchiveCollection:
        """Check and store a new archive collection."""
        archive_collection.check()
        self.archive_collections.add(archive_collection)
        return archive_collection

    def find_archive_collection(self, archive_collection_id: str) -> ArchiveCollection:
        """The archive collection with this id."""
        archive_collection = self.archive_collections.get(archive_collection_id)
        if archive_collection is None:
            raise LocalstudiesNotFound("archive collection", archive_collection_id)
        return archive_collection

    def list_archive_collections(self, limit: int = 100, offset: int = 0) -> list[ArchiveCollection]:
        """One page of archive collections, in id order."""
        return self.archive_collections.page(limit, offset)

    def remove_archive_collection(self, archive_collection_id: str) -> None:
        """Delete a archive collection that exists."""
        self.find_archive_collection(archive_collection_id)
        self.archive_collections.remove(archive_collection_id)

    def add_archive_box(self, archive_box: ArchiveBox) -> ArchiveBox:
        """Check and store a new archive box."""
        archive_box.check()
        self.find_archive_collection(archive_box.archive_collection_id)
        self.archive_boxes.add(archive_box)
        return archive_box

    def find_archive_box(self, archive_box_id: str) -> ArchiveBox:
        """The archive box with this id."""
        archive_box = self.archive_boxes.get(archive_box_id)
        if archive_box is None:
            raise LocalstudiesNotFound("archive box", archive_box_id)
        return archive_box

    def list_archive_boxes(self, limit: int = 100, offset: int = 0) -> list[ArchiveBox]:
        """One page of archive boxes, in id order."""
        return self.archive_boxes.page(limit, offset)

    def archive_boxes_for_archive_collection_id(self, value: str) -> list[ArchiveBox]:
        """The archive boxes whose archive_collection_id is the given id."""
        return self.archive_boxes.by_archive_collection_id(value)

    def remove_archive_box(self, archive_box_id: str) -> None:
        """Delete a archive box that exists."""
        self.find_archive_box(archive_box_id)
        self.archive_boxes.remove(archive_box_id)

    def add_archive_item(self, archive_item: ArchiveItem) -> ArchiveItem:
        """Check and store a new archive item."""
        archive_item.check()
        self.find_archive_box(archive_item.archive_box_id)
        check_max_items_per_archive_box(len(self.archive_items.by_archive_box_id(archive_item.archive_box_id)))
        self.archive_items.add(archive_item)
        return archive_item

    def find_archive_item(self, archive_item_id: str) -> ArchiveItem:
        """The archive item with this id."""
        archive_item = self.archive_items.get(archive_item_id)
        if archive_item is None:
            raise LocalstudiesNotFound("archive item", archive_item_id)
        return archive_item

    def list_archive_items(self, limit: int = 100, offset: int = 0) -> list[ArchiveItem]:
        """One page of archive items, in id order."""
        return self.archive_items.page(limit, offset)

    def archive_items_for_archive_box_id(self, value: str) -> list[ArchiveItem]:
        """The archive items whose archive_box_id is the given id."""
        return self.archive_items.by_archive_box_id(value)

    def remove_archive_item(self, archive_item_id: str) -> None:
        """Delete a archive item that exists."""
        self.find_archive_item(archive_item_id)
        self.archive_items.remove(archive_item_id)

    def add_reading_room_request(self, reading_room_request: ReadingRoomRequest) -> ReadingRoomRequest:
        """Check and store a new reading room request."""
        reading_room_request.check()
        self.find_archive_item(reading_room_request.archive_item_id)
        check_max_reading_room_requests_per_item(len(self.reading_room_requests.by_archive_item_id(reading_room_request.archive_item_id)))
        self.reading_room_requests.add(reading_room_request)
        return reading_room_request

    def find_reading_room_request(self, reading_room_request_id: str) -> ReadingRoomRequest:
        """The reading room request with this id."""
        reading_room_request = self.reading_room_requests.get(reading_room_request_id)
        if reading_room_request is None:
            raise LocalstudiesNotFound("reading room request", reading_room_request_id)
        return reading_room_request

    def list_reading_room_requests(self, limit: int = 100, offset: int = 0) -> list[ReadingRoomRequest]:
        """One page of reading room requests, in id order."""
        return self.reading_room_requests.page(limit, offset)

    def reading_room_requests_for_archive_item_id(self, value: str) -> list[ReadingRoomRequest]:
        """The reading room requests whose archive_item_id is the given id."""
        return self.reading_room_requests.by_archive_item_id(value)

    def move_reading_room_request(self, reading_room_request_id: str, wanted: str) -> ReadingRoomRequest:
        """Move a reading room request to another status, if the move is allowed."""
        reading_room_request = self.find_reading_room_request(reading_room_request_id)
        check_reading_room_request_move(reading_room_request.status, wanted)
        self.reading_room_requests.set_status(reading_room_request_id, wanted)
        reading_room_request.status = wanted
        return reading_room_request

    def add_digitisation_job(self, digitisation_job: DigitisationJob) -> DigitisationJob:
        """Check and store a new digitisation job."""
        digitisation_job.check()
        self.find_archive_item(digitisation_job.archive_item_id)
        self.digitisation_jobs.add(digitisation_job)
        return digitisation_job

    def find_digitisation_job(self, digitisation_job_id: str) -> DigitisationJob:
        """The digitisation job with this id."""
        digitisation_job = self.digitisation_jobs.get(digitisation_job_id)
        if digitisation_job is None:
            raise LocalstudiesNotFound("digitisation job", digitisation_job_id)
        return digitisation_job

    def list_digitisation_jobs(self, limit: int = 100, offset: int = 0) -> list[DigitisationJob]:
        """One page of digitisation jobs, in id order."""
        return self.digitisation_jobs.page(limit, offset)

    def digitisation_jobs_for_archive_item_id(self, value: str) -> list[DigitisationJob]:
        """The digitisation jobs whose archive_item_id is the given id."""
        return self.digitisation_jobs.by_archive_item_id(value)

    def move_digitisation_job(self, digitisation_job_id: str, wanted: str) -> DigitisationJob:
        """Move a digitisation job to another status, if the move is allowed."""
        digitisation_job = self.find_digitisation_job(digitisation_job_id)
        check_digitisation_job_move(digitisation_job.status, wanted)
        self.digitisation_jobs.set_status(digitisation_job_id, wanted)
        digitisation_job.status = wanted
        return digitisation_job
