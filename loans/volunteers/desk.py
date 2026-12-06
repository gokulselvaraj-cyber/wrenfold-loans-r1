"""What the desks can do with volunteers; every change is checked against its rules first."""
from loans.branches.desk import BranchesDesk
from loans.volunteers.errors import VolunteersNotFound
from loans.volunteers.models import VolunteerRole, VolunteerShift, ShiftSignup, TrainingModule, TrainingRecord
from loans.volunteers.rules import check_max_signups_per_shift, check_max_volunteer_shift_hours
from loans.volunteers.stores import VolunteerRoleStore, VolunteerShiftStore, ShiftSignupStore, TrainingModuleStore, TrainingRecordStore


class VolunteersDesk:
    """Operations on volunteers."""

    def __init__(self) -> None:
        self.volunteer_roles = VolunteerRoleStore()
        self.volunteer_shifts = VolunteerShiftStore()
        self.shift_signups = ShiftSignupStore()
        self.training_modules = TrainingModuleStore()
        self.training_records = TrainingRecordStore()
        self.branches_desk = BranchesDesk()

    def add_volunteer_role(self, volunteer_role: VolunteerRole) -> VolunteerRole:
        """Check and store a new volunteer role."""
        volunteer_role.check()
        self.volunteer_roles.add(volunteer_role)
        return volunteer_role

    def find_volunteer_role(self, volunteer_role_id: str) -> VolunteerRole:
        """The volunteer role with this id."""
        volunteer_role = self.volunteer_roles.get(volunteer_role_id)
        if volunteer_role is None:
            raise VolunteersNotFound("volunteer role", volunteer_role_id)
        return volunteer_role

    def list_volunteer_roles(self, limit: int = 100, offset: int = 0) -> list[VolunteerRole]:
        """One page of volunteer roles, in id order."""
        return self.volunteer_roles.page(limit, offset)

    def remove_volunteer_role(self, volunteer_role_id: str) -> None:
        """Delete a volunteer role that exists."""
        self.find_volunteer_role(volunteer_role_id)
        self.volunteer_roles.remove(volunteer_role_id)

    def add_volunteer_shift(self, volunteer_shift: VolunteerShift) -> VolunteerShift:
        """Check and store a new volunteer shift."""
        volunteer_shift.check()
        self.find_volunteer_role(volunteer_shift.volunteer_role_id)
        self.branches_desk.find_branch(volunteer_shift.branch_id)
        check_max_volunteer_shift_hours(volunteer_shift)
        self.volunteer_shifts.add(volunteer_shift)
        return volunteer_shift

    def find_volunteer_shift(self, volunteer_shift_id: str) -> VolunteerShift:
        """The volunteer shift with this id."""
        volunteer_shift = self.volunteer_shifts.get(volunteer_shift_id)
        if volunteer_shift is None:
            raise VolunteersNotFound("volunteer shift", volunteer_shift_id)
        return volunteer_shift

    def list_volunteer_shifts(self, limit: int = 100, offset: int = 0) -> list[VolunteerShift]:
        """One page of volunteer shifts, in id order."""
        return self.volunteer_shifts.page(limit, offset)

    def volunteer_shifts_for_volunteer_role_id(self, value: str) -> list[VolunteerShift]:
        """The volunteer shifts whose volunteer_role_id is the given id."""
        return self.volunteer_shifts.by_volunteer_role_id(value)

    def volunteer_shifts_for_branch_id(self, value: str) -> list[VolunteerShift]:
        """The volunteer shifts whose branch_id is the given id."""
        return self.volunteer_shifts.by_branch_id(value)

    def remove_volunteer_shift(self, volunteer_shift_id: str) -> None:
        """Delete a volunteer shift that exists."""
        self.find_volunteer_shift(volunteer_shift_id)
        self.volunteer_shifts.remove(volunteer_shift_id)

    def add_shift_signup(self, shift_signup: ShiftSignup) -> ShiftSignup:
        """Check and store a new shift signup."""
        shift_signup.check()
        self.find_volunteer_shift(shift_signup.volunteer_shift_id)
        check_max_signups_per_shift(len(self.shift_signups.by_volunteer_shift_id(shift_signup.volunteer_shift_id)))
        self.shift_signups.add(shift_signup)
        return shift_signup

    def find_shift_signup(self, shift_signup_id: str) -> ShiftSignup:
        """The shift signup with this id."""
        shift_signup = self.shift_signups.get(shift_signup_id)
        if shift_signup is None:
            raise VolunteersNotFound("shift signup", shift_signup_id)
        return shift_signup

    def list_shift_signups(self, limit: int = 100, offset: int = 0) -> list[ShiftSignup]:
        """One page of shift signups, in id order."""
        return self.shift_signups.page(limit, offset)

    def shift_signups_for_volunteer_shift_id(self, value: str) -> list[ShiftSignup]:
        """The shift signups whose volunteer_shift_id is the given id."""
        return self.shift_signups.by_volunteer_shift_id(value)

    def remove_shift_signup(self, shift_signup_id: str) -> None:
        """Delete a shift signup that exists."""
        self.find_shift_signup(shift_signup_id)
        self.shift_signups.remove(shift_signup_id)

    def add_training_module(self, training_module: TrainingModule) -> TrainingModule:
        """Check and store a new training module."""
        training_module.check()
        self.training_modules.add(training_module)
        return training_module

    def find_training_module(self, training_module_id: str) -> TrainingModule:
        """The training module with this id."""
        training_module = self.training_modules.get(training_module_id)
        if training_module is None:
            raise VolunteersNotFound("training module", training_module_id)
        return training_module

    def list_training_modules(self, limit: int = 100, offset: int = 0) -> list[TrainingModule]:
        """One page of training modules, in id order."""
        return self.training_modules.page(limit, offset)

    def remove_training_module(self, training_module_id: str) -> None:
        """Delete a training module that exists."""
        self.find_training_module(training_module_id)
        self.training_modules.remove(training_module_id)

    def add_training_record(self, training_record: TrainingRecord) -> TrainingRecord:
        """Check and store a new training record."""
        training_record.check()
        self.find_training_module(training_record.training_module_id)
        self.training_records.add(training_record)
        return training_record

    def find_training_record(self, training_record_id: str) -> TrainingRecord:
        """The training record with this id."""
        training_record = self.training_records.get(training_record_id)
        if training_record is None:
            raise VolunteersNotFound("training record", training_record_id)
        return training_record

    def list_training_records(self, limit: int = 100, offset: int = 0) -> list[TrainingRecord]:
        """One page of training records, in id order."""
        return self.training_records.page(limit, offset)

    def training_records_for_training_module_id(self, value: str) -> list[TrainingRecord]:
        """The training records whose training_module_id is the given id."""
        return self.training_records.by_training_module_id(value)

    def remove_training_record(self, training_record_id: str) -> None:
        """Delete a training record that exists."""
        self.find_training_record(training_record_id)
        self.training_records.remove(training_record_id)
