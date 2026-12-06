"""Rules of member accounts; the reason for each value is in docs/domains/accounts.md."""

from loans.accounts.errors import AccountsRuleBroken
from loans.accounts.models import MemberCharge, PaymentRefund

MAX_SINGLE_CHARGE_PENCE = 15000
MAX_DESK_REFUND_PENCE = 5000

MEMBER_CHARGE_MOVES = {
    'open': ('paid', 'waived', 'written_off'),
    'paid': (),
    'waived': (),
    'written_off': (),
}


def check_max_single_charge_pence(member_charge: MemberCharge) -> None:
    """amount_pence must be at most MAX_SINGLE_CHARGE_PENCE."""
    if member_charge.amount_pence > MAX_SINGLE_CHARGE_PENCE:
        raise AccountsRuleBroken("MAX_SINGLE_CHARGE_PENCE", f"amount_pence must be at most {MAX_SINGLE_CHARGE_PENCE}")


def check_max_desk_refund_pence(payment_refund: PaymentRefund) -> None:
    """amount_pence must be at most MAX_DESK_REFUND_PENCE."""
    if payment_refund.amount_pence > MAX_DESK_REFUND_PENCE:
        raise AccountsRuleBroken("MAX_DESK_REFUND_PENCE", f"amount_pence must be at most {MAX_DESK_REFUND_PENCE}")


def check_member_charge_move(current: str, wanted: str) -> None:
    """A member charge moves only along MEMBER_CHARGE_MOVES."""
    if wanted not in MEMBER_CHARGE_MOVES.get(current, ()):
        raise AccountsRuleBroken("MEMBER_CHARGE_MOVES", f"cannot move from {current} to {wanted}")
