"""What the desks can do with member accounts; every change is checked against its rules first."""
from loans.accounts.errors import AccountsNotFound
from loans.accounts.models import ChargeKind, MemberCharge, MemberPayment, ChargeWaiver, PaymentRefund
from loans.accounts.rules import check_max_desk_refund_pence, check_max_single_charge_pence, check_member_charge_move
from loans.accounts.stores import ChargeKindStore, MemberChargeStore, MemberPaymentStore, ChargeWaiverStore, PaymentRefundStore


class AccountsDesk:
    """Operations on member accounts."""

    def __init__(self) -> None:
        self.charge_kinds = ChargeKindStore()
        self.member_charges = MemberChargeStore()
        self.member_payments = MemberPaymentStore()
        self.charge_waivers = ChargeWaiverStore()
        self.payment_refunds = PaymentRefundStore()

    def add_charge_kind(self, charge_kind: ChargeKind) -> ChargeKind:
        """Check and store a new charge kind."""
        charge_kind.check()
        self.charge_kinds.add(charge_kind)
        return charge_kind

    def find_charge_kind(self, charge_kind_id: str) -> ChargeKind:
        """The charge kind with this id."""
        charge_kind = self.charge_kinds.get(charge_kind_id)
        if charge_kind is None:
            raise AccountsNotFound("charge kind", charge_kind_id)
        return charge_kind

    def list_charge_kinds(self, limit: int = 100, offset: int = 0) -> list[ChargeKind]:
        """One page of charge kinds, in id order."""
        return self.charge_kinds.page(limit, offset)

    def remove_charge_kind(self, charge_kind_id: str) -> None:
        """Delete a charge kind that exists."""
        self.find_charge_kind(charge_kind_id)
        self.charge_kinds.remove(charge_kind_id)

    def add_member_charge(self, member_charge: MemberCharge) -> MemberCharge:
        """Check and store a new member charge."""
        member_charge.check()
        self.find_charge_kind(member_charge.charge_kind_id)
        check_max_single_charge_pence(member_charge)
        self.member_charges.add(member_charge)
        return member_charge

    def find_member_charge(self, member_charge_id: str) -> MemberCharge:
        """The member charge with this id."""
        member_charge = self.member_charges.get(member_charge_id)
        if member_charge is None:
            raise AccountsNotFound("member charge", member_charge_id)
        return member_charge

    def list_member_charges(self, limit: int = 100, offset: int = 0) -> list[MemberCharge]:
        """One page of member charges, in id order."""
        return self.member_charges.page(limit, offset)

    def member_charges_for_charge_kind_id(self, value: str) -> list[MemberCharge]:
        """The member charges whose charge_kind_id is the given id."""
        return self.member_charges.by_charge_kind_id(value)

    def move_member_charge(self, member_charge_id: str, wanted: str) -> MemberCharge:
        """Move a member charge to another status, if the move is allowed."""
        member_charge = self.find_member_charge(member_charge_id)
        check_member_charge_move(member_charge.status, wanted)
        self.member_charges.set_status(member_charge_id, wanted)
        member_charge.status = wanted
        return member_charge

    def add_member_payment(self, member_payment: MemberPayment) -> MemberPayment:
        """Check and store a new member payment."""
        member_payment.check()
        self.member_payments.add(member_payment)
        return member_payment

    def find_member_payment(self, member_payment_id: str) -> MemberPayment:
        """The member payment with this id."""
        member_payment = self.member_payments.get(member_payment_id)
        if member_payment is None:
            raise AccountsNotFound("member payment", member_payment_id)
        return member_payment

    def list_member_payments(self, limit: int = 100, offset: int = 0) -> list[MemberPayment]:
        """One page of member payments, in id order."""
        return self.member_payments.page(limit, offset)

    def remove_member_payment(self, member_payment_id: str) -> None:
        """Delete a member payment that exists."""
        self.find_member_payment(member_payment_id)
        self.member_payments.remove(member_payment_id)

    def add_charge_waiver(self, charge_waiver: ChargeWaiver) -> ChargeWaiver:
        """Check and store a new charge waiver."""
        charge_waiver.check()
        self.find_member_charge(charge_waiver.member_charge_id)
        self.charge_waivers.add(charge_waiver)
        return charge_waiver

    def find_charge_waiver(self, charge_waiver_id: str) -> ChargeWaiver:
        """The charge waiver with this id."""
        charge_waiver = self.charge_waivers.get(charge_waiver_id)
        if charge_waiver is None:
            raise AccountsNotFound("charge waiver", charge_waiver_id)
        return charge_waiver

    def list_charge_waivers(self, limit: int = 100, offset: int = 0) -> list[ChargeWaiver]:
        """One page of charge waivers, in id order."""
        return self.charge_waivers.page(limit, offset)

    def charge_waivers_for_member_charge_id(self, value: str) -> list[ChargeWaiver]:
        """The charge waivers whose member_charge_id is the given id."""
        return self.charge_waivers.by_member_charge_id(value)

    def remove_charge_waiver(self, charge_waiver_id: str) -> None:
        """Delete a charge waiver that exists."""
        self.find_charge_waiver(charge_waiver_id)
        self.charge_waivers.remove(charge_waiver_id)

    def add_payment_refund(self, payment_refund: PaymentRefund) -> PaymentRefund:
        """Check and store a new payment refund."""
        payment_refund.check()
        self.find_member_payment(payment_refund.member_payment_id)
        check_max_desk_refund_pence(payment_refund)
        self.payment_refunds.add(payment_refund)
        return payment_refund

    def find_payment_refund(self, payment_refund_id: str) -> PaymentRefund:
        """The payment refund with this id."""
        payment_refund = self.payment_refunds.get(payment_refund_id)
        if payment_refund is None:
            raise AccountsNotFound("payment refund", payment_refund_id)
        return payment_refund

    def list_payment_refunds(self, limit: int = 100, offset: int = 0) -> list[PaymentRefund]:
        """One page of payment refunds, in id order."""
        return self.payment_refunds.page(limit, offset)

    def payment_refunds_for_member_payment_id(self, value: str) -> list[PaymentRefund]:
        """The payment refunds whose member_payment_id is the given id."""
        return self.payment_refunds.by_member_payment_id(value)

    def remove_payment_refund(self, payment_refund_id: str) -> None:
        """Delete a payment refund that exists."""
        self.find_payment_refund(payment_refund_id)
        self.payment_refunds.remove(payment_refund_id)
