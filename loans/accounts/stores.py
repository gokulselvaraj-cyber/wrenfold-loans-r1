"""Storage of member accounts in the branch database (tables in sql/accounts.sql)."""
from loans.accounts.models import ChargeKind, MemberCharge, MemberPayment, ChargeWaiver, PaymentRefund
from loans.storage import branch_db


class ChargeKindStore:
    """ChargeKind records in table accounts_charge_kinds."""

    def add(self, charge_kind: ChargeKind) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO accounts_charge_kinds (id, code, label, standard_pence) "
                "VALUES (?, ?, ?, ?)",
                charge_kind.as_row(),
            )

    def get(self, charge_kind_id: str) -> ChargeKind | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, standard_pence FROM accounts_charge_kinds WHERE id = ?", (charge_kind_id,)).fetchone()
        return ChargeKind.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ChargeKind]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, standard_pence FROM accounts_charge_kinds ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ChargeKind.from_row(r) for r in rows]

    def remove(self, charge_kind_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM accounts_charge_kinds WHERE id = ?", (charge_kind_id,))


class MemberChargeStore:
    """MemberCharge records in table accounts_member_charges."""

    def add(self, member_charge: MemberCharge) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO accounts_member_charges (id, member_id, charge_kind_id, amount_pence, raised_on, status) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                member_charge.as_row(),
            )

    def get(self, member_charge_id: str) -> MemberCharge | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_id, charge_kind_id, amount_pence, raised_on, status FROM accounts_member_charges WHERE id = ?", (member_charge_id,)).fetchone()
        return MemberCharge.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[MemberCharge]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, charge_kind_id, amount_pence, raised_on, status FROM accounts_member_charges ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [MemberCharge.from_row(r) for r in rows]

    def by_charge_kind_id(self, value: str) -> list[MemberCharge]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, charge_kind_id, amount_pence, raised_on, status FROM accounts_member_charges WHERE charge_kind_id = ? ORDER BY id", (value,)).fetchall()
        return [MemberCharge.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[MemberCharge]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, charge_kind_id, amount_pence, raised_on, status FROM accounts_member_charges WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [MemberCharge.from_row(r) for r in rows]

    def set_status(self, member_charge_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE accounts_member_charges SET status = ? WHERE id = ?", (status, member_charge_id))


class MemberPaymentStore:
    """MemberPayment records in table accounts_member_payments."""

    def add(self, member_payment: MemberPayment) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO accounts_member_payments (id, member_id, amount_pence, paid_on, method_code) "
                "VALUES (?, ?, ?, ?, ?)",
                member_payment.as_row(),
            )

    def get(self, member_payment_id: str) -> MemberPayment | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_id, amount_pence, paid_on, method_code FROM accounts_member_payments WHERE id = ?", (member_payment_id,)).fetchone()
        return MemberPayment.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[MemberPayment]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, amount_pence, paid_on, method_code FROM accounts_member_payments ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [MemberPayment.from_row(r) for r in rows]

    def remove(self, member_payment_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM accounts_member_payments WHERE id = ?", (member_payment_id,))


class ChargeWaiverStore:
    """ChargeWaiver records in table accounts_charge_waivers."""

    def add(self, charge_waiver: ChargeWaiver) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO accounts_charge_waivers (id, member_charge_id, reason_code, approved_by_role, waived_on) "
                "VALUES (?, ?, ?, ?, ?)",
                charge_waiver.as_row(),
            )

    def get(self, charge_waiver_id: str) -> ChargeWaiver | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_charge_id, reason_code, approved_by_role, waived_on FROM accounts_charge_waivers WHERE id = ?", (charge_waiver_id,)).fetchone()
        return ChargeWaiver.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ChargeWaiver]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_charge_id, reason_code, approved_by_role, waived_on FROM accounts_charge_waivers ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ChargeWaiver.from_row(r) for r in rows]

    def by_member_charge_id(self, value: str) -> list[ChargeWaiver]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_charge_id, reason_code, approved_by_role, waived_on FROM accounts_charge_waivers WHERE member_charge_id = ? ORDER BY id", (value,)).fetchall()
        return [ChargeWaiver.from_row(r) for r in rows]

    def remove(self, charge_waiver_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM accounts_charge_waivers WHERE id = ?", (charge_waiver_id,))


class PaymentRefundStore:
    """PaymentRefund records in table accounts_payment_refunds."""

    def add(self, payment_refund: PaymentRefund) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO accounts_payment_refunds (id, member_payment_id, amount_pence, refunded_on) "
                "VALUES (?, ?, ?, ?)",
                payment_refund.as_row(),
            )

    def get(self, payment_refund_id: str) -> PaymentRefund | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_payment_id, amount_pence, refunded_on FROM accounts_payment_refunds WHERE id = ?", (payment_refund_id,)).fetchone()
        return PaymentRefund.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PaymentRefund]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_payment_id, amount_pence, refunded_on FROM accounts_payment_refunds ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PaymentRefund.from_row(r) for r in rows]

    def by_member_payment_id(self, value: str) -> list[PaymentRefund]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_payment_id, amount_pence, refunded_on FROM accounts_payment_refunds WHERE member_payment_id = ? ORDER BY id", (value,)).fetchall()
        return [PaymentRefund.from_row(r) for r in rows]

    def remove(self, payment_refund_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM accounts_payment_refunds WHERE id = ?", (payment_refund_id,))
