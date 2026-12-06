"""HTTP endpoints of membership, mounted under /membership by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.membership.desk import MembershipDesk
from loans.membership.errors import MembershipInputError, MembershipNotFound, MembershipRuleBroken
from loans.membership.models import MemberCategory, Membership, LibraryCard, GuardianLink, ContactPreference

router = APIRouter()
desk = MembershipDesk()


@router.post("/member-categories", status_code=201)
def create_member_category(body: dict) -> dict:
    """Add a member category from the fields in the request body."""
    try:
        member_category = desk.add_member_category(MemberCategory(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (MembershipInputError, MembershipRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(member_category)


@router.get("/member-categories/{member_category_id}")
def read_member_category(member_category_id: str) -> dict:
    """One member category by id."""
    try:
        return asdict(desk.find_member_category(member_category_id))
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/member-categories")
def browse_member_categories(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of member categories."""
    return [asdict(x) for x in desk.list_member_categories(min(limit, 500), max(offset, 0))]


@router.delete("/member-categories/{member_category_id}", status_code=204)
def delete_member_category(member_category_id: str) -> None:
    """Delete a member category."""
    try:
        desk.remove_member_category(member_category_id)
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/memberships", status_code=201)
def create_membership(body: dict) -> dict:
    """Add a membership from the fields in the request body."""
    try:
        membership = desk.add_membership(Membership(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (MembershipInputError, MembershipRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(membership)


@router.get("/memberships/{membership_id}")
def read_membership(membership_id: str) -> dict:
    """One membership by id."""
    try:
        return asdict(desk.find_membership(membership_id))
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/memberships")
def browse_memberships(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of memberships."""
    return [asdict(x) for x in desk.list_memberships(min(limit, 500), max(offset, 0))]


@router.get("/memberships/by-category-id/{value}")
def memberships_by_category_id(value: str) -> list[dict]:
    """The memberships that point at one member category."""
    return [asdict(x) for x in desk.memberships_for_category_id(value)]


@router.post("/memberships/{membership_id}/status")
def change_membership_status(membership_id: str, to: str) -> dict:
    """Move a membership to another status."""
    try:
        return asdict(desk.move_membership(membership_id, to))
    except MembershipRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/library-cards", status_code=201)
def create_library_card(body: dict) -> dict:
    """Add a library card from the fields in the request body."""
    try:
        library_card = desk.add_library_card(LibraryCard(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (MembershipInputError, MembershipRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(library_card)


@router.get("/library-cards/{library_card_id}")
def read_library_card(library_card_id: str) -> dict:
    """One library card by id."""
    try:
        return asdict(desk.find_library_card(library_card_id))
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/library-cards")
def browse_library_cards(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of library cards."""
    return [asdict(x) for x in desk.list_library_cards(min(limit, 500), max(offset, 0))]


@router.get("/library-cards/by-membership-id/{value}")
def library_cards_by_membership_id(value: str) -> list[dict]:
    """The library cards that point at one membership."""
    return [asdict(x) for x in desk.library_cards_for_membership_id(value)]


@router.post("/library-cards/{library_card_id}/status")
def change_library_card_status(library_card_id: str, to: str) -> dict:
    """Move a library card to another status."""
    try:
        return asdict(desk.move_library_card(library_card_id, to))
    except MembershipRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/guardian-links", status_code=201)
def create_guardian_link(body: dict) -> dict:
    """Add a guardian link from the fields in the request body."""
    try:
        guardian_link = desk.add_guardian_link(GuardianLink(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (MembershipInputError, MembershipRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(guardian_link)


@router.get("/guardian-links/{guardian_link_id}")
def read_guardian_link(guardian_link_id: str) -> dict:
    """One guardian link by id."""
    try:
        return asdict(desk.find_guardian_link(guardian_link_id))
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/guardian-links")
def browse_guardian_links(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of guardian links."""
    return [asdict(x) for x in desk.list_guardian_links(min(limit, 500), max(offset, 0))]


@router.get("/guardian-links/by-membership-id/{value}")
def guardian_links_by_membership_id(value: str) -> list[dict]:
    """The guardian links that point at one membership."""
    return [asdict(x) for x in desk.guardian_links_for_membership_id(value)]


@router.delete("/guardian-links/{guardian_link_id}", status_code=204)
def delete_guardian_link(guardian_link_id: str) -> None:
    """Delete a guardian link."""
    try:
        desk.remove_guardian_link(guardian_link_id)
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/contact-preferences", status_code=201)
def create_contact_preference(body: dict) -> dict:
    """Add a contact preference from the fields in the request body."""
    try:
        contact_preference = desk.add_contact_preference(ContactPreference(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (MembershipInputError, MembershipRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(contact_preference)


@router.get("/contact-preferences/{contact_preference_id}")
def read_contact_preference(contact_preference_id: str) -> dict:
    """One contact preference by id."""
    try:
        return asdict(desk.find_contact_preference(contact_preference_id))
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/contact-preferences")
def browse_contact_preferences(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of contact preferences."""
    return [asdict(x) for x in desk.list_contact_preferences(min(limit, 500), max(offset, 0))]


@router.get("/contact-preferences/by-membership-id/{value}")
def contact_preferences_by_membership_id(value: str) -> list[dict]:
    """The contact preferences that point at one membership."""
    return [asdict(x) for x in desk.contact_preferences_for_membership_id(value)]


@router.delete("/contact-preferences/{contact_preference_id}", status_code=204)
def delete_contact_preference(contact_preference_id: str) -> None:
    """Delete a contact preference."""
    try:
        desk.remove_contact_preference(contact_preference_id)
    except MembershipNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
