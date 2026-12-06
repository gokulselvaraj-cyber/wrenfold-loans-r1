"""What the desks can do with public computers; every change is checked against its rules first."""
from loans.branches.desk import BranchesDesk
from loans.publicpc.errors import PublicpcNotFound
from loans.publicpc.models import PublicComputer, ComputerBooking, PrintPriceBand, PrintJob, PrintAllowance
from loans.publicpc.rules import check_max_booking_minutes, check_max_pages_per_print_job
from loans.publicpc.stores import PublicComputerStore, ComputerBookingStore, PrintPriceBandStore, PrintJobStore, PrintAllowanceStore


class PublicpcDesk:
    """Operations on public computers."""

    def __init__(self) -> None:
        self.public_computers = PublicComputerStore()
        self.computer_bookings = ComputerBookingStore()
        self.print_price_bands = PrintPriceBandStore()
        self.print_jobs = PrintJobStore()
        self.print_allowances = PrintAllowanceStore()
        self.branches_desk = BranchesDesk()

    def add_public_computer(self, public_computer: PublicComputer) -> PublicComputer:
        """Check and store a new public computer."""
        public_computer.check()
        self.branches_desk.find_branch(public_computer.branch_id)
        self.public_computers.add(public_computer)
        return public_computer

    def find_public_computer(self, public_computer_id: str) -> PublicComputer:
        """The public computer with this id."""
        public_computer = self.public_computers.get(public_computer_id)
        if public_computer is None:
            raise PublicpcNotFound("public computer", public_computer_id)
        return public_computer

    def list_public_computers(self, limit: int = 100, offset: int = 0) -> list[PublicComputer]:
        """One page of public computers, in id order."""
        return self.public_computers.page(limit, offset)

    def public_computers_for_branch_id(self, value: str) -> list[PublicComputer]:
        """The public computers whose branch_id is the given id."""
        return self.public_computers.by_branch_id(value)

    def remove_public_computer(self, public_computer_id: str) -> None:
        """Delete a public computer that exists."""
        self.find_public_computer(public_computer_id)
        self.public_computers.remove(public_computer_id)

    def add_computer_booking(self, computer_booking: ComputerBooking) -> ComputerBooking:
        """Check and store a new computer booking."""
        computer_booking.check()
        self.find_public_computer(computer_booking.public_computer_id)
        check_max_booking_minutes(computer_booking)
        self.computer_bookings.add(computer_booking)
        return computer_booking

    def find_computer_booking(self, computer_booking_id: str) -> ComputerBooking:
        """The computer booking with this id."""
        computer_booking = self.computer_bookings.get(computer_booking_id)
        if computer_booking is None:
            raise PublicpcNotFound("computer booking", computer_booking_id)
        return computer_booking

    def list_computer_bookings(self, limit: int = 100, offset: int = 0) -> list[ComputerBooking]:
        """One page of computer bookings, in id order."""
        return self.computer_bookings.page(limit, offset)

    def computer_bookings_for_public_computer_id(self, value: str) -> list[ComputerBooking]:
        """The computer bookings whose public_computer_id is the given id."""
        return self.computer_bookings.by_public_computer_id(value)

    def remove_computer_booking(self, computer_booking_id: str) -> None:
        """Delete a computer booking that exists."""
        self.find_computer_booking(computer_booking_id)
        self.computer_bookings.remove(computer_booking_id)

    def add_print_price_band(self, print_price_band: PrintPriceBand) -> PrintPriceBand:
        """Check and store a new print price band."""
        print_price_band.check()
        self.print_price_bands.add(print_price_band)
        return print_price_band

    def find_print_price_band(self, print_price_band_id: str) -> PrintPriceBand:
        """The print price band with this id."""
        print_price_band = self.print_price_bands.get(print_price_band_id)
        if print_price_band is None:
            raise PublicpcNotFound("print price band", print_price_band_id)
        return print_price_band

    def list_print_price_bands(self, limit: int = 100, offset: int = 0) -> list[PrintPriceBand]:
        """One page of print price bands, in id order."""
        return self.print_price_bands.page(limit, offset)

    def remove_print_price_band(self, print_price_band_id: str) -> None:
        """Delete a print price band that exists."""
        self.find_print_price_band(print_price_band_id)
        self.print_price_bands.remove(print_price_band_id)

    def add_print_job(self, print_job: PrintJob) -> PrintJob:
        """Check and store a new print job."""
        print_job.check()
        self.find_public_computer(print_job.public_computer_id)
        self.find_print_price_band(print_job.print_price_band_id)
        check_max_pages_per_print_job(print_job)
        self.print_jobs.add(print_job)
        return print_job

    def find_print_job(self, print_job_id: str) -> PrintJob:
        """The print job with this id."""
        print_job = self.print_jobs.get(print_job_id)
        if print_job is None:
            raise PublicpcNotFound("print job", print_job_id)
        return print_job

    def list_print_jobs(self, limit: int = 100, offset: int = 0) -> list[PrintJob]:
        """One page of print jobs, in id order."""
        return self.print_jobs.page(limit, offset)

    def print_jobs_for_public_computer_id(self, value: str) -> list[PrintJob]:
        """The print jobs whose public_computer_id is the given id."""
        return self.print_jobs.by_public_computer_id(value)

    def print_jobs_for_print_price_band_id(self, value: str) -> list[PrintJob]:
        """The print jobs whose print_price_band_id is the given id."""
        return self.print_jobs.by_print_price_band_id(value)

    def remove_print_job(self, print_job_id: str) -> None:
        """Delete a print job that exists."""
        self.find_print_job(print_job_id)
        self.print_jobs.remove(print_job_id)

    def add_print_allowance(self, print_allowance: PrintAllowance) -> PrintAllowance:
        """Check and store a new print allowance."""
        print_allowance.check()
        self.print_allowances.add(print_allowance)
        return print_allowance

    def find_print_allowance(self, print_allowance_id: str) -> PrintAllowance:
        """The print allowance with this id."""
        print_allowance = self.print_allowances.get(print_allowance_id)
        if print_allowance is None:
            raise PublicpcNotFound("print allowance", print_allowance_id)
        return print_allowance

    def list_print_allowances(self, limit: int = 100, offset: int = 0) -> list[PrintAllowance]:
        """One page of print allowances, in id order."""
        return self.print_allowances.page(limit, offset)

    def remove_print_allowance(self, print_allowance_id: str) -> None:
        """Delete a print allowance that exists."""
        self.find_print_allowance(print_allowance_id)
        self.print_allowances.remove(print_allowance_id)
