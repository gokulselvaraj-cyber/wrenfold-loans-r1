"""What the desks can do with acquisitions; every change is checked against its rules first."""
from loans.catalogue.desk import CatalogueDesk
from loans.acquisitions.errors import AcquisitionsNotFound
from loans.acquisitions.models import Supplier, Fund, PurchaseOrder, OrderLine, SupplierInvoice
from loans.acquisitions.rules import check_max_lines_per_order, check_max_order_line_quantity, check_purchase_order_move
from loans.acquisitions.stores import SupplierStore, FundStore, PurchaseOrderStore, OrderLineStore, SupplierInvoiceStore


class AcquisitionsDesk:
    """Operations on acquisitions."""

    def __init__(self) -> None:
        self.suppliers = SupplierStore()
        self.funds = FundStore()
        self.purchase_orders = PurchaseOrderStore()
        self.order_lines = OrderLineStore()
        self.supplier_invoices = SupplierInvoiceStore()
        self.catalogue_desk = CatalogueDesk()

    def add_supplier(self, supplier: Supplier) -> Supplier:
        """Check and store a new supplier."""
        supplier.check()
        self.suppliers.add(supplier)
        return supplier

    def find_supplier(self, supplier_id: str) -> Supplier:
        """The supplier with this id."""
        supplier = self.suppliers.get(supplier_id)
        if supplier is None:
            raise AcquisitionsNotFound("supplier", supplier_id)
        return supplier

    def list_suppliers(self, limit: int = 100, offset: int = 0) -> list[Supplier]:
        """One page of suppliers, in id order."""
        return self.suppliers.page(limit, offset)

    def remove_supplier(self, supplier_id: str) -> None:
        """Delete a supplier that exists."""
        self.find_supplier(supplier_id)
        self.suppliers.remove(supplier_id)

    def add_fund(self, fund: Fund) -> Fund:
        """Check and store a new fund."""
        fund.check()
        self.funds.add(fund)
        return fund

    def find_fund(self, fund_id: str) -> Fund:
        """The fund with this id."""
        fund = self.funds.get(fund_id)
        if fund is None:
            raise AcquisitionsNotFound("fund", fund_id)
        return fund

    def list_funds(self, limit: int = 100, offset: int = 0) -> list[Fund]:
        """One page of funds, in id order."""
        return self.funds.page(limit, offset)

    def remove_fund(self, fund_id: str) -> None:
        """Delete a fund that exists."""
        self.find_fund(fund_id)
        self.funds.remove(fund_id)

    def add_purchase_order(self, purchase_order: PurchaseOrder) -> PurchaseOrder:
        """Check and store a new purchase order."""
        purchase_order.check()
        self.find_supplier(purchase_order.supplier_id)
        self.find_fund(purchase_order.fund_id)
        self.purchase_orders.add(purchase_order)
        return purchase_order

    def find_purchase_order(self, purchase_order_id: str) -> PurchaseOrder:
        """The purchase order with this id."""
        purchase_order = self.purchase_orders.get(purchase_order_id)
        if purchase_order is None:
            raise AcquisitionsNotFound("purchase order", purchase_order_id)
        return purchase_order

    def list_purchase_orders(self, limit: int = 100, offset: int = 0) -> list[PurchaseOrder]:
        """One page of purchase orders, in id order."""
        return self.purchase_orders.page(limit, offset)

    def purchase_orders_for_supplier_id(self, value: str) -> list[PurchaseOrder]:
        """The purchase orders whose supplier_id is the given id."""
        return self.purchase_orders.by_supplier_id(value)

    def purchase_orders_for_fund_id(self, value: str) -> list[PurchaseOrder]:
        """The purchase orders whose fund_id is the given id."""
        return self.purchase_orders.by_fund_id(value)

    def move_purchase_order(self, purchase_order_id: str, wanted: str) -> PurchaseOrder:
        """Move a purchase order to another status, if the move is allowed."""
        purchase_order = self.find_purchase_order(purchase_order_id)
        check_purchase_order_move(purchase_order.status, wanted)
        self.purchase_orders.set_status(purchase_order_id, wanted)
        purchase_order.status = wanted
        return purchase_order

    def add_order_line(self, order_line: OrderLine) -> OrderLine:
        """Check and store a new order line."""
        order_line.check()
        self.find_purchase_order(order_line.purchase_order_id)
        self.catalogue_desk.find_edition(order_line.edition_id)
        check_max_order_line_quantity(order_line)
        check_max_lines_per_order(len(self.order_lines.by_purchase_order_id(order_line.purchase_order_id)))
        self.order_lines.add(order_line)
        return order_line

    def find_order_line(self, order_line_id: str) -> OrderLine:
        """The order line with this id."""
        order_line = self.order_lines.get(order_line_id)
        if order_line is None:
            raise AcquisitionsNotFound("order line", order_line_id)
        return order_line

    def list_order_lines(self, limit: int = 100, offset: int = 0) -> list[OrderLine]:
        """One page of order lines, in id order."""
        return self.order_lines.page(limit, offset)

    def order_lines_for_purchase_order_id(self, value: str) -> list[OrderLine]:
        """The order lines whose purchase_order_id is the given id."""
        return self.order_lines.by_purchase_order_id(value)

    def order_lines_for_edition_id(self, value: str) -> list[OrderLine]:
        """The order lines whose edition_id is the given id."""
        return self.order_lines.by_edition_id(value)

    def remove_order_line(self, order_line_id: str) -> None:
        """Delete a order line that exists."""
        self.find_order_line(order_line_id)
        self.order_lines.remove(order_line_id)

    def add_supplier_invoice(self, supplier_invoice: SupplierInvoice) -> SupplierInvoice:
        """Check and store a new supplier invoice."""
        supplier_invoice.check()
        self.find_purchase_order(supplier_invoice.purchase_order_id)
        self.supplier_invoices.add(supplier_invoice)
        return supplier_invoice

    def find_supplier_invoice(self, supplier_invoice_id: str) -> SupplierInvoice:
        """The supplier invoice with this id."""
        supplier_invoice = self.supplier_invoices.get(supplier_invoice_id)
        if supplier_invoice is None:
            raise AcquisitionsNotFound("supplier invoice", supplier_invoice_id)
        return supplier_invoice

    def list_supplier_invoices(self, limit: int = 100, offset: int = 0) -> list[SupplierInvoice]:
        """One page of supplier invoices, in id order."""
        return self.supplier_invoices.page(limit, offset)

    def supplier_invoices_for_purchase_order_id(self, value: str) -> list[SupplierInvoice]:
        """The supplier invoices whose purchase_order_id is the given id."""
        return self.supplier_invoices.by_purchase_order_id(value)

    def remove_supplier_invoice(self, supplier_invoice_id: str) -> None:
        """Delete a supplier invoice that exists."""
        self.find_supplier_invoice(supplier_invoice_id)
        self.supplier_invoices.remove(supplier_invoice_id)
