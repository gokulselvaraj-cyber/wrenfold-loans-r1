-- Member accounts: tables used by loans/accounts/stores.py

CREATE TABLE accounts_charge_kinds (
    id              VARCHAR(24)  PRIMARY KEY,
    code            VARCHAR(12)  NOT NULL,
    label           VARCHAR(80)  NOT NULL,
    standard_pence  INTEGER      NOT NULL CHECK (standard_pence >= 0)
);

CREATE TABLE accounts_member_charges (
    id              VARCHAR(24)  PRIMARY KEY,
    member_id       VARCHAR(12)  NOT NULL REFERENCES members (id),
    charge_kind_id  VARCHAR(24)  NOT NULL REFERENCES accounts_charge_kinds (id),
    amount_pence    INTEGER      NOT NULL CHECK (amount_pence >= 0),
    raised_on       DATE         NOT NULL,
    status          VARCHAR(16)  NOT NULL
);

CREATE INDEX accounts_member_charges_charge_kind_id_idx ON accounts_member_charges (charge_kind_id);
CREATE INDEX accounts_member_charges_member_id_idx ON accounts_member_charges (member_id);

CREATE TABLE accounts_member_payments (
    id            VARCHAR(24)  PRIMARY KEY,
    member_id     VARCHAR(12)  NOT NULL REFERENCES members (id),
    amount_pence  INTEGER      NOT NULL CHECK (amount_pence >= 0),
    paid_on       DATE         NOT NULL,
    method_code   VARCHAR(8)   NOT NULL
);

CREATE INDEX accounts_member_payments_member_id_idx ON accounts_member_payments (member_id);

CREATE TABLE accounts_charge_waivers (
    id                VARCHAR(24)  PRIMARY KEY,
    member_charge_id  VARCHAR(24)  NOT NULL REFERENCES accounts_member_charges (id),
    reason_code       VARCHAR(12)  NOT NULL,
    approved_by_role  VARCHAR(12)  NOT NULL,
    waived_on         DATE         NOT NULL
);

CREATE INDEX accounts_charge_waivers_member_charge_id_idx ON accounts_charge_waivers (member_charge_id);

CREATE TABLE accounts_payment_refunds (
    id                 VARCHAR(24)  PRIMARY KEY,
    member_payment_id  VARCHAR(24)  NOT NULL REFERENCES accounts_member_payments (id),
    amount_pence       INTEGER      NOT NULL CHECK (amount_pence >= 0),
    refunded_on        DATE         NOT NULL
);

CREATE INDEX accounts_payment_refunds_member_payment_id_idx ON accounts_payment_refunds (member_payment_id);
