"""What the desks can do with branch shop; every change is checked against its rules first."""
from loans.branches.desk import BranchesDesk
from loans.shop.errors import ShopNotFound
from loans.shop.models import Till, TillSession, SaleItem, Sale, SaleLine
from loans.shop.rules import check_max_lines_per_sale, check_max_opening_float_pence, check_till_session_move
from loans.shop.stores import TillStore, TillSessionStore, SaleItemStore, SaleStore, SaleLineStore


class ShopDesk:
    """Operations on branch shop."""

    def __init__(self) -> None:
        self.tills = TillStore()
        self.till_sessions = TillSessionStore()
        self.sale_items = SaleItemStore()
        self.sales = SaleStore()
        self.sale_lines = SaleLineStore()
        self.branches_desk = BranchesDesk()

    def add_till(self, till: Till) -> Till:
        """Check and store a new till."""
        till.check()
        self.branches_desk.find_branch(till.branch_id)
        self.tills.add(till)
        return till

    def find_till(self, till_id: str) -> Till:
        """The till with this id."""
        till = self.tills.get(till_id)
        if till is None:
            raise ShopNotFound("till", till_id)
        return till

    def list_tills(self, limit: int = 100, offset: int = 0) -> list[Till]:
        """One page of tills, in id order."""
        return self.tills.page(limit, offset)

    def tills_for_branch_id(self, value: str) -> list[Till]:
        """The tills whose branch_id is the given id."""
        return self.tills.by_branch_id(value)

    def remove_till(self, till_id: str) -> None:
        """Delete a till that exists."""
        self.find_till(till_id)
        self.tills.remove(till_id)

    def add_till_session(self, till_session: TillSession) -> TillSession:
        """Check and store a new till session."""
        till_session.check()
        self.find_till(till_session.till_id)
        check_max_opening_float_pence(till_session)
        self.till_sessions.add(till_session)
        return till_session

    def find_till_session(self, till_session_id: str) -> TillSession:
        """The till session with this id."""
        till_session = self.till_sessions.get(till_session_id)
        if till_session is None:
            raise ShopNotFound("till session", till_session_id)
        return till_session

    def list_till_sessions(self, limit: int = 100, offset: int = 0) -> list[TillSession]:
        """One page of till sessions, in id order."""
        return self.till_sessions.page(limit, offset)

    def till_sessions_for_till_id(self, value: str) -> list[TillSession]:
        """The till sessions whose till_id is the given id."""
        return self.till_sessions.by_till_id(value)

    def move_till_session(self, till_session_id: str, wanted: str) -> TillSession:
        """Move a till session to another status, if the move is allowed."""
        till_session = self.find_till_session(till_session_id)
        check_till_session_move(till_session.status, wanted)
        self.till_sessions.set_status(till_session_id, wanted)
        till_session.status = wanted
        return till_session

    def add_sale_item(self, sale_item: SaleItem) -> SaleItem:
        """Check and store a new sale item."""
        sale_item.check()
        self.sale_items.add(sale_item)
        return sale_item

    def find_sale_item(self, sale_item_id: str) -> SaleItem:
        """The sale item with this id."""
        sale_item = self.sale_items.get(sale_item_id)
        if sale_item is None:
            raise ShopNotFound("sale item", sale_item_id)
        return sale_item

    def list_sale_items(self, limit: int = 100, offset: int = 0) -> list[SaleItem]:
        """One page of sale items, in id order."""
        return self.sale_items.page(limit, offset)

    def remove_sale_item(self, sale_item_id: str) -> None:
        """Delete a sale item that exists."""
        self.find_sale_item(sale_item_id)
        self.sale_items.remove(sale_item_id)

    def add_sale(self, sale: Sale) -> Sale:
        """Check and store a new sale."""
        sale.check()
        self.find_till_session(sale.till_session_id)
        self.sales.add(sale)
        return sale

    def find_sale(self, sale_id: str) -> Sale:
        """The sale with this id."""
        sale = self.sales.get(sale_id)
        if sale is None:
            raise ShopNotFound("sale", sale_id)
        return sale

    def list_sales(self, limit: int = 100, offset: int = 0) -> list[Sale]:
        """One page of sales, in id order."""
        return self.sales.page(limit, offset)

    def sales_for_till_session_id(self, value: str) -> list[Sale]:
        """The sales whose till_session_id is the given id."""
        return self.sales.by_till_session_id(value)

    def remove_sale(self, sale_id: str) -> None:
        """Delete a sale that exists."""
        self.find_sale(sale_id)
        self.sales.remove(sale_id)

    def add_sale_line(self, sale_line: SaleLine) -> SaleLine:
        """Check and store a new sale line."""
        sale_line.check()
        self.find_sale(sale_line.sale_id)
        self.find_sale_item(sale_line.sale_item_id)
        check_max_lines_per_sale(len(self.sale_lines.by_sale_id(sale_line.sale_id)))
        self.sale_lines.add(sale_line)
        return sale_line

    def find_sale_line(self, sale_line_id: str) -> SaleLine:
        """The sale line with this id."""
        sale_line = self.sale_lines.get(sale_line_id)
        if sale_line is None:
            raise ShopNotFound("sale line", sale_line_id)
        return sale_line

    def list_sale_lines(self, limit: int = 100, offset: int = 0) -> list[SaleLine]:
        """One page of sale lines, in id order."""
        return self.sale_lines.page(limit, offset)

    def sale_lines_for_sale_id(self, value: str) -> list[SaleLine]:
        """The sale lines whose sale_id is the given id."""
        return self.sale_lines.by_sale_id(value)

    def sale_lines_for_sale_item_id(self, value: str) -> list[SaleLine]:
        """The sale lines whose sale_item_id is the given id."""
        return self.sale_lines.by_sale_item_id(value)

    def remove_sale_line(self, sale_line_id: str) -> None:
        """Delete a sale line that exists."""
        self.find_sale_line(sale_line_id)
        self.sale_lines.remove(sale_line_id)
