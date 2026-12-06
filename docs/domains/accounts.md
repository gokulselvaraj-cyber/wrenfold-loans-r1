# Member accounts

Keeps each member's money matters: kinds of charge, charges raised, payments made, charges waived and payments refunded.

The code is in `loans/accounts/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`AccountsDesk`) and the HTTP endpoints in `api.py`, mounted under `/accounts`. The tables are in `sql/accounts.sql`.

## Records

| Record | Table | Fields |
|---|---|---|
| `ChargeKind` | `accounts_charge_kinds` | code, label, standard_pence |
| `MemberCharge` | `accounts_member_charges` | member_id, charge_kind_id (a `ChargeKind`), amount_pence, raised_on, status |
| `MemberPayment` | `accounts_member_payments` | member_id, amount_pence, paid_on, method_code |
| `ChargeWaiver` | `accounts_charge_waivers` | member_charge_id (a `MemberCharge`), reason_code, approved_by_role, waived_on |
| `PaymentRefund` | `accounts_payment_refunds` | member_payment_id (a `MemberPayment`), amount_pence, refunded_on |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_SINGLE_CHARGE_PENCE` | 15,000 | `MemberCharge.amount_pence`, highest value | The most expensive item a member can borrow costs £150 to replace; any larger single charge needs the finance team, not the desk. |
| `MAX_DESK_REFUND_PENCE` | 5,000 | `PaymentRefund.amount_pence`, highest value | Desk staff may refund up to £50; above that the refund goes through the council's payments office so that it is matched to the original payment. |

## Status changes

`MemberCharge.status` (`MEMBER_CHARGE_MOVES`): open to paid, waived, written_off; paid is final; waived is final; written_off is final. A charge is settled once, by payment, waiver or write-off, so the account's balance can always be rebuilt from its history.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/accounts/charge-kinds` | add a charge kind |
| GET | `/accounts/charge-kinds/{id}` | one charge kind |
| GET | `/accounts/charge-kinds` | a page of charge kinds |
| DELETE | `/accounts/charge-kinds/{id}` | delete a charge kind |
| POST | `/accounts/member-charges` | add a member charge |
| GET | `/accounts/member-charges/{id}` | one member charge |
| GET | `/accounts/member-charges` | a page of member charges |
| GET | `/accounts/member-charges/by-charge-kind-id/{id}` | the member charges of one charge kind |
| POST | `/accounts/member-charges/{id}/status?to=` | move to another status |
| POST | `/accounts/member-payments` | add a member payment |
| GET | `/accounts/member-payments/{id}` | one member payment |
| GET | `/accounts/member-payments` | a page of member payments |
| DELETE | `/accounts/member-payments/{id}` | delete a member payment |
| POST | `/accounts/charge-waivers` | add a charge waiver |
| GET | `/accounts/charge-waivers/{id}` | one charge waiver |
| GET | `/accounts/charge-waivers` | a page of charge waivers |
| GET | `/accounts/charge-waivers/by-member-charge-id/{id}` | the charge waivers of one member charge |
| DELETE | `/accounts/charge-waivers/{id}` | delete a charge waiver |
| POST | `/accounts/payment-refunds` | add a payment refund |
| GET | `/accounts/payment-refunds/{id}` | one payment refund |
| GET | `/accounts/payment-refunds` | a page of payment refunds |
| GET | `/accounts/payment-refunds/by-member-payment-id/{id}` | the payment refunds of one member payment |
| DELETE | `/accounts/payment-refunds/{id}` | delete a payment refund |
