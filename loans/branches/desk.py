"""What the desks can do with branches; every change is checked against its rules first."""
from loans.branches.errors import BranchesNotFound
from loans.branches.models import Branch, OpeningSession, Closure, ServiceCounter, MobileStop
from loans.branches.rules import check_max_mobile_stop_minutes, check_max_planned_closure_days, check_max_sessions_per_branch
from loans.branches.stores import BranchStore, OpeningSessionStore, ClosureStore, ServiceCounterStore, MobileStopStore


class BranchesDesk:
    """Operations on branches."""

    def __init__(self) -> None:
        self.branches = BranchStore()
        self.opening_sessions = OpeningSessionStore()
        self.closures = ClosureStore()
        self.service_counters = ServiceCounterStore()
        self.mobile_stops = MobileStopStore()

    def add_branch(self, branch: Branch) -> Branch:
        """Check and store a new branch."""
        branch.check()
        self.branches.add(branch)
        return branch

    def find_branch(self, branch_id: str) -> Branch:
        """The branch with this id."""
        branch = self.branches.get(branch_id)
        if branch is None:
            raise BranchesNotFound("branch", branch_id)
        return branch

    def list_branches(self, limit: int = 100, offset: int = 0) -> list[Branch]:
        """One page of branches, in id order."""
        return self.branches.page(limit, offset)

    def remove_branch(self, branch_id: str) -> None:
        """Delete a branch that exists."""
        self.find_branch(branch_id)
        self.branches.remove(branch_id)

    def add_opening_session(self, opening_session: OpeningSession) -> OpeningSession:
        """Check and store a new opening session."""
        opening_session.check()
        self.find_branch(opening_session.branch_id)
        check_max_sessions_per_branch(len(self.opening_sessions.by_branch_id(opening_session.branch_id)))
        self.opening_sessions.add(opening_session)
        return opening_session

    def find_opening_session(self, opening_session_id: str) -> OpeningSession:
        """The opening session with this id."""
        opening_session = self.opening_sessions.get(opening_session_id)
        if opening_session is None:
            raise BranchesNotFound("opening session", opening_session_id)
        return opening_session

    def list_opening_sessions(self, limit: int = 100, offset: int = 0) -> list[OpeningSession]:
        """One page of opening sessions, in id order."""
        return self.opening_sessions.page(limit, offset)

    def opening_sessions_for_branch_id(self, value: str) -> list[OpeningSession]:
        """The opening sessions whose branch_id is the given id."""
        return self.opening_sessions.by_branch_id(value)

    def remove_opening_session(self, opening_session_id: str) -> None:
        """Delete a opening session that exists."""
        self.find_opening_session(opening_session_id)
        self.opening_sessions.remove(opening_session_id)

    def add_closure(self, closure: Closure) -> Closure:
        """Check and store a new closure."""
        closure.check()
        self.find_branch(closure.branch_id)
        check_max_planned_closure_days(closure)
        self.closures.add(closure)
        return closure

    def find_closure(self, closure_id: str) -> Closure:
        """The closure with this id."""
        closure = self.closures.get(closure_id)
        if closure is None:
            raise BranchesNotFound("closure", closure_id)
        return closure

    def list_closures(self, limit: int = 100, offset: int = 0) -> list[Closure]:
        """One page of closures, in id order."""
        return self.closures.page(limit, offset)

    def closures_for_branch_id(self, value: str) -> list[Closure]:
        """The closures whose branch_id is the given id."""
        return self.closures.by_branch_id(value)

    def remove_closure(self, closure_id: str) -> None:
        """Delete a closure that exists."""
        self.find_closure(closure_id)
        self.closures.remove(closure_id)

    def add_service_counter(self, service_counter: ServiceCounter) -> ServiceCounter:
        """Check and store a new service counter."""
        service_counter.check()
        self.find_branch(service_counter.branch_id)
        self.service_counters.add(service_counter)
        return service_counter

    def find_service_counter(self, service_counter_id: str) -> ServiceCounter:
        """The service counter with this id."""
        service_counter = self.service_counters.get(service_counter_id)
        if service_counter is None:
            raise BranchesNotFound("service counter", service_counter_id)
        return service_counter

    def list_service_counters(self, limit: int = 100, offset: int = 0) -> list[ServiceCounter]:
        """One page of service counters, in id order."""
        return self.service_counters.page(limit, offset)

    def service_counters_for_branch_id(self, value: str) -> list[ServiceCounter]:
        """The service counters whose branch_id is the given id."""
        return self.service_counters.by_branch_id(value)

    def remove_service_counter(self, service_counter_id: str) -> None:
        """Delete a service counter that exists."""
        self.find_service_counter(service_counter_id)
        self.service_counters.remove(service_counter_id)

    def add_mobile_stop(self, mobile_stop: MobileStop) -> MobileStop:
        """Check and store a new mobile stop."""
        mobile_stop.check()
        check_max_mobile_stop_minutes(mobile_stop)
        self.mobile_stops.add(mobile_stop)
        return mobile_stop

    def find_mobile_stop(self, mobile_stop_id: str) -> MobileStop:
        """The mobile stop with this id."""
        mobile_stop = self.mobile_stops.get(mobile_stop_id)
        if mobile_stop is None:
            raise BranchesNotFound("mobile stop", mobile_stop_id)
        return mobile_stop

    def list_mobile_stops(self, limit: int = 100, offset: int = 0) -> list[MobileStop]:
        """One page of mobile stops, in id order."""
        return self.mobile_stops.page(limit, offset)

    def remove_mobile_stop(self, mobile_stop_id: str) -> None:
        """Delete a mobile stop that exists."""
        self.find_mobile_stop(mobile_stop_id)
        self.mobile_stops.remove(mobile_stop_id)
