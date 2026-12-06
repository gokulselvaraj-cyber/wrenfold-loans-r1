"""Storage of membership in the branch database (tables in sql/membership.sql)."""
from loans.membership.models import MemberCategory, Membership, LibraryCard, GuardianLink, ContactPreference
from loans.storage import branch_db


class MemberCategoryStore:
    """MemberCategory records in table membership_member_categories."""

    def add(self, member_category: MemberCategory) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO membership_member_categories (id, code, label, item_allowance, minimum_age) "
                "VALUES (?, ?, ?, ?, ?)",
                member_category.as_row(),
            )

    def get(self, member_category_id: str) -> MemberCategory | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, item_allowance, minimum_age FROM membership_member_categories WHERE id = ?", (member_category_id,)).fetchone()
        return MemberCategory.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[MemberCategory]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, item_allowance, minimum_age FROM membership_member_categories ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [MemberCategory.from_row(r) for r in rows]

    def remove(self, member_category_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM membership_member_categories WHERE id = ?", (member_category_id,))


class MembershipStore:
    """Membership records in table membership_memberships."""

    def add(self, membership: Membership) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO membership_memberships (id, member_id, category_id, home_branch, started_on, expires_on, status) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                membership.as_row(),
            )

    def get(self, membership_id: str) -> Membership | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_id, category_id, home_branch, started_on, expires_on, status FROM membership_memberships WHERE id = ?", (membership_id,)).fetchone()
        return Membership.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Membership]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, category_id, home_branch, started_on, expires_on, status FROM membership_memberships ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Membership.from_row(r) for r in rows]

    def by_category_id(self, value: str) -> list[Membership]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, category_id, home_branch, started_on, expires_on, status FROM membership_memberships WHERE category_id = ? ORDER BY id", (value,)).fetchall()
        return [Membership.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[Membership]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, category_id, home_branch, started_on, expires_on, status FROM membership_memberships WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [Membership.from_row(r) for r in rows]

    def set_status(self, membership_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE membership_memberships SET status = ? WHERE id = ?", (status, membership_id))


class LibraryCardStore:
    """LibraryCard records in table membership_library_cards."""

    def add(self, library_card: LibraryCard) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO membership_library_cards (id, membership_id, barcode, issued_on, status) "
                "VALUES (?, ?, ?, ?, ?)",
                library_card.as_row(),
            )

    def get(self, library_card_id: str) -> LibraryCard | None:
        with branch_db() as db:
            row = db.execute("SELECT id, membership_id, barcode, issued_on, status FROM membership_library_cards WHERE id = ?", (library_card_id,)).fetchone()
        return LibraryCard.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[LibraryCard]:
        with branch_db() as db:
            rows = db.execute("SELECT id, membership_id, barcode, issued_on, status FROM membership_library_cards ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [LibraryCard.from_row(r) for r in rows]

    def by_membership_id(self, value: str) -> list[LibraryCard]:
        with branch_db() as db:
            rows = db.execute("SELECT id, membership_id, barcode, issued_on, status FROM membership_library_cards WHERE membership_id = ? ORDER BY id", (value,)).fetchall()
        return [LibraryCard.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[LibraryCard]:
        with branch_db() as db:
            rows = db.execute("SELECT id, membership_id, barcode, issued_on, status FROM membership_library_cards WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [LibraryCard.from_row(r) for r in rows]

    def set_status(self, library_card_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE membership_library_cards SET status = ? WHERE id = ?", (status, library_card_id))


class GuardianLinkStore:
    """GuardianLink records in table membership_guardian_links."""

    def add(self, guardian_link: GuardianLink) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO membership_guardian_links (id, membership_id, guardian_member_id, relation_code, linked_on) "
                "VALUES (?, ?, ?, ?, ?)",
                guardian_link.as_row(),
            )

    def get(self, guardian_link_id: str) -> GuardianLink | None:
        with branch_db() as db:
            row = db.execute("SELECT id, membership_id, guardian_member_id, relation_code, linked_on FROM membership_guardian_links WHERE id = ?", (guardian_link_id,)).fetchone()
        return GuardianLink.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[GuardianLink]:
        with branch_db() as db:
            rows = db.execute("SELECT id, membership_id, guardian_member_id, relation_code, linked_on FROM membership_guardian_links ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [GuardianLink.from_row(r) for r in rows]

    def by_membership_id(self, value: str) -> list[GuardianLink]:
        with branch_db() as db:
            rows = db.execute("SELECT id, membership_id, guardian_member_id, relation_code, linked_on FROM membership_guardian_links WHERE membership_id = ? ORDER BY id", (value,)).fetchall()
        return [GuardianLink.from_row(r) for r in rows]

    def remove(self, guardian_link_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM membership_guardian_links WHERE id = ?", (guardian_link_id,))


class ContactPreferenceStore:
    """ContactPreference records in table membership_contact_preferences."""

    def add(self, contact_preference: ContactPreference) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO membership_contact_preferences (id, membership_id, channel_code, language_code, opted_in) "
                "VALUES (?, ?, ?, ?, ?)",
                contact_preference.as_row(),
            )

    def get(self, contact_preference_id: str) -> ContactPreference | None:
        with branch_db() as db:
            row = db.execute("SELECT id, membership_id, channel_code, language_code, opted_in FROM membership_contact_preferences WHERE id = ?", (contact_preference_id,)).fetchone()
        return ContactPreference.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ContactPreference]:
        with branch_db() as db:
            rows = db.execute("SELECT id, membership_id, channel_code, language_code, opted_in FROM membership_contact_preferences ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ContactPreference.from_row(r) for r in rows]

    def by_membership_id(self, value: str) -> list[ContactPreference]:
        with branch_db() as db:
            rows = db.execute("SELECT id, membership_id, channel_code, language_code, opted_in FROM membership_contact_preferences WHERE membership_id = ? ORDER BY id", (value,)).fetchall()
        return [ContactPreference.from_row(r) for r in rows]

    def remove(self, contact_preference_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM membership_contact_preferences WHERE id = ?", (contact_preference_id,))
