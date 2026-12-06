"""What the desks can do with home library service; every change is checked against its rules first."""
from loans.catalogue.desk import CatalogueDesk
from loans.homeservice.errors import HomeserviceNotFound
from loans.homeservice.models import HomeRoute, HomeReaderProfile, HomeVisit, VisitItem, DriverShift
from loans.homeservice.rules import check_home_visit_move, check_max_items_per_home_visit, check_max_stops_per_driver_shift
from loans.homeservice.stores import HomeRouteStore, HomeReaderProfileStore, HomeVisitStore, VisitItemStore, DriverShiftStore


class HomeserviceDesk:
    """Operations on home library service."""

    def __init__(self) -> None:
        self.home_routes = HomeRouteStore()
        self.home_reader_profiles = HomeReaderProfileStore()
        self.home_visits = HomeVisitStore()
        self.visit_items = VisitItemStore()
        self.driver_shifts = DriverShiftStore()
        self.catalogue_desk = CatalogueDesk()

    def add_home_route(self, home_route: HomeRoute) -> HomeRoute:
        """Check and store a new home route."""
        home_route.check()
        self.home_routes.add(home_route)
        return home_route

    def find_home_route(self, home_route_id: str) -> HomeRoute:
        """The home route with this id."""
        home_route = self.home_routes.get(home_route_id)
        if home_route is None:
            raise HomeserviceNotFound("home route", home_route_id)
        return home_route

    def list_home_routes(self, limit: int = 100, offset: int = 0) -> list[HomeRoute]:
        """One page of home routes, in id order."""
        return self.home_routes.page(limit, offset)

    def remove_home_route(self, home_route_id: str) -> None:
        """Delete a home route that exists."""
        self.find_home_route(home_route_id)
        self.home_routes.remove(home_route_id)

    def add_home_reader_profile(self, home_reader_profile: HomeReaderProfile) -> HomeReaderProfile:
        """Check and store a new home reader profile."""
        home_reader_profile.check()
        self.find_home_route(home_reader_profile.home_route_id)
        check_max_items_per_home_visit(home_reader_profile)
        self.home_reader_profiles.add(home_reader_profile)
        return home_reader_profile

    def find_home_reader_profile(self, home_reader_profile_id: str) -> HomeReaderProfile:
        """The home reader profile with this id."""
        home_reader_profile = self.home_reader_profiles.get(home_reader_profile_id)
        if home_reader_profile is None:
            raise HomeserviceNotFound("home reader profile", home_reader_profile_id)
        return home_reader_profile

    def list_home_reader_profiles(self, limit: int = 100, offset: int = 0) -> list[HomeReaderProfile]:
        """One page of home reader profiles, in id order."""
        return self.home_reader_profiles.page(limit, offset)

    def home_reader_profiles_for_home_route_id(self, value: str) -> list[HomeReaderProfile]:
        """The home reader profiles whose home_route_id is the given id."""
        return self.home_reader_profiles.by_home_route_id(value)

    def remove_home_reader_profile(self, home_reader_profile_id: str) -> None:
        """Delete a home reader profile that exists."""
        self.find_home_reader_profile(home_reader_profile_id)
        self.home_reader_profiles.remove(home_reader_profile_id)

    def add_home_visit(self, home_visit: HomeVisit) -> HomeVisit:
        """Check and store a new home visit."""
        home_visit.check()
        self.find_home_route(home_visit.home_route_id)
        self.find_home_reader_profile(home_visit.home_reader_profile_id)
        self.home_visits.add(home_visit)
        return home_visit

    def find_home_visit(self, home_visit_id: str) -> HomeVisit:
        """The home visit with this id."""
        home_visit = self.home_visits.get(home_visit_id)
        if home_visit is None:
            raise HomeserviceNotFound("home visit", home_visit_id)
        return home_visit

    def list_home_visits(self, limit: int = 100, offset: int = 0) -> list[HomeVisit]:
        """One page of home visits, in id order."""
        return self.home_visits.page(limit, offset)

    def home_visits_for_home_route_id(self, value: str) -> list[HomeVisit]:
        """The home visits whose home_route_id is the given id."""
        return self.home_visits.by_home_route_id(value)

    def home_visits_for_home_reader_profile_id(self, value: str) -> list[HomeVisit]:
        """The home visits whose home_reader_profile_id is the given id."""
        return self.home_visits.by_home_reader_profile_id(value)

    def move_home_visit(self, home_visit_id: str, wanted: str) -> HomeVisit:
        """Move a home visit to another status, if the move is allowed."""
        home_visit = self.find_home_visit(home_visit_id)
        check_home_visit_move(home_visit.status, wanted)
        self.home_visits.set_status(home_visit_id, wanted)
        home_visit.status = wanted
        return home_visit

    def add_visit_item(self, visit_item: VisitItem) -> VisitItem:
        """Check and store a new visit item."""
        visit_item.check()
        self.find_home_visit(visit_item.home_visit_id)
        self.catalogue_desk.find_copy(visit_item.copy_id)
        self.visit_items.add(visit_item)
        return visit_item

    def find_visit_item(self, visit_item_id: str) -> VisitItem:
        """The visit item with this id."""
        visit_item = self.visit_items.get(visit_item_id)
        if visit_item is None:
            raise HomeserviceNotFound("visit item", visit_item_id)
        return visit_item

    def list_visit_items(self, limit: int = 100, offset: int = 0) -> list[VisitItem]:
        """One page of visit items, in id order."""
        return self.visit_items.page(limit, offset)

    def visit_items_for_home_visit_id(self, value: str) -> list[VisitItem]:
        """The visit items whose home_visit_id is the given id."""
        return self.visit_items.by_home_visit_id(value)

    def visit_items_for_copy_id(self, value: str) -> list[VisitItem]:
        """The visit items whose copy_id is the given id."""
        return self.visit_items.by_copy_id(value)

    def remove_visit_item(self, visit_item_id: str) -> None:
        """Delete a visit item that exists."""
        self.find_visit_item(visit_item_id)
        self.visit_items.remove(visit_item_id)

    def add_driver_shift(self, driver_shift: DriverShift) -> DriverShift:
        """Check and store a new driver shift."""
        driver_shift.check()
        self.find_home_route(driver_shift.home_route_id)
        check_max_stops_per_driver_shift(driver_shift)
        self.driver_shifts.add(driver_shift)
        return driver_shift

    def find_driver_shift(self, driver_shift_id: str) -> DriverShift:
        """The driver shift with this id."""
        driver_shift = self.driver_shifts.get(driver_shift_id)
        if driver_shift is None:
            raise HomeserviceNotFound("driver shift", driver_shift_id)
        return driver_shift

    def list_driver_shifts(self, limit: int = 100, offset: int = 0) -> list[DriverShift]:
        """One page of driver shifts, in id order."""
        return self.driver_shifts.page(limit, offset)

    def driver_shifts_for_home_route_id(self, value: str) -> list[DriverShift]:
        """The driver shifts whose home_route_id is the given id."""
        return self.driver_shifts.by_home_route_id(value)

    def remove_driver_shift(self, driver_shift_id: str) -> None:
        """Delete a driver shift that exists."""
        self.find_driver_shift(driver_shift_id)
        self.driver_shifts.remove(driver_shift_id)
