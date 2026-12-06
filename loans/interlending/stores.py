"""Storage of inter-library lending in the branch database (tables in sql/interlending.sql)."""
from loans.interlending.models import PartnerLibrary, LendingRequest, OutboundParcel, InboundParcel, PartnerInvoice
from loans.storage import branch_db


class PartnerLibraryStore:
    """PartnerLibrary records in table interlending_partner_libraries."""

    def add(self, partner_library: PartnerLibrary) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO interlending_partner_libraries (id, code, name, network_code) "
                "VALUES (?, ?, ?, ?)",
                partner_library.as_row(),
            )

    def get(self, partner_library_id: str) -> PartnerLibrary | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, name, network_code FROM interlending_partner_libraries WHERE id = ?", (partner_library_id,)).fetchone()
        return PartnerLibrary.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PartnerLibrary]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, name, network_code FROM interlending_partner_libraries ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PartnerLibrary.from_row(r) for r in rows]

    def remove(self, partner_library_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM interlending_partner_libraries WHERE id = ?", (partner_library_id,))


class LendingRequestStore:
    """LendingRequest records in table interlending_lending_requests."""

    def add(self, lending_request: LendingRequest) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO interlending_lending_requests (id, partner_library_id, edition_id, member_id, requested_on, status) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                lending_request.as_row(),
            )

    def get(self, lending_request_id: str) -> LendingRequest | None:
        with branch_db() as db:
            row = db.execute("SELECT id, partner_library_id, edition_id, member_id, requested_on, status FROM interlending_lending_requests WHERE id = ?", (lending_request_id,)).fetchone()
        return LendingRequest.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[LendingRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, partner_library_id, edition_id, member_id, requested_on, status FROM interlending_lending_requests ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [LendingRequest.from_row(r) for r in rows]

    def by_partner_library_id(self, value: str) -> list[LendingRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, partner_library_id, edition_id, member_id, requested_on, status FROM interlending_lending_requests WHERE partner_library_id = ? ORDER BY id", (value,)).fetchall()
        return [LendingRequest.from_row(r) for r in rows]

    def by_edition_id(self, value: str) -> list[LendingRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, partner_library_id, edition_id, member_id, requested_on, status FROM interlending_lending_requests WHERE edition_id = ? ORDER BY id", (value,)).fetchall()
        return [LendingRequest.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[LendingRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, partner_library_id, edition_id, member_id, requested_on, status FROM interlending_lending_requests WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [LendingRequest.from_row(r) for r in rows]

    def set_status(self, lending_request_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE interlending_lending_requests SET status = ? WHERE id = ?", (status, lending_request_id))


class OutboundParcelStore:
    """OutboundParcel records in table interlending_outbound_parcels."""

    def add(self, outbound_parcel: OutboundParcel) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO interlending_outbound_parcels (id, lending_request_id, sent_on, carrier_code, carrier_ref) "
                "VALUES (?, ?, ?, ?, ?)",
                outbound_parcel.as_row(),
            )

    def get(self, outbound_parcel_id: str) -> OutboundParcel | None:
        with branch_db() as db:
            row = db.execute("SELECT id, lending_request_id, sent_on, carrier_code, carrier_ref FROM interlending_outbound_parcels WHERE id = ?", (outbound_parcel_id,)).fetchone()
        return OutboundParcel.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[OutboundParcel]:
        with branch_db() as db:
            rows = db.execute("SELECT id, lending_request_id, sent_on, carrier_code, carrier_ref FROM interlending_outbound_parcels ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [OutboundParcel.from_row(r) for r in rows]

    def by_lending_request_id(self, value: str) -> list[OutboundParcel]:
        with branch_db() as db:
            rows = db.execute("SELECT id, lending_request_id, sent_on, carrier_code, carrier_ref FROM interlending_outbound_parcels WHERE lending_request_id = ? ORDER BY id", (value,)).fetchall()
        return [OutboundParcel.from_row(r) for r in rows]

    def remove(self, outbound_parcel_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM interlending_outbound_parcels WHERE id = ?", (outbound_parcel_id,))


class InboundParcelStore:
    """InboundParcel records in table interlending_inbound_parcels."""

    def add(self, inbound_parcel: InboundParcel) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO interlending_inbound_parcels (id, lending_request_id, received_on, carrier_code) "
                "VALUES (?, ?, ?, ?)",
                inbound_parcel.as_row(),
            )

    def get(self, inbound_parcel_id: str) -> InboundParcel | None:
        with branch_db() as db:
            row = db.execute("SELECT id, lending_request_id, received_on, carrier_code FROM interlending_inbound_parcels WHERE id = ?", (inbound_parcel_id,)).fetchone()
        return InboundParcel.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[InboundParcel]:
        with branch_db() as db:
            rows = db.execute("SELECT id, lending_request_id, received_on, carrier_code FROM interlending_inbound_parcels ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [InboundParcel.from_row(r) for r in rows]

    def by_lending_request_id(self, value: str) -> list[InboundParcel]:
        with branch_db() as db:
            rows = db.execute("SELECT id, lending_request_id, received_on, carrier_code FROM interlending_inbound_parcels WHERE lending_request_id = ? ORDER BY id", (value,)).fetchall()
        return [InboundParcel.from_row(r) for r in rows]

    def remove(self, inbound_parcel_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM interlending_inbound_parcels WHERE id = ?", (inbound_parcel_id,))


class PartnerInvoiceStore:
    """PartnerInvoice records in table interlending_partner_invoices."""

    def add(self, partner_invoice: PartnerInvoice) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO interlending_partner_invoices (id, partner_library_id, invoice_ref, invoiced_on, amount_pence) "
                "VALUES (?, ?, ?, ?, ?)",
                partner_invoice.as_row(),
            )

    def get(self, partner_invoice_id: str) -> PartnerInvoice | None:
        with branch_db() as db:
            row = db.execute("SELECT id, partner_library_id, invoice_ref, invoiced_on, amount_pence FROM interlending_partner_invoices WHERE id = ?", (partner_invoice_id,)).fetchone()
        return PartnerInvoice.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PartnerInvoice]:
        with branch_db() as db:
            rows = db.execute("SELECT id, partner_library_id, invoice_ref, invoiced_on, amount_pence FROM interlending_partner_invoices ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PartnerInvoice.from_row(r) for r in rows]

    def by_partner_library_id(self, value: str) -> list[PartnerInvoice]:
        with branch_db() as db:
            rows = db.execute("SELECT id, partner_library_id, invoice_ref, invoiced_on, amount_pence FROM interlending_partner_invoices WHERE partner_library_id = ? ORDER BY id", (value,)).fetchall()
        return [PartnerInvoice.from_row(r) for r in rows]

    def remove(self, partner_invoice_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM interlending_partner_invoices WHERE id = ?", (partner_invoice_id,))
