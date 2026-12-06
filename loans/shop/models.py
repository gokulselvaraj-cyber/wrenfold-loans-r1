"""Records of branch shop: tills, till sessions, sale items, sales, sale lines."""
import re
from dataclasses import dataclass
from datetime import date

from loans.shop.errors import ShopInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

TILL_SESSION_STATES = ('open', 'closed', 'banked',)


def _shop_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class Till:
    """One row of shop_tills."""

    id: str
    branch_id: str
    label: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ShopInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise ShopInputError("branch_id", "must be the id of a branch")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 40:
            raise ShopInputError("label", "must be 1 to 40 characters")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.label,)

    @classmethod
    def from_row(cls, row: tuple) -> "Till":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], label=row[2])


@dataclass
class TillSession:
    """One row of shop_till_sessions."""

    id: str
    till_id: str
    opened_on: str
    opening_float_pence: int
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ShopInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.till_id, str) or not _ID.fullmatch(self.till_id):
            raise ShopInputError("till_id", "must be the id of a till")
        if not _shop_date_ok(self.opened_on):
            raise ShopInputError("opened_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.opening_float_pence, int) or isinstance(self.opening_float_pence, bool) or self.opening_float_pence < 0:
            raise ShopInputError("opening_float_pence", "must be a whole number of pence, zero or more")
        if self.status not in TILL_SESSION_STATES:
            raise ShopInputError("status", "must be one of " + ", ".join(TILL_SESSION_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.till_id, self.opened_on, self.opening_float_pence, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "TillSession":
        """A record read back from the table."""
        return cls(id=row[0], till_id=row[1], opened_on=row[2], opening_float_pence=row[3], status=row[4])


@dataclass
class SaleItem:
    """One row of shop_sale_items."""

    id: str
    code: str
    label: str
    price_pence: int
    vat_band_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ShopInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 12 or not _CODE.fullmatch(self.code):
            raise ShopInputError("code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise ShopInputError("label", "must be 1 to 80 characters")
        if not isinstance(self.price_pence, int) or isinstance(self.price_pence, bool) or self.price_pence < 0:
            raise ShopInputError("price_pence", "must be a whole number of pence, zero or more")
        if not isinstance(self.vat_band_code, str) or not 1 <= len(self.vat_band_code) <= 4 or not _CODE.fullmatch(self.vat_band_code):
            raise ShopInputError("vat_band_code", "must be 1 to 4 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.price_pence, self.vat_band_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "SaleItem":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], price_pence=row[3], vat_band_code=row[4])


@dataclass
class Sale:
    """One row of shop_sales."""

    id: str
    till_session_id: str
    sold_on: str
    total_pence: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ShopInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.till_session_id, str) or not _ID.fullmatch(self.till_session_id):
            raise ShopInputError("till_session_id", "must be the id of a till session")
        if not _shop_date_ok(self.sold_on):
            raise ShopInputError("sold_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.total_pence, int) or isinstance(self.total_pence, bool) or self.total_pence < 0:
            raise ShopInputError("total_pence", "must be a whole number of pence, zero or more")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.till_session_id, self.sold_on, self.total_pence,)

    @classmethod
    def from_row(cls, row: tuple) -> "Sale":
        """A record read back from the table."""
        return cls(id=row[0], till_session_id=row[1], sold_on=row[2], total_pence=row[3])


@dataclass
class SaleLine:
    """One row of shop_sale_lines."""

    id: str
    sale_id: str
    sale_item_id: str
    quantity: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ShopInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.sale_id, str) or not _ID.fullmatch(self.sale_id):
            raise ShopInputError("sale_id", "must be the id of a sale")
        if not isinstance(self.sale_item_id, str) or not _ID.fullmatch(self.sale_item_id):
            raise ShopInputError("sale_item_id", "must be the id of a sale item")
        if not isinstance(self.quantity, int) or isinstance(self.quantity, bool) or not 1 <= self.quantity <= 99:
            raise ShopInputError("quantity", "must be a whole number from 1 to 99")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.sale_id, self.sale_item_id, self.quantity,)

    @classmethod
    def from_row(cls, row: tuple) -> "SaleLine":
        """A record read back from the table."""
        return cls(id=row[0], sale_id=row[1], sale_item_id=row[2], quantity=row[3])
