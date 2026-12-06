"""What the desks can do with membership; every change is checked against its rules first."""
from datetime import date

from loans.membership.errors import MembershipNotFound
from loans.membership.models import MemberCategory, Membership, LibraryCard, GuardianLink, ContactPreference
from loans.membership.rules import check_library_card_move, check_max_active_cards_per_membership, check_max_membership_term_days, check_membership_move, is_past_membership_lapse_grace_days
from loans.membership.stores import MemberCategoryStore, MembershipStore, LibraryCardStore, GuardianLinkStore, ContactPreferenceStore


class MembershipDesk:
    """Operations on membership."""

    def __init__(self) -> None:
        self.member_categories = MemberCategoryStore()
        self.memberships = MembershipStore()
        self.library_cards = LibraryCardStore()
        self.guardian_links = GuardianLinkStore()
        self.contact_preferences = ContactPreferenceStore()

    def add_member_category(self, member_category: MemberCategory) -> MemberCategory:
        """Check and store a new member category."""
        member_category.check()
        self.member_categories.add(member_category)
        return member_category

    def find_member_category(self, member_category_id: str) -> MemberCategory:
        """The member category with this id."""
        member_category = self.member_categories.get(member_category_id)
        if member_category is None:
            raise MembershipNotFound("member category", member_category_id)
        return member_category

    def list_member_categories(self, limit: int = 100, offset: int = 0) -> list[MemberCategory]:
        """One page of member categories, in id order."""
        return self.member_categories.page(limit, offset)

    def remove_member_category(self, member_category_id: str) -> None:
        """Delete a member category that exists."""
        self.find_member_category(member_category_id)
        self.member_categories.remove(member_category_id)

    def add_membership(self, membership: Membership) -> Membership:
        """Check and store a new membership."""
        membership.check()
        self.find_member_category(membership.category_id)
        check_max_membership_term_days(membership)
        self.memberships.add(membership)
        return membership

    def find_membership(self, membership_id: str) -> Membership:
        """The membership with this id."""
        membership = self.memberships.get(membership_id)
        if membership is None:
            raise MembershipNotFound("membership", membership_id)
        return membership

    def list_memberships(self, limit: int = 100, offset: int = 0) -> list[Membership]:
        """One page of memberships, in id order."""
        return self.memberships.page(limit, offset)

    def memberships_for_category_id(self, value: str) -> list[Membership]:
        """The memberships whose category_id is the given id."""
        return self.memberships.by_category_id(value)

    def move_membership(self, membership_id: str, wanted: str) -> Membership:
        """Move a membership to another status, if the move is allowed."""
        membership = self.find_membership(membership_id)
        check_membership_move(membership.status, wanted)
        self.memberships.set_status(membership_id, wanted)
        membership.status = wanted
        return membership

    def add_library_card(self, library_card: LibraryCard) -> LibraryCard:
        """Check and store a new library card."""
        library_card.check()
        self.find_membership(library_card.membership_id)
        counted = [x for x in self.library_cards.by_membership_id(library_card.membership_id) if x.status in ('issued',)]
        check_max_active_cards_per_membership(len(counted))
        self.library_cards.add(library_card)
        return library_card

    def find_library_card(self, library_card_id: str) -> LibraryCard:
        """The library card with this id."""
        library_card = self.library_cards.get(library_card_id)
        if library_card is None:
            raise MembershipNotFound("library card", library_card_id)
        return library_card

    def list_library_cards(self, limit: int = 100, offset: int = 0) -> list[LibraryCard]:
        """One page of library cards, in id order."""
        return self.library_cards.page(limit, offset)

    def library_cards_for_membership_id(self, value: str) -> list[LibraryCard]:
        """The library cards whose membership_id is the given id."""
        return self.library_cards.by_membership_id(value)

    def move_library_card(self, library_card_id: str, wanted: str) -> LibraryCard:
        """Move a library card to another status, if the move is allowed."""
        library_card = self.find_library_card(library_card_id)
        check_library_card_move(library_card.status, wanted)
        self.library_cards.set_status(library_card_id, wanted)
        library_card.status = wanted
        return library_card

    def add_guardian_link(self, guardian_link: GuardianLink) -> GuardianLink:
        """Check and store a new guardian link."""
        guardian_link.check()
        self.find_membership(guardian_link.membership_id)
        self.guardian_links.add(guardian_link)
        return guardian_link

    def find_guardian_link(self, guardian_link_id: str) -> GuardianLink:
        """The guardian link with this id."""
        guardian_link = self.guardian_links.get(guardian_link_id)
        if guardian_link is None:
            raise MembershipNotFound("guardian link", guardian_link_id)
        return guardian_link

    def list_guardian_links(self, limit: int = 100, offset: int = 0) -> list[GuardianLink]:
        """One page of guardian links, in id order."""
        return self.guardian_links.page(limit, offset)

    def guardian_links_for_membership_id(self, value: str) -> list[GuardianLink]:
        """The guardian links whose membership_id is the given id."""
        return self.guardian_links.by_membership_id(value)

    def remove_guardian_link(self, guardian_link_id: str) -> None:
        """Delete a guardian link that exists."""
        self.find_guardian_link(guardian_link_id)
        self.guardian_links.remove(guardian_link_id)

    def add_contact_preference(self, contact_preference: ContactPreference) -> ContactPreference:
        """Check and store a new contact preference."""
        contact_preference.check()
        self.find_membership(contact_preference.membership_id)
        self.contact_preferences.add(contact_preference)
        return contact_preference

    def find_contact_preference(self, contact_preference_id: str) -> ContactPreference:
        """The contact preference with this id."""
        contact_preference = self.contact_preferences.get(contact_preference_id)
        if contact_preference is None:
            raise MembershipNotFound("contact preference", contact_preference_id)
        return contact_preference

    def list_contact_preferences(self, limit: int = 100, offset: int = 0) -> list[ContactPreference]:
        """One page of contact preferences, in id order."""
        return self.contact_preferences.page(limit, offset)

    def contact_preferences_for_membership_id(self, value: str) -> list[ContactPreference]:
        """The contact preferences whose membership_id is the given id."""
        return self.contact_preferences.by_membership_id(value)

    def remove_contact_preference(self, contact_preference_id: str) -> None:
        """Delete a contact preference that exists."""
        self.find_contact_preference(contact_preference_id)
        self.contact_preferences.remove(contact_preference_id)

    def lapse_memberships(self, today: date) -> int:
        """Move every active membership past MEMBERSHIP_LAPSE_GRACE_DAYS to lapsed."""
        moved = 0
        for membership in self.memberships.in_status('active'):
            if is_past_membership_lapse_grace_days(membership, today):
                check_membership_move(membership.status, 'lapsed')
                self.memberships.set_status(membership.id, 'lapsed')
                moved += 1
        return moved
