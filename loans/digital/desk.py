"""What the desks can do with digital lending; every change is checked against its rules first."""
from loans.catalogue.desk import CatalogueDesk
from loans.acquisitions.desk import AcquisitionsDesk
from loans.digital.errors import DigitalNotFound
from loans.digital.models import DigitalLicence, DigitalLending, ReaderDevice, LicenceWaitlist, LicenceUsage
from loans.digital.rules import check_max_devices_per_member, check_max_digital_lending_days, check_max_waitlist_per_licence
from loans.digital.stores import DigitalLicenceStore, DigitalLendingStore, ReaderDeviceStore, LicenceWaitlistStore, LicenceUsageStore


class DigitalDesk:
    """Operations on digital lending."""

    def __init__(self) -> None:
        self.digital_licences = DigitalLicenceStore()
        self.digital_lendings = DigitalLendingStore()
        self.reader_devices = ReaderDeviceStore()
        self.licence_waitlists = LicenceWaitlistStore()
        self.licence_usage = LicenceUsageStore()
        self.catalogue_desk = CatalogueDesk()
        self.acquisitions_desk = AcquisitionsDesk()

    def add_digital_licence(self, digital_licence: DigitalLicence) -> DigitalLicence:
        """Check and store a new digital licence."""
        digital_licence.check()
        self.catalogue_desk.find_edition(digital_licence.edition_id)
        self.acquisitions_desk.find_supplier(digital_licence.supplier_id)
        self.digital_licences.add(digital_licence)
        return digital_licence

    def find_digital_licence(self, digital_licence_id: str) -> DigitalLicence:
        """The digital licence with this id."""
        digital_licence = self.digital_licences.get(digital_licence_id)
        if digital_licence is None:
            raise DigitalNotFound("digital licence", digital_licence_id)
        return digital_licence

    def list_digital_licences(self, limit: int = 100, offset: int = 0) -> list[DigitalLicence]:
        """One page of digital licences, in id order."""
        return self.digital_licences.page(limit, offset)

    def digital_licences_for_edition_id(self, value: str) -> list[DigitalLicence]:
        """The digital licences whose edition_id is the given id."""
        return self.digital_licences.by_edition_id(value)

    def digital_licences_for_supplier_id(self, value: str) -> list[DigitalLicence]:
        """The digital licences whose supplier_id is the given id."""
        return self.digital_licences.by_supplier_id(value)

    def remove_digital_licence(self, digital_licence_id: str) -> None:
        """Delete a digital licence that exists."""
        self.find_digital_licence(digital_licence_id)
        self.digital_licences.remove(digital_licence_id)

    def add_digital_lending(self, digital_lending: DigitalLending) -> DigitalLending:
        """Check and store a new digital lending."""
        digital_lending.check()
        self.find_digital_licence(digital_lending.digital_licence_id)
        check_max_digital_lending_days(digital_lending)
        self.digital_lendings.add(digital_lending)
        return digital_lending

    def find_digital_lending(self, digital_lending_id: str) -> DigitalLending:
        """The digital lending with this id."""
        digital_lending = self.digital_lendings.get(digital_lending_id)
        if digital_lending is None:
            raise DigitalNotFound("digital lending", digital_lending_id)
        return digital_lending

    def list_digital_lendings(self, limit: int = 100, offset: int = 0) -> list[DigitalLending]:
        """One page of digital lendings, in id order."""
        return self.digital_lendings.page(limit, offset)

    def digital_lendings_for_digital_licence_id(self, value: str) -> list[DigitalLending]:
        """The digital lendings whose digital_licence_id is the given id."""
        return self.digital_lendings.by_digital_licence_id(value)

    def remove_digital_lending(self, digital_lending_id: str) -> None:
        """Delete a digital lending that exists."""
        self.find_digital_lending(digital_lending_id)
        self.digital_lendings.remove(digital_lending_id)

    def add_reader_device(self, reader_device: ReaderDevice) -> ReaderDevice:
        """Check and store a new reader device."""
        reader_device.check()
        check_max_devices_per_member(len(self.reader_devices.by_member_id(reader_device.member_id)))
        self.reader_devices.add(reader_device)
        return reader_device

    def find_reader_device(self, reader_device_id: str) -> ReaderDevice:
        """The reader device with this id."""
        reader_device = self.reader_devices.get(reader_device_id)
        if reader_device is None:
            raise DigitalNotFound("reader device", reader_device_id)
        return reader_device

    def list_reader_devices(self, limit: int = 100, offset: int = 0) -> list[ReaderDevice]:
        """One page of reader devices, in id order."""
        return self.reader_devices.page(limit, offset)

    def remove_reader_device(self, reader_device_id: str) -> None:
        """Delete a reader device that exists."""
        self.find_reader_device(reader_device_id)
        self.reader_devices.remove(reader_device_id)

    def add_licence_waitlist(self, licence_waitlist: LicenceWaitlist) -> LicenceWaitlist:
        """Check and store a new licence waitlist."""
        licence_waitlist.check()
        self.find_digital_licence(licence_waitlist.digital_licence_id)
        check_max_waitlist_per_licence(len(self.licence_waitlists.by_digital_licence_id(licence_waitlist.digital_licence_id)))
        self.licence_waitlists.add(licence_waitlist)
        return licence_waitlist

    def find_licence_waitlist(self, licence_waitlist_id: str) -> LicenceWaitlist:
        """The licence waitlist with this id."""
        licence_waitlist = self.licence_waitlists.get(licence_waitlist_id)
        if licence_waitlist is None:
            raise DigitalNotFound("licence waitlist", licence_waitlist_id)
        return licence_waitlist

    def list_licence_waitlists(self, limit: int = 100, offset: int = 0) -> list[LicenceWaitlist]:
        """One page of licence waitlists, in id order."""
        return self.licence_waitlists.page(limit, offset)

    def licence_waitlists_for_digital_licence_id(self, value: str) -> list[LicenceWaitlist]:
        """The licence waitlists whose digital_licence_id is the given id."""
        return self.licence_waitlists.by_digital_licence_id(value)

    def remove_licence_waitlist(self, licence_waitlist_id: str) -> None:
        """Delete a licence waitlist that exists."""
        self.find_licence_waitlist(licence_waitlist_id)
        self.licence_waitlists.remove(licence_waitlist_id)

    def add_licence_usage(self, licence_usage: LicenceUsage) -> LicenceUsage:
        """Check and store a new licence usage."""
        licence_usage.check()
        self.find_digital_licence(licence_usage.digital_licence_id)
        self.licence_usage.add(licence_usage)
        return licence_usage

    def find_licence_usage(self, licence_usage_id: str) -> LicenceUsage:
        """The licence usage with this id."""
        licence_usage = self.licence_usage.get(licence_usage_id)
        if licence_usage is None:
            raise DigitalNotFound("licence usage", licence_usage_id)
        return licence_usage

    def list_licence_usage(self, limit: int = 100, offset: int = 0) -> list[LicenceUsage]:
        """One page of licence usage, in id order."""
        return self.licence_usage.page(limit, offset)

    def licence_usage_for_digital_licence_id(self, value: str) -> list[LicenceUsage]:
        """The licence usage whose digital_licence_id is the given id."""
        return self.licence_usage.by_digital_licence_id(value)

    def remove_licence_usage(self, licence_usage_id: str) -> None:
        """Delete a licence usage that exists."""
        self.find_licence_usage(licence_usage_id)
        self.licence_usage.remove(licence_usage_id)
