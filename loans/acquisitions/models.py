"""Records of acquisitions: suppliers, funds, purchase orders, order lines, supplier invoices."""
import re
from dataclasses import dataclass
from datetime import date

from loans.acquisitions.errors import AcquisitionsInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

PURCHASE_ORDER_STATES = ('draft', 'sent', 'part_received', 'received', 'cancelled',)


def _acquisitions_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class Supplier:
    """One row of acquisitions_suppliers."""

    id: str
    name: str
    account_ref: str
    country_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AcquisitionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.name, str) or not 1 <= len(self.name) <= 120:
            raise AcquisitionsInputError("name", "must be 1 to 120 characters")
        if not isinstance(self.account_ref, str) or not 1 <= len(self.account_ref) <= 16 or not _CODE.fullmatch(self.account_ref):
            raise AcquisitionsInputError("account_ref", "must be 1 to 16 capital letters, digits or dashes")
        if not isinstance(self.country_code, str) or not 1 <= len(self.country_code) <= 2 or not _CODE.fullmatch(self.country_code):
            raise AcquisitionsInputError("country_code", "must be 1 to 2 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.name, self.account_ref, self.country_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "Supplier":
        """A record read back from the table."""
        return cls(id=row[0], name=row[1], account_ref=row[2], country_code=row[3])


@dataclass
class Fund:
    """One row of acquisitions_funds."""

    id: str
    code: str
    label: str
    fund_year: int
    allocation_pence: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AcquisitionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 8 or not _CODE.fullmatch(self.code):
            raise AcquisitionsInputError("code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise AcquisitionsInputError("label", "must be 1 to 80 characters")
        if not isinstance(self.fund_year, int) or isinstance(self.fund_year, bool) or not 2000 <= self.fund_year <= 2100:
            raise AcquisitionsInputError("fund_year", "must be a whole number from 2000 to 2100")
        if not isinstance(self.allocation_pence, int) or isinstance(self.allocation_pence, bool) or self.allocation_pence < 0:
            raise AcquisitionsInputError("allocation_pence", "must be a whole number of pence, zero or more")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.fund_year, self.allocation_pence,)

    @classmethod
    def from_row(cls, row: tuple) -> "Fund":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], fund_year=row[3], allocation_pence=row[4])


@dataclass
class PurchaseOrder:
    """One row of acquisitions_purchase_orders."""

    id: str
    supplier_id: str
    fund_id: str
    ordered_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AcquisitionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.supplier_id, str) or not _ID.fullmatch(self.supplier_id):
            raise AcquisitionsInputError("supplier_id", "must be the id of a supplier")
        if not isinstance(self.fund_id, str) or not _ID.fullmatch(self.fund_id):
            raise AcquisitionsInputError("fund_id", "must be the id of a fund")
        if not _acquisitions_date_ok(self.ordered_on):
            raise AcquisitionsInputError("ordered_on", "must be a date written YYYY-MM-DD")
        if self.status not in PURCHASE_ORDER_STATES:
            raise AcquisitionsInputError("status", "must be one of " + ", ".join(PURCHASE_ORDER_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.supplier_id, self.fund_id, self.ordered_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "PurchaseOrder":
        """A record read back from the table."""
        return cls(id=row[0], supplier_id=row[1], fund_id=row[2], ordered_on=row[3], status=row[4])


@dataclass
class OrderLine:
    """One row of acquisitions_order_lines."""

    id: str
    purchase_order_id: str
    edition_id: str
    quantity: int
    unit_price_pence: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AcquisitionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.purchase_order_id, str) or not _ID.fullmatch(self.purchase_order_id):
            raise AcquisitionsInputError("purchase_order_id", "must be the id of a purchase order")
        if not isinstance(self.edition_id, str) or not _ID.fullmatch(self.edition_id):
            raise AcquisitionsInputError("edition_id", "must be the id of a edition")
        if not isinstance(self.quantity, int) or isinstance(self.quantity, bool) or not 1 <= self.quantity <= 500:
            raise AcquisitionsInputError("quantity", "must be a whole number from 1 to 500")
        if not isinstance(self.unit_price_pence, int) or isinstance(self.unit_price_pence, bool) or self.unit_price_pence < 0:
            raise AcquisitionsInputError("unit_price_pence", "must be a whole number of pence, zero or more")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.purchase_order_id, self.edition_id, self.quantity, self.unit_price_pence,)

    @classmethod
    def from_row(cls, row: tuple) -> "OrderLine":
        """A record read back from the table."""
        return cls(id=row[0], purchase_order_id=row[1], edition_id=row[2], quantity=row[3], unit_price_pence=row[4])


@dataclass
class SupplierInvoice:
    """One row of acquisitions_supplier_invoices."""

    id: str
    purchase_order_id: str
    supplier_ref: str
    invoiced_on: str
    amount_pence: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AcquisitionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.purchase_order_id, str) or not _ID.fullmatch(self.purchase_order_id):
            raise AcquisitionsInputError("purchase_order_id", "must be the id of a purchase order")
        if not isinstance(self.supplier_ref, str) or not 1 <= len(self.supplier_ref) <= 20 or not _CODE.fullmatch(self.supplier_ref):
            raise AcquisitionsInputError("supplier_ref", "must be 1 to 20 capital letters, digits or dashes")
        if not _acquisitions_date_ok(self.invoiced_on):
            raise AcquisitionsInputError("invoiced_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.amount_pence, int) or isinstance(self.amount_pence, bool) or self.amount_pence < 0:
            raise AcquisitionsInputError("amount_pence", "must be a whole number of pence, zero or more")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.purchase_order_id, self.supplier_ref, self.invoiced_on, self.amount_pence,)

    @classmethod
    def from_row(cls, row: tuple) -> "SupplierInvoice":
        """A record read back from the table."""
        return cls(id=row[0], purchase_order_id=row[1], supplier_ref=row[2], invoiced_on=row[3], amount_pence=row[4])
