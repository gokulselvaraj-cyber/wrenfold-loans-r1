"""What the desks can do with inter-library lending; every change is checked against its rules first."""
from datetime import date

from loans.catalogue.desk import CatalogueDesk
from loans.interlending.errors import InterlendingNotFound
from loans.interlending.models import PartnerLibrary, LendingRequest, OutboundParcel, InboundParcel, PartnerInvoice
from loans.interlending.rules import check_lending_request_move, is_past_partner_reply_days
from loans.interlending.stores import PartnerLibraryStore, LendingRequestStore, OutboundParcelStore, InboundParcelStore, PartnerInvoiceStore


class InterlendingDesk:
    """Operations on inter-library lending."""

    def __init__(self) -> None:
        self.partner_libraries = PartnerLibraryStore()
        self.lending_requests = LendingRequestStore()
        self.outbound_parcels = OutboundParcelStore()
        self.inbound_parcels = InboundParcelStore()
        self.partner_invoices = PartnerInvoiceStore()
        self.catalogue_desk = CatalogueDesk()

    def add_partner_library(self, partner_library: PartnerLibrary) -> PartnerLibrary:
        """Check and store a new partner library."""
        partner_library.check()
        self.partner_libraries.add(partner_library)
        return partner_library

    def find_partner_library(self, partner_library_id: str) -> PartnerLibrary:
        """The partner library with this id."""
        partner_library = self.partner_libraries.get(partner_library_id)
        if partner_library is None:
            raise InterlendingNotFound("partner library", partner_library_id)
        return partner_library

    def list_partner_libraries(self, limit: int = 100, offset: int = 0) -> list[PartnerLibrary]:
        """One page of partner libraries, in id order."""
        return self.partner_libraries.page(limit, offset)

    def remove_partner_library(self, partner_library_id: str) -> None:
        """Delete a partner library that exists."""
        self.find_partner_library(partner_library_id)
        self.partner_libraries.remove(partner_library_id)

    def add_lending_request(self, lending_request: LendingRequest) -> LendingRequest:
        """Check and store a new lending request."""
        lending_request.check()
        self.find_partner_library(lending_request.partner_library_id)
        self.catalogue_desk.find_edition(lending_request.edition_id)
        self.lending_requests.add(lending_request)
        return lending_request

    def find_lending_request(self, lending_request_id: str) -> LendingRequest:
        """The lending request with this id."""
        lending_request = self.lending_requests.get(lending_request_id)
        if lending_request is None:
            raise InterlendingNotFound("lending request", lending_request_id)
        return lending_request

    def list_lending_requests(self, limit: int = 100, offset: int = 0) -> list[LendingRequest]:
        """One page of lending requests, in id order."""
        return self.lending_requests.page(limit, offset)

    def lending_requests_for_partner_library_id(self, value: str) -> list[LendingRequest]:
        """The lending requests whose partner_library_id is the given id."""
        return self.lending_requests.by_partner_library_id(value)

    def lending_requests_for_edition_id(self, value: str) -> list[LendingRequest]:
        """The lending requests whose edition_id is the given id."""
        return self.lending_requests.by_edition_id(value)

    def move_lending_request(self, lending_request_id: str, wanted: str) -> LendingRequest:
        """Move a lending request to another status, if the move is allowed."""
        lending_request = self.find_lending_request(lending_request_id)
        check_lending_request_move(lending_request.status, wanted)
        self.lending_requests.set_status(lending_request_id, wanted)
        lending_request.status = wanted
        return lending_request

    def add_outbound_parcel(self, outbound_parcel: OutboundParcel) -> OutboundParcel:
        """Check and store a new outbound parcel."""
        outbound_parcel.check()
        self.find_lending_request(outbound_parcel.lending_request_id)
        self.outbound_parcels.add(outbound_parcel)
        return outbound_parcel

    def find_outbound_parcel(self, outbound_parcel_id: str) -> OutboundParcel:
        """The outbound parcel with this id."""
        outbound_parcel = self.outbound_parcels.get(outbound_parcel_id)
        if outbound_parcel is None:
            raise InterlendingNotFound("outbound parcel", outbound_parcel_id)
        return outbound_parcel

    def list_outbound_parcels(self, limit: int = 100, offset: int = 0) -> list[OutboundParcel]:
        """One page of outbound parcels, in id order."""
        return self.outbound_parcels.page(limit, offset)

    def outbound_parcels_for_lending_request_id(self, value: str) -> list[OutboundParcel]:
        """The outbound parcels whose lending_request_id is the given id."""
        return self.outbound_parcels.by_lending_request_id(value)

    def remove_outbound_parcel(self, outbound_parcel_id: str) -> None:
        """Delete a outbound parcel that exists."""
        self.find_outbound_parcel(outbound_parcel_id)
        self.outbound_parcels.remove(outbound_parcel_id)

    def add_inbound_parcel(self, inbound_parcel: InboundParcel) -> InboundParcel:
        """Check and store a new inbound parcel."""
        inbound_parcel.check()
        self.find_lending_request(inbound_parcel.lending_request_id)
        self.inbound_parcels.add(inbound_parcel)
        return inbound_parcel

    def find_inbound_parcel(self, inbound_parcel_id: str) -> InboundParcel:
        """The inbound parcel with this id."""
        inbound_parcel = self.inbound_parcels.get(inbound_parcel_id)
        if inbound_parcel is None:
            raise InterlendingNotFound("inbound parcel", inbound_parcel_id)
        return inbound_parcel

    def list_inbound_parcels(self, limit: int = 100, offset: int = 0) -> list[InboundParcel]:
        """One page of inbound parcels, in id order."""
        return self.inbound_parcels.page(limit, offset)

    def inbound_parcels_for_lending_request_id(self, value: str) -> list[InboundParcel]:
        """The inbound parcels whose lending_request_id is the given id."""
        return self.inbound_parcels.by_lending_request_id(value)

    def remove_inbound_parcel(self, inbound_parcel_id: str) -> None:
        """Delete a inbound parcel that exists."""
        self.find_inbound_parcel(inbound_parcel_id)
        self.inbound_parcels.remove(inbound_parcel_id)

    def add_partner_invoice(self, partner_invoice: PartnerInvoice) -> PartnerInvoice:
        """Check and store a new partner invoice."""
        partner_invoice.check()
        self.find_partner_library(partner_invoice.partner_library_id)
        self.partner_invoices.add(partner_invoice)
        return partner_invoice

    def find_partner_invoice(self, partner_invoice_id: str) -> PartnerInvoice:
        """The partner invoice with this id."""
        partner_invoice = self.partner_invoices.get(partner_invoice_id)
        if partner_invoice is None:
            raise InterlendingNotFound("partner invoice", partner_invoice_id)
        return partner_invoice

    def list_partner_invoices(self, limit: int = 100, offset: int = 0) -> list[PartnerInvoice]:
        """One page of partner invoices, in id order."""
        return self.partner_invoices.page(limit, offset)

    def partner_invoices_for_partner_library_id(self, value: str) -> list[PartnerInvoice]:
        """The partner invoices whose partner_library_id is the given id."""
        return self.partner_invoices.by_partner_library_id(value)

    def remove_partner_invoice(self, partner_invoice_id: str) -> None:
        """Delete a partner invoice that exists."""
        self.find_partner_invoice(partner_invoice_id)
        self.partner_invoices.remove(partner_invoice_id)

    def lapse_lending_requests(self, today: date) -> int:
        """Move every requested lending request past PARTNER_REPLY_DAYS to lapsed."""
        moved = 0
        for lending_request in self.lending_requests.in_status('requested'):
            if is_past_partner_reply_days(lending_request, today):
                check_lending_request_move(lending_request.status, 'lapsed')
                self.lending_requests.set_status(lending_request.id, 'lapsed')
                moved += 1
        return moved
