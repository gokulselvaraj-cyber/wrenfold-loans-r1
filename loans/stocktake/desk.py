"""What the desks can do with stocktake; every change is checked against its rules first."""
from loans.branches.desk import BranchesDesk
from loans.catalogue.desk import CatalogueDesk
from loans.stocktake.errors import StocktakeNotFound
from loans.stocktake.models import ShelfCount, ShelfCountLine, CountDiscrepancy, CopyWithdrawal, CopyRepair
from loans.stocktake.rules import check_max_copies_per_shelf_scan, check_shelf_count_move
from loans.stocktake.stores import ShelfCountStore, ShelfCountLineStore, CountDiscrepancyStore, CopyWithdrawalStore, CopyRepairStore


class StocktakeDesk:
    """Operations on stocktake."""

    def __init__(self) -> None:
        self.shelf_counts = ShelfCountStore()
        self.shelf_count_lines = ShelfCountLineStore()
        self.count_discrepancies = CountDiscrepancyStore()
        self.copy_withdrawals = CopyWithdrawalStore()
        self.copy_repairs = CopyRepairStore()
        self.branches_desk = BranchesDesk()
        self.catalogue_desk = CatalogueDesk()

    def add_shelf_count(self, shelf_count: ShelfCount) -> ShelfCount:
        """Check and store a new shelf count."""
        shelf_count.check()
        self.branches_desk.find_branch(shelf_count.branch_id)
        self.shelf_counts.add(shelf_count)
        return shelf_count

    def find_shelf_count(self, shelf_count_id: str) -> ShelfCount:
        """The shelf count with this id."""
        shelf_count = self.shelf_counts.get(shelf_count_id)
        if shelf_count is None:
            raise StocktakeNotFound("shelf count", shelf_count_id)
        return shelf_count

    def list_shelf_counts(self, limit: int = 100, offset: int = 0) -> list[ShelfCount]:
        """One page of shelf counts, in id order."""
        return self.shelf_counts.page(limit, offset)

    def shelf_counts_for_branch_id(self, value: str) -> list[ShelfCount]:
        """The shelf counts whose branch_id is the given id."""
        return self.shelf_counts.by_branch_id(value)

    def move_shelf_count(self, shelf_count_id: str, wanted: str) -> ShelfCount:
        """Move a shelf count to another status, if the move is allowed."""
        shelf_count = self.find_shelf_count(shelf_count_id)
        check_shelf_count_move(shelf_count.status, wanted)
        self.shelf_counts.set_status(shelf_count_id, wanted)
        shelf_count.status = wanted
        return shelf_count

    def add_shelf_count_line(self, shelf_count_line: ShelfCountLine) -> ShelfCountLine:
        """Check and store a new shelf count line."""
        shelf_count_line.check()
        self.find_shelf_count(shelf_count_line.shelf_count_id)
        check_max_copies_per_shelf_scan(shelf_count_line)
        self.shelf_count_lines.add(shelf_count_line)
        return shelf_count_line

    def find_shelf_count_line(self, shelf_count_line_id: str) -> ShelfCountLine:
        """The shelf count line with this id."""
        shelf_count_line = self.shelf_count_lines.get(shelf_count_line_id)
        if shelf_count_line is None:
            raise StocktakeNotFound("shelf count line", shelf_count_line_id)
        return shelf_count_line

    def list_shelf_count_lines(self, limit: int = 100, offset: int = 0) -> list[ShelfCountLine]:
        """One page of shelf count lines, in id order."""
        return self.shelf_count_lines.page(limit, offset)

    def shelf_count_lines_for_shelf_count_id(self, value: str) -> list[ShelfCountLine]:
        """The shelf count lines whose shelf_count_id is the given id."""
        return self.shelf_count_lines.by_shelf_count_id(value)

    def remove_shelf_count_line(self, shelf_count_line_id: str) -> None:
        """Delete a shelf count line that exists."""
        self.find_shelf_count_line(shelf_count_line_id)
        self.shelf_count_lines.remove(shelf_count_line_id)

    def add_count_discrepancy(self, count_discrepancy: CountDiscrepancy) -> CountDiscrepancy:
        """Check and store a new count discrepancy."""
        count_discrepancy.check()
        self.find_shelf_count(count_discrepancy.shelf_count_id)
        self.catalogue_desk.find_copy(count_discrepancy.copy_id)
        self.count_discrepancies.add(count_discrepancy)
        return count_discrepancy

    def find_count_discrepancy(self, count_discrepancy_id: str) -> CountDiscrepancy:
        """The count discrepancy with this id."""
        count_discrepancy = self.count_discrepancies.get(count_discrepancy_id)
        if count_discrepancy is None:
            raise StocktakeNotFound("count discrepancy", count_discrepancy_id)
        return count_discrepancy

    def list_count_discrepancies(self, limit: int = 100, offset: int = 0) -> list[CountDiscrepancy]:
        """One page of count discrepancies, in id order."""
        return self.count_discrepancies.page(limit, offset)

    def count_discrepancies_for_shelf_count_id(self, value: str) -> list[CountDiscrepancy]:
        """The count discrepancies whose shelf_count_id is the given id."""
        return self.count_discrepancies.by_shelf_count_id(value)

    def count_discrepancies_for_copy_id(self, value: str) -> list[CountDiscrepancy]:
        """The count discrepancies whose copy_id is the given id."""
        return self.count_discrepancies.by_copy_id(value)

    def remove_count_discrepancy(self, count_discrepancy_id: str) -> None:
        """Delete a count discrepancy that exists."""
        self.find_count_discrepancy(count_discrepancy_id)
        self.count_discrepancies.remove(count_discrepancy_id)

    def add_copy_withdrawal(self, copy_withdrawal: CopyWithdrawal) -> CopyWithdrawal:
        """Check and store a new copy withdrawal."""
        copy_withdrawal.check()
        self.catalogue_desk.find_copy(copy_withdrawal.copy_id)
        self.copy_withdrawals.add(copy_withdrawal)
        return copy_withdrawal

    def find_copy_withdrawal(self, copy_withdrawal_id: str) -> CopyWithdrawal:
        """The copy withdrawal with this id."""
        copy_withdrawal = self.copy_withdrawals.get(copy_withdrawal_id)
        if copy_withdrawal is None:
            raise StocktakeNotFound("copy withdrawal", copy_withdrawal_id)
        return copy_withdrawal

    def list_copy_withdrawals(self, limit: int = 100, offset: int = 0) -> list[CopyWithdrawal]:
        """One page of copy withdrawals, in id order."""
        return self.copy_withdrawals.page(limit, offset)

    def copy_withdrawals_for_copy_id(self, value: str) -> list[CopyWithdrawal]:
        """The copy withdrawals whose copy_id is the given id."""
        return self.copy_withdrawals.by_copy_id(value)

    def remove_copy_withdrawal(self, copy_withdrawal_id: str) -> None:
        """Delete a copy withdrawal that exists."""
        self.find_copy_withdrawal(copy_withdrawal_id)
        self.copy_withdrawals.remove(copy_withdrawal_id)

    def add_copy_repair(self, copy_repair: CopyRepair) -> CopyRepair:
        """Check and store a new copy repair."""
        copy_repair.check()
        self.catalogue_desk.find_copy(copy_repair.copy_id)
        self.copy_repairs.add(copy_repair)
        return copy_repair

    def find_copy_repair(self, copy_repair_id: str) -> CopyRepair:
        """The copy repair with this id."""
        copy_repair = self.copy_repairs.get(copy_repair_id)
        if copy_repair is None:
            raise StocktakeNotFound("copy repair", copy_repair_id)
        return copy_repair

    def list_copy_repairs(self, limit: int = 100, offset: int = 0) -> list[CopyRepair]:
        """One page of copy repairs, in id order."""
        return self.copy_repairs.page(limit, offset)

    def copy_repairs_for_copy_id(self, value: str) -> list[CopyRepair]:
        """The copy repairs whose copy_id is the given id."""
        return self.copy_repairs.by_copy_id(value)

    def remove_copy_repair(self, copy_repair_id: str) -> None:
        """Delete a copy repair that exists."""
        self.find_copy_repair(copy_repair_id)
        self.copy_repairs.remove(copy_repair_id)
