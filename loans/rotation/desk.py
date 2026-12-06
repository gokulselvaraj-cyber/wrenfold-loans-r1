"""What the desks can do with stock rotation; every change is checked against its rules first."""
from datetime import date

from loans.branches.desk import BranchesDesk
from loans.catalogue.desk import CatalogueDesk
from loans.rotation.errors import RotationNotFound
from loans.rotation.models import RotationPlan, RotationBatch, RotationLine, WeedingList, WeedingLine
from loans.rotation.rules import check_max_lines_per_rotation_batch, check_rotation_batch_move, check_weeding_list_move, is_past_rotation_batch_lapse_days
from loans.rotation.stores import RotationPlanStore, RotationBatchStore, RotationLineStore, WeedingListStore, WeedingLineStore


class RotationDesk:
    """Operations on stock rotation."""

    def __init__(self) -> None:
        self.rotation_plans = RotationPlanStore()
        self.rotation_batches = RotationBatchStore()
        self.rotation_lines = RotationLineStore()
        self.weeding_lists = WeedingListStore()
        self.weeding_lines = WeedingLineStore()
        self.branches_desk = BranchesDesk()
        self.catalogue_desk = CatalogueDesk()

    def add_rotation_plan(self, rotation_plan: RotationPlan) -> RotationPlan:
        """Check and store a new rotation plan."""
        rotation_plan.check()
        self.rotation_plans.add(rotation_plan)
        return rotation_plan

    def find_rotation_plan(self, rotation_plan_id: str) -> RotationPlan:
        """The rotation plan with this id."""
        rotation_plan = self.rotation_plans.get(rotation_plan_id)
        if rotation_plan is None:
            raise RotationNotFound("rotation plan", rotation_plan_id)
        return rotation_plan

    def list_rotation_plans(self, limit: int = 100, offset: int = 0) -> list[RotationPlan]:
        """One page of rotation plans, in id order."""
        return self.rotation_plans.page(limit, offset)

    def remove_rotation_plan(self, rotation_plan_id: str) -> None:
        """Delete a rotation plan that exists."""
        self.find_rotation_plan(rotation_plan_id)
        self.rotation_plans.remove(rotation_plan_id)

    def add_rotation_batch(self, rotation_batch: RotationBatch) -> RotationBatch:
        """Check and store a new rotation batch."""
        rotation_batch.check()
        self.find_rotation_plan(rotation_batch.rotation_plan_id)
        self.branches_desk.find_branch(rotation_batch.from_branch_id)
        self.branches_desk.find_branch(rotation_batch.to_branch_id)
        self.rotation_batches.add(rotation_batch)
        return rotation_batch

    def find_rotation_batch(self, rotation_batch_id: str) -> RotationBatch:
        """The rotation batch with this id."""
        rotation_batch = self.rotation_batches.get(rotation_batch_id)
        if rotation_batch is None:
            raise RotationNotFound("rotation batch", rotation_batch_id)
        return rotation_batch

    def list_rotation_batches(self, limit: int = 100, offset: int = 0) -> list[RotationBatch]:
        """One page of rotation batches, in id order."""
        return self.rotation_batches.page(limit, offset)

    def rotation_batches_for_rotation_plan_id(self, value: str) -> list[RotationBatch]:
        """The rotation batches whose rotation_plan_id is the given id."""
        return self.rotation_batches.by_rotation_plan_id(value)

    def rotation_batches_for_from_branch_id(self, value: str) -> list[RotationBatch]:
        """The rotation batches whose from_branch_id is the given id."""
        return self.rotation_batches.by_from_branch_id(value)

    def rotation_batches_for_to_branch_id(self, value: str) -> list[RotationBatch]:
        """The rotation batches whose to_branch_id is the given id."""
        return self.rotation_batches.by_to_branch_id(value)

    def move_rotation_batch(self, rotation_batch_id: str, wanted: str) -> RotationBatch:
        """Move a rotation batch to another status, if the move is allowed."""
        rotation_batch = self.find_rotation_batch(rotation_batch_id)
        check_rotation_batch_move(rotation_batch.status, wanted)
        self.rotation_batches.set_status(rotation_batch_id, wanted)
        rotation_batch.status = wanted
        return rotation_batch

    def add_rotation_line(self, rotation_line: RotationLine) -> RotationLine:
        """Check and store a new rotation line."""
        rotation_line.check()
        self.find_rotation_batch(rotation_line.rotation_batch_id)
        self.catalogue_desk.find_copy(rotation_line.copy_id)
        check_max_lines_per_rotation_batch(len(self.rotation_lines.by_rotation_batch_id(rotation_line.rotation_batch_id)))
        self.rotation_lines.add(rotation_line)
        return rotation_line

    def find_rotation_line(self, rotation_line_id: str) -> RotationLine:
        """The rotation line with this id."""
        rotation_line = self.rotation_lines.get(rotation_line_id)
        if rotation_line is None:
            raise RotationNotFound("rotation line", rotation_line_id)
        return rotation_line

    def list_rotation_lines(self, limit: int = 100, offset: int = 0) -> list[RotationLine]:
        """One page of rotation lines, in id order."""
        return self.rotation_lines.page(limit, offset)

    def rotation_lines_for_rotation_batch_id(self, value: str) -> list[RotationLine]:
        """The rotation lines whose rotation_batch_id is the given id."""
        return self.rotation_lines.by_rotation_batch_id(value)

    def rotation_lines_for_copy_id(self, value: str) -> list[RotationLine]:
        """The rotation lines whose copy_id is the given id."""
        return self.rotation_lines.by_copy_id(value)

    def remove_rotation_line(self, rotation_line_id: str) -> None:
        """Delete a rotation line that exists."""
        self.find_rotation_line(rotation_line_id)
        self.rotation_lines.remove(rotation_line_id)

    def add_weeding_list(self, weeding_list: WeedingList) -> WeedingList:
        """Check and store a new weeding list."""
        weeding_list.check()
        self.branches_desk.find_branch(weeding_list.branch_id)
        self.weeding_lists.add(weeding_list)
        return weeding_list

    def find_weeding_list(self, weeding_list_id: str) -> WeedingList:
        """The weeding list with this id."""
        weeding_list = self.weeding_lists.get(weeding_list_id)
        if weeding_list is None:
            raise RotationNotFound("weeding list", weeding_list_id)
        return weeding_list

    def list_weeding_lists(self, limit: int = 100, offset: int = 0) -> list[WeedingList]:
        """One page of weeding lists, in id order."""
        return self.weeding_lists.page(limit, offset)

    def weeding_lists_for_branch_id(self, value: str) -> list[WeedingList]:
        """The weeding lists whose branch_id is the given id."""
        return self.weeding_lists.by_branch_id(value)

    def move_weeding_list(self, weeding_list_id: str, wanted: str) -> WeedingList:
        """Move a weeding list to another status, if the move is allowed."""
        weeding_list = self.find_weeding_list(weeding_list_id)
        check_weeding_list_move(weeding_list.status, wanted)
        self.weeding_lists.set_status(weeding_list_id, wanted)
        weeding_list.status = wanted
        return weeding_list

    def add_weeding_line(self, weeding_line: WeedingLine) -> WeedingLine:
        """Check and store a new weeding line."""
        weeding_line.check()
        self.find_weeding_list(weeding_line.weeding_list_id)
        self.catalogue_desk.find_copy(weeding_line.copy_id)
        self.weeding_lines.add(weeding_line)
        return weeding_line

    def find_weeding_line(self, weeding_line_id: str) -> WeedingLine:
        """The weeding line with this id."""
        weeding_line = self.weeding_lines.get(weeding_line_id)
        if weeding_line is None:
            raise RotationNotFound("weeding line", weeding_line_id)
        return weeding_line

    def list_weeding_lines(self, limit: int = 100, offset: int = 0) -> list[WeedingLine]:
        """One page of weeding lines, in id order."""
        return self.weeding_lines.page(limit, offset)

    def weeding_lines_for_weeding_list_id(self, value: str) -> list[WeedingLine]:
        """The weeding lines whose weeding_list_id is the given id."""
        return self.weeding_lines.by_weeding_list_id(value)

    def weeding_lines_for_copy_id(self, value: str) -> list[WeedingLine]:
        """The weeding lines whose copy_id is the given id."""
        return self.weeding_lines.by_copy_id(value)

    def remove_weeding_line(self, weeding_line_id: str) -> None:
        """Delete a weeding line that exists."""
        self.find_weeding_line(weeding_line_id)
        self.weeding_lines.remove(weeding_line_id)

    def lapse_rotation_batches(self, today: date) -> int:
        """Move every planned rotation batch past ROTATION_BATCH_LAPSE_DAYS to lapsed."""
        moved = 0
        for rotation_batch in self.rotation_batches.in_status('planned'):
            if is_past_rotation_batch_lapse_days(rotation_batch, today):
                check_rotation_batch_move(rotation_batch.status, 'lapsed')
                self.rotation_batches.set_status(rotation_batch.id, 'lapsed')
                moved += 1
        return moved
