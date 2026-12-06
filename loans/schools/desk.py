"""What the desks can do with schools library service; every change is checked against its rules first."""
from loans.catalogue.desk import CatalogueDesk
from loans.schools.errors import SchoolsNotFound
from loans.schools.models import SchoolAccount, ExchangeRound, TopicBox, TopicBoxItem, SchoolVisit
from loans.schools.rules import check_max_exchange_round_days, check_max_items_per_topic_box, check_topic_box_move
from loans.schools.stores import SchoolAccountStore, ExchangeRoundStore, TopicBoxStore, TopicBoxItemStore, SchoolVisitStore


class SchoolsDesk:
    """Operations on schools library service."""

    def __init__(self) -> None:
        self.school_accounts = SchoolAccountStore()
        self.exchange_rounds = ExchangeRoundStore()
        self.topic_boxes = TopicBoxStore()
        self.topic_box_items = TopicBoxItemStore()
        self.school_visits = SchoolVisitStore()
        self.catalogue_desk = CatalogueDesk()

    def add_school_account(self, school_account: SchoolAccount) -> SchoolAccount:
        """Check and store a new school account."""
        school_account.check()
        self.school_accounts.add(school_account)
        return school_account

    def find_school_account(self, school_account_id: str) -> SchoolAccount:
        """The school account with this id."""
        school_account = self.school_accounts.get(school_account_id)
        if school_account is None:
            raise SchoolsNotFound("school account", school_account_id)
        return school_account

    def list_school_accounts(self, limit: int = 100, offset: int = 0) -> list[SchoolAccount]:
        """One page of school accounts, in id order."""
        return self.school_accounts.page(limit, offset)

    def remove_school_account(self, school_account_id: str) -> None:
        """Delete a school account that exists."""
        self.find_school_account(school_account_id)
        self.school_accounts.remove(school_account_id)

    def add_exchange_round(self, exchange_round: ExchangeRound) -> ExchangeRound:
        """Check and store a new exchange round."""
        exchange_round.check()
        check_max_exchange_round_days(exchange_round)
        self.exchange_rounds.add(exchange_round)
        return exchange_round

    def find_exchange_round(self, exchange_round_id: str) -> ExchangeRound:
        """The exchange round with this id."""
        exchange_round = self.exchange_rounds.get(exchange_round_id)
        if exchange_round is None:
            raise SchoolsNotFound("exchange round", exchange_round_id)
        return exchange_round

    def list_exchange_rounds(self, limit: int = 100, offset: int = 0) -> list[ExchangeRound]:
        """One page of exchange rounds, in id order."""
        return self.exchange_rounds.page(limit, offset)

    def remove_exchange_round(self, exchange_round_id: str) -> None:
        """Delete a exchange round that exists."""
        self.find_exchange_round(exchange_round_id)
        self.exchange_rounds.remove(exchange_round_id)

    def add_topic_box(self, topic_box: TopicBox) -> TopicBox:
        """Check and store a new topic box."""
        topic_box.check()
        self.find_school_account(topic_box.school_account_id)
        self.find_exchange_round(topic_box.exchange_round_id)
        self.topic_boxes.add(topic_box)
        return topic_box

    def find_topic_box(self, topic_box_id: str) -> TopicBox:
        """The topic box with this id."""
        topic_box = self.topic_boxes.get(topic_box_id)
        if topic_box is None:
            raise SchoolsNotFound("topic box", topic_box_id)
        return topic_box

    def list_topic_boxes(self, limit: int = 100, offset: int = 0) -> list[TopicBox]:
        """One page of topic boxes, in id order."""
        return self.topic_boxes.page(limit, offset)

    def topic_boxes_for_school_account_id(self, value: str) -> list[TopicBox]:
        """The topic boxes whose school_account_id is the given id."""
        return self.topic_boxes.by_school_account_id(value)

    def topic_boxes_for_exchange_round_id(self, value: str) -> list[TopicBox]:
        """The topic boxes whose exchange_round_id is the given id."""
        return self.topic_boxes.by_exchange_round_id(value)

    def move_topic_box(self, topic_box_id: str, wanted: str) -> TopicBox:
        """Move a topic box to another status, if the move is allowed."""
        topic_box = self.find_topic_box(topic_box_id)
        check_topic_box_move(topic_box.status, wanted)
        self.topic_boxes.set_status(topic_box_id, wanted)
        topic_box.status = wanted
        return topic_box

    def add_topic_box_item(self, topic_box_item: TopicBoxItem) -> TopicBoxItem:
        """Check and store a new topic box item."""
        topic_box_item.check()
        self.find_topic_box(topic_box_item.topic_box_id)
        self.catalogue_desk.find_copy(topic_box_item.copy_id)
        check_max_items_per_topic_box(len(self.topic_box_items.by_topic_box_id(topic_box_item.topic_box_id)))
        self.topic_box_items.add(topic_box_item)
        return topic_box_item

    def find_topic_box_item(self, topic_box_item_id: str) -> TopicBoxItem:
        """The topic box item with this id."""
        topic_box_item = self.topic_box_items.get(topic_box_item_id)
        if topic_box_item is None:
            raise SchoolsNotFound("topic box item", topic_box_item_id)
        return topic_box_item

    def list_topic_box_items(self, limit: int = 100, offset: int = 0) -> list[TopicBoxItem]:
        """One page of topic box items, in id order."""
        return self.topic_box_items.page(limit, offset)

    def topic_box_items_for_topic_box_id(self, value: str) -> list[TopicBoxItem]:
        """The topic box items whose topic_box_id is the given id."""
        return self.topic_box_items.by_topic_box_id(value)

    def topic_box_items_for_copy_id(self, value: str) -> list[TopicBoxItem]:
        """The topic box items whose copy_id is the given id."""
        return self.topic_box_items.by_copy_id(value)

    def remove_topic_box_item(self, topic_box_item_id: str) -> None:
        """Delete a topic box item that exists."""
        self.find_topic_box_item(topic_box_item_id)
        self.topic_box_items.remove(topic_box_item_id)

    def add_school_visit(self, school_visit: SchoolVisit) -> SchoolVisit:
        """Check and store a new school visit."""
        school_visit.check()
        self.find_school_account(school_visit.school_account_id)
        self.school_visits.add(school_visit)
        return school_visit

    def find_school_visit(self, school_visit_id: str) -> SchoolVisit:
        """The school visit with this id."""
        school_visit = self.school_visits.get(school_visit_id)
        if school_visit is None:
            raise SchoolsNotFound("school visit", school_visit_id)
        return school_visit

    def list_school_visits(self, limit: int = 100, offset: int = 0) -> list[SchoolVisit]:
        """One page of school visits, in id order."""
        return self.school_visits.page(limit, offset)

    def school_visits_for_school_account_id(self, value: str) -> list[SchoolVisit]:
        """The school visits whose school_account_id is the given id."""
        return self.school_visits.by_school_account_id(value)

    def remove_school_visit(self, school_visit_id: str) -> None:
        """Delete a school visit that exists."""
        self.find_school_visit(school_visit_id)
        self.school_visits.remove(school_visit_id)
