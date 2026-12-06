"""What the desks can do with transfers; every change is checked against its rules first."""
from datetime import date

from loans.catalogue.desk import CatalogueDesk
from loans.branches.desk import BranchesDesk
from loans.transfers.errors import TransfersNotFound
from loans.transfers.models import VanRun, TransferRequest, Crate, CrateLine, CrateReceipt
from loans.transfers.rules import check_max_lines_per_crate, check_transfer_request_move, is_past_transfer_lapse_days
from loans.transfers.stores import VanRunStore, TransferRequestStore, CrateStore, CrateLineStore, CrateReceiptStore


class TransfersDesk:
    """Operations on transfers."""

    def __init__(self) -> None:
        self.van_runs = VanRunStore()
        self.transfer_requests = TransferRequestStore()
        self.crates = CrateStore()
        self.crate_lines = CrateLineStore()
        self.crate_receipts = CrateReceiptStore()
        self.catalogue_desk = CatalogueDesk()
        self.branches_desk = BranchesDesk()

    def add_van_run(self, van_run: VanRun) -> VanRun:
        """Check and store a new van run."""
        van_run.check()
        self.van_runs.add(van_run)
        return van_run

    def find_van_run(self, van_run_id: str) -> VanRun:
        """The van run with this id."""
        van_run = self.van_runs.get(van_run_id)
        if van_run is None:
            raise TransfersNotFound("van run", van_run_id)
        return van_run

    def list_van_runs(self, limit: int = 100, offset: int = 0) -> list[VanRun]:
        """One page of van runs, in id order."""
        return self.van_runs.page(limit, offset)

    def remove_van_run(self, van_run_id: str) -> None:
        """Delete a van run that exists."""
        self.find_van_run(van_run_id)
        self.van_runs.remove(van_run_id)

    def add_transfer_request(self, transfer_request: TransferRequest) -> TransferRequest:
        """Check and store a new transfer request."""
        transfer_request.check()
        self.catalogue_desk.find_copy(transfer_request.copy_id)
        self.branches_desk.find_branch(transfer_request.from_branch_id)
        self.branches_desk.find_branch(transfer_request.to_branch_id)
        self.transfer_requests.add(transfer_request)
        return transfer_request

    def find_transfer_request(self, transfer_request_id: str) -> TransferRequest:
        """The transfer request with this id."""
        transfer_request = self.transfer_requests.get(transfer_request_id)
        if transfer_request is None:
            raise TransfersNotFound("transfer request", transfer_request_id)
        return transfer_request

    def list_transfer_requests(self, limit: int = 100, offset: int = 0) -> list[TransferRequest]:
        """One page of transfer requests, in id order."""
        return self.transfer_requests.page(limit, offset)

    def transfer_requests_for_copy_id(self, value: str) -> list[TransferRequest]:
        """The transfer requests whose copy_id is the given id."""
        return self.transfer_requests.by_copy_id(value)

    def transfer_requests_for_from_branch_id(self, value: str) -> list[TransferRequest]:
        """The transfer requests whose from_branch_id is the given id."""
        return self.transfer_requests.by_from_branch_id(value)

    def transfer_requests_for_to_branch_id(self, value: str) -> list[TransferRequest]:
        """The transfer requests whose to_branch_id is the given id."""
        return self.transfer_requests.by_to_branch_id(value)

    def move_transfer_request(self, transfer_request_id: str, wanted: str) -> TransferRequest:
        """Move a transfer request to another status, if the move is allowed."""
        transfer_request = self.find_transfer_request(transfer_request_id)
        check_transfer_request_move(transfer_request.status, wanted)
        self.transfer_requests.set_status(transfer_request_id, wanted)
        transfer_request.status = wanted
        return transfer_request

    def add_crate(self, crate: Crate) -> Crate:
        """Check and store a new crate."""
        crate.check()
        self.find_van_run(crate.van_run_id)
        self.branches_desk.find_branch(crate.from_branch_id)
        self.branches_desk.find_branch(crate.to_branch_id)
        self.crates.add(crate)
        return crate

    def find_crate(self, crate_id: str) -> Crate:
        """The crate with this id."""
        crate = self.crates.get(crate_id)
        if crate is None:
            raise TransfersNotFound("crate", crate_id)
        return crate

    def list_crates(self, limit: int = 100, offset: int = 0) -> list[Crate]:
        """One page of crates, in id order."""
        return self.crates.page(limit, offset)

    def crates_for_van_run_id(self, value: str) -> list[Crate]:
        """The crates whose van_run_id is the given id."""
        return self.crates.by_van_run_id(value)

    def crates_for_from_branch_id(self, value: str) -> list[Crate]:
        """The crates whose from_branch_id is the given id."""
        return self.crates.by_from_branch_id(value)

    def crates_for_to_branch_id(self, value: str) -> list[Crate]:
        """The crates whose to_branch_id is the given id."""
        return self.crates.by_to_branch_id(value)

    def remove_crate(self, crate_id: str) -> None:
        """Delete a crate that exists."""
        self.find_crate(crate_id)
        self.crates.remove(crate_id)

    def add_crate_line(self, crate_line: CrateLine) -> CrateLine:
        """Check and store a new crate line."""
        crate_line.check()
        self.find_crate(crate_line.crate_id)
        self.find_transfer_request(crate_line.transfer_request_id)
        check_max_lines_per_crate(len(self.crate_lines.by_crate_id(crate_line.crate_id)))
        self.crate_lines.add(crate_line)
        return crate_line

    def find_crate_line(self, crate_line_id: str) -> CrateLine:
        """The crate line with this id."""
        crate_line = self.crate_lines.get(crate_line_id)
        if crate_line is None:
            raise TransfersNotFound("crate line", crate_line_id)
        return crate_line

    def list_crate_lines(self, limit: int = 100, offset: int = 0) -> list[CrateLine]:
        """One page of crate lines, in id order."""
        return self.crate_lines.page(limit, offset)

    def crate_lines_for_crate_id(self, value: str) -> list[CrateLine]:
        """The crate lines whose crate_id is the given id."""
        return self.crate_lines.by_crate_id(value)

    def crate_lines_for_transfer_request_id(self, value: str) -> list[CrateLine]:
        """The crate lines whose transfer_request_id is the given id."""
        return self.crate_lines.by_transfer_request_id(value)

    def remove_crate_line(self, crate_line_id: str) -> None:
        """Delete a crate line that exists."""
        self.find_crate_line(crate_line_id)
        self.crate_lines.remove(crate_line_id)

    def add_crate_receipt(self, crate_receipt: CrateReceipt) -> CrateReceipt:
        """Check and store a new crate receipt."""
        crate_receipt.check()
        self.find_crate(crate_receipt.crate_id)
        self.crate_receipts.add(crate_receipt)
        return crate_receipt

    def find_crate_receipt(self, crate_receipt_id: str) -> CrateReceipt:
        """The crate receipt with this id."""
        crate_receipt = self.crate_receipts.get(crate_receipt_id)
        if crate_receipt is None:
            raise TransfersNotFound("crate receipt", crate_receipt_id)
        return crate_receipt

    def list_crate_receipts(self, limit: int = 100, offset: int = 0) -> list[CrateReceipt]:
        """One page of crate receipts, in id order."""
        return self.crate_receipts.page(limit, offset)

    def crate_receipts_for_crate_id(self, value: str) -> list[CrateReceipt]:
        """The crate receipts whose crate_id is the given id."""
        return self.crate_receipts.by_crate_id(value)

    def remove_crate_receipt(self, crate_receipt_id: str) -> None:
        """Delete a crate receipt that exists."""
        self.find_crate_receipt(crate_receipt_id)
        self.crate_receipts.remove(crate_receipt_id)

    def lapse_transfer_requests(self, today: date) -> int:
        """Move every requested transfer request past TRANSFER_LAPSE_DAYS to lapsed."""
        moved = 0
        for transfer_request in self.transfer_requests.in_status('requested'):
            if is_past_transfer_lapse_days(transfer_request, today):
                check_transfer_request_move(transfer_request.status, 'lapsed')
                self.transfer_requests.set_status(transfer_request.id, 'lapsed')
                moved += 1
        return moved
