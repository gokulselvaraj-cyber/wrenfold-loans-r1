"""What the desks can do with statistics; every change is checked against its rules first."""
from loans.branches.desk import BranchesDesk
from loans.statistics.errors import StatisticsNotFound
from loans.statistics.models import DailyFootfall, IssueTally, EnquiryTally, WifiSessionTally, MonthlyReturn
from loans.statistics.rules import check_max_daily_visitors, check_monthly_return_move
from loans.statistics.stores import DailyFootfallStore, IssueTallyStore, EnquiryTallyStore, WifiSessionTallyStore, MonthlyReturnStore


class StatisticsDesk:
    """Operations on statistics."""

    def __init__(self) -> None:
        self.daily_footfall = DailyFootfallStore()
        self.issue_tallies = IssueTallyStore()
        self.enquiry_tallies = EnquiryTallyStore()
        self.wifi_session_tallies = WifiSessionTallyStore()
        self.monthly_returns = MonthlyReturnStore()
        self.branches_desk = BranchesDesk()

    def add_daily_footfall(self, daily_footfall: DailyFootfall) -> DailyFootfall:
        """Check and store a new daily footfall."""
        daily_footfall.check()
        self.branches_desk.find_branch(daily_footfall.branch_id)
        check_max_daily_visitors(daily_footfall)
        self.daily_footfall.add(daily_footfall)
        return daily_footfall

    def find_daily_footfall(self, daily_footfall_id: str) -> DailyFootfall:
        """The daily footfall with this id."""
        daily_footfall = self.daily_footfall.get(daily_footfall_id)
        if daily_footfall is None:
            raise StatisticsNotFound("daily footfall", daily_footfall_id)
        return daily_footfall

    def list_daily_footfall(self, limit: int = 100, offset: int = 0) -> list[DailyFootfall]:
        """One page of daily footfall, in id order."""
        return self.daily_footfall.page(limit, offset)

    def daily_footfall_for_branch_id(self, value: str) -> list[DailyFootfall]:
        """The daily footfall whose branch_id is the given id."""
        return self.daily_footfall.by_branch_id(value)

    def remove_daily_footfall(self, daily_footfall_id: str) -> None:
        """Delete a daily footfall that exists."""
        self.find_daily_footfall(daily_footfall_id)
        self.daily_footfall.remove(daily_footfall_id)

    def add_issue_tally(self, issue_tally: IssueTally) -> IssueTally:
        """Check and store a new issue tally."""
        issue_tally.check()
        self.branches_desk.find_branch(issue_tally.branch_id)
        self.issue_tallies.add(issue_tally)
        return issue_tally

    def find_issue_tally(self, issue_tally_id: str) -> IssueTally:
        """The issue tally with this id."""
        issue_tally = self.issue_tallies.get(issue_tally_id)
        if issue_tally is None:
            raise StatisticsNotFound("issue tally", issue_tally_id)
        return issue_tally

    def list_issue_tallies(self, limit: int = 100, offset: int = 0) -> list[IssueTally]:
        """One page of issue tallies, in id order."""
        return self.issue_tallies.page(limit, offset)

    def issue_tallies_for_branch_id(self, value: str) -> list[IssueTally]:
        """The issue tallies whose branch_id is the given id."""
        return self.issue_tallies.by_branch_id(value)

    def remove_issue_tally(self, issue_tally_id: str) -> None:
        """Delete a issue tally that exists."""
        self.find_issue_tally(issue_tally_id)
        self.issue_tallies.remove(issue_tally_id)

    def add_enquiry_tally(self, enquiry_tally: EnquiryTally) -> EnquiryTally:
        """Check and store a new enquiry tally."""
        enquiry_tally.check()
        self.branches_desk.find_branch(enquiry_tally.branch_id)
        self.enquiry_tallies.add(enquiry_tally)
        return enquiry_tally

    def find_enquiry_tally(self, enquiry_tally_id: str) -> EnquiryTally:
        """The enquiry tally with this id."""
        enquiry_tally = self.enquiry_tallies.get(enquiry_tally_id)
        if enquiry_tally is None:
            raise StatisticsNotFound("enquiry tally", enquiry_tally_id)
        return enquiry_tally

    def list_enquiry_tallies(self, limit: int = 100, offset: int = 0) -> list[EnquiryTally]:
        """One page of enquiry tallies, in id order."""
        return self.enquiry_tallies.page(limit, offset)

    def enquiry_tallies_for_branch_id(self, value: str) -> list[EnquiryTally]:
        """The enquiry tallies whose branch_id is the given id."""
        return self.enquiry_tallies.by_branch_id(value)

    def remove_enquiry_tally(self, enquiry_tally_id: str) -> None:
        """Delete a enquiry tally that exists."""
        self.find_enquiry_tally(enquiry_tally_id)
        self.enquiry_tallies.remove(enquiry_tally_id)

    def add_wifi_session_tally(self, wifi_session_tally: WifiSessionTally) -> WifiSessionTally:
        """Check and store a new wifi session tally."""
        wifi_session_tally.check()
        self.branches_desk.find_branch(wifi_session_tally.branch_id)
        self.wifi_session_tallies.add(wifi_session_tally)
        return wifi_session_tally

    def find_wifi_session_tally(self, wifi_session_tally_id: str) -> WifiSessionTally:
        """The wifi session tally with this id."""
        wifi_session_tally = self.wifi_session_tallies.get(wifi_session_tally_id)
        if wifi_session_tally is None:
            raise StatisticsNotFound("wifi session tally", wifi_session_tally_id)
        return wifi_session_tally

    def list_wifi_session_tallies(self, limit: int = 100, offset: int = 0) -> list[WifiSessionTally]:
        """One page of wifi session tallies, in id order."""
        return self.wifi_session_tallies.page(limit, offset)

    def wifi_session_tallies_for_branch_id(self, value: str) -> list[WifiSessionTally]:
        """The wifi session tallies whose branch_id is the given id."""
        return self.wifi_session_tallies.by_branch_id(value)

    def remove_wifi_session_tally(self, wifi_session_tally_id: str) -> None:
        """Delete a wifi session tally that exists."""
        self.find_wifi_session_tally(wifi_session_tally_id)
        self.wifi_session_tallies.remove(wifi_session_tally_id)

    def add_monthly_return(self, monthly_return: MonthlyReturn) -> MonthlyReturn:
        """Check and store a new monthly return."""
        monthly_return.check()
        self.monthly_returns.add(monthly_return)
        return monthly_return

    def find_monthly_return(self, monthly_return_id: str) -> MonthlyReturn:
        """The monthly return with this id."""
        monthly_return = self.monthly_returns.get(monthly_return_id)
        if monthly_return is None:
            raise StatisticsNotFound("monthly return", monthly_return_id)
        return monthly_return

    def list_monthly_returns(self, limit: int = 100, offset: int = 0) -> list[MonthlyReturn]:
        """One page of monthly returns, in id order."""
        return self.monthly_returns.page(limit, offset)

    def move_monthly_return(self, monthly_return_id: str, wanted: str) -> MonthlyReturn:
        """Move a monthly return to another status, if the move is allowed."""
        monthly_return = self.find_monthly_return(monthly_return_id)
        check_monthly_return_move(monthly_return.status, wanted)
        self.monthly_returns.set_status(monthly_return_id, wanted)
        monthly_return.status = wanted
        return monthly_return
