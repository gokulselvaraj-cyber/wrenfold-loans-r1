"""What the desks can do with catalogue; every change is checked against its rules first."""
from loans.catalogue.errors import CatalogueNotFound
from loans.catalogue.models import Subject, Work, Series, Edition, Copy
from loans.catalogue.rules import check_copy_move, check_max_copies_per_edition, check_max_edition_pages
from loans.catalogue.stores import SubjectStore, WorkStore, SeriesStore, EditionStore, CopyStore


class CatalogueDesk:
    """Operations on catalogue."""

    def __init__(self) -> None:
        self.subjects = SubjectStore()
        self.works = WorkStore()
        self.series = SeriesStore()
        self.editions = EditionStore()
        self.copies = CopyStore()

    def add_subject(self, subject: Subject) -> Subject:
        """Check and store a new subject."""
        subject.check()
        if subject.parent_id is not None:
            self.find_subject(subject.parent_id)
        self.subjects.add(subject)
        return subject

    def find_subject(self, subject_id: str) -> Subject:
        """The subject with this id."""
        subject = self.subjects.get(subject_id)
        if subject is None:
            raise CatalogueNotFound("subject", subject_id)
        return subject

    def list_subjects(self, limit: int = 100, offset: int = 0) -> list[Subject]:
        """One page of subjects, in id order."""
        return self.subjects.page(limit, offset)

    def subjects_for_parent_id(self, value: str) -> list[Subject]:
        """The subjects whose parent_id is the given id."""
        return self.subjects.by_parent_id(value)

    def remove_subject(self, subject_id: str) -> None:
        """Delete a subject that exists."""
        self.find_subject(subject_id)
        self.subjects.remove(subject_id)

    def add_work(self, work: Work) -> Work:
        """Check and store a new work."""
        work.check()
        self.find_subject(work.subject_id)
        self.works.add(work)
        return work

    def find_work(self, work_id: str) -> Work:
        """The work with this id."""
        work = self.works.get(work_id)
        if work is None:
            raise CatalogueNotFound("work", work_id)
        return work

    def list_works(self, limit: int = 100, offset: int = 0) -> list[Work]:
        """One page of works, in id order."""
        return self.works.page(limit, offset)

    def works_for_subject_id(self, value: str) -> list[Work]:
        """The works whose subject_id is the given id."""
        return self.works.by_subject_id(value)

    def remove_work(self, work_id: str) -> None:
        """Delete a work that exists."""
        self.find_work(work_id)
        self.works.remove(work_id)

    def add_series(self, series: Series) -> Series:
        """Check and store a new series."""
        series.check()
        self.series.add(series)
        return series

    def find_series(self, series_id: str) -> Series:
        """The series with this id."""
        series = self.series.get(series_id)
        if series is None:
            raise CatalogueNotFound("series", series_id)
        return series

    def list_series(self, limit: int = 100, offset: int = 0) -> list[Series]:
        """One page of series, in id order."""
        return self.series.page(limit, offset)

    def remove_series(self, series_id: str) -> None:
        """Delete a series that exists."""
        self.find_series(series_id)
        self.series.remove(series_id)

    def add_edition(self, edition: Edition) -> Edition:
        """Check and store a new edition."""
        edition.check()
        self.find_work(edition.work_id)
        if edition.series_id is not None:
            self.find_series(edition.series_id)
        check_max_edition_pages(edition)
        self.editions.add(edition)
        return edition

    def find_edition(self, edition_id: str) -> Edition:
        """The edition with this id."""
        edition = self.editions.get(edition_id)
        if edition is None:
            raise CatalogueNotFound("edition", edition_id)
        return edition

    def list_editions(self, limit: int = 100, offset: int = 0) -> list[Edition]:
        """One page of editions, in id order."""
        return self.editions.page(limit, offset)

    def editions_for_work_id(self, value: str) -> list[Edition]:
        """The editions whose work_id is the given id."""
        return self.editions.by_work_id(value)

    def editions_for_series_id(self, value: str) -> list[Edition]:
        """The editions whose series_id is the given id."""
        return self.editions.by_series_id(value)

    def remove_edition(self, edition_id: str) -> None:
        """Delete a edition that exists."""
        self.find_edition(edition_id)
        self.editions.remove(edition_id)

    def add_copy(self, copy: Copy) -> Copy:
        """Check and store a new copy."""
        copy.check()
        self.find_edition(copy.edition_id)
        check_max_copies_per_edition(len(self.copies.by_edition_id(copy.edition_id)))
        self.copies.add(copy)
        return copy

    def find_copy(self, copy_id: str) -> Copy:
        """The copy with this id."""
        copy = self.copies.get(copy_id)
        if copy is None:
            raise CatalogueNotFound("copy", copy_id)
        return copy

    def list_copies(self, limit: int = 100, offset: int = 0) -> list[Copy]:
        """One page of copies, in id order."""
        return self.copies.page(limit, offset)

    def copies_for_edition_id(self, value: str) -> list[Copy]:
        """The copies whose edition_id is the given id."""
        return self.copies.by_edition_id(value)

    def move_copy(self, copy_id: str, wanted: str) -> Copy:
        """Move a copy to another status, if the move is allowed."""
        copy = self.find_copy(copy_id)
        check_copy_move(copy.status, wanted)
        self.copies.set_status(copy_id, wanted)
        copy.status = wanted
        return copy
