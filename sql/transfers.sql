-- Transfers: tables used by loans/transfers/stores.py

CREATE TABLE transfers_van_runs (
    id          VARCHAR(24)  PRIMARY KEY,
    route_code  VARCHAR(8)   NOT NULL,
    run_date    DATE         NOT NULL,
    departs_at  CHAR(5)      NOT NULL
);

CREATE TABLE transfers_transfer_requests (
    id              VARCHAR(24)  PRIMARY KEY,
    copy_id         VARCHAR(24)  NOT NULL REFERENCES catalogue_copies (id),
    from_branch_id  VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    to_branch_id    VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    requested_on    DATE         NOT NULL,
    status          VARCHAR(16)  NOT NULL
);

CREATE INDEX transfers_transfer_requests_copy_id_idx ON transfers_transfer_requests (copy_id);
CREATE INDEX transfers_transfer_requests_from_branch_id_idx ON transfers_transfer_requests (from_branch_id);
CREATE INDEX transfers_transfer_requests_to_branch_id_idx ON transfers_transfer_requests (to_branch_id);

CREATE TABLE transfers_crates (
    id              VARCHAR(24)  PRIMARY KEY,
    label           VARCHAR(12)  NOT NULL,
    van_run_id      VARCHAR(24)  NOT NULL REFERENCES transfers_van_runs (id),
    from_branch_id  VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    to_branch_id    VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    sealed_on       DATE         NOT NULL
);

CREATE INDEX transfers_crates_van_run_id_idx ON transfers_crates (van_run_id);
CREATE INDEX transfers_crates_from_branch_id_idx ON transfers_crates (from_branch_id);
CREATE INDEX transfers_crates_to_branch_id_idx ON transfers_crates (to_branch_id);

CREATE TABLE transfers_crate_lines (
    id                   VARCHAR(24)  PRIMARY KEY,
    crate_id             VARCHAR(24)  NOT NULL REFERENCES transfers_crates (id),
    transfer_request_id  VARCHAR(24)  NOT NULL REFERENCES transfers_transfer_requests (id)
);

CREATE INDEX transfers_crate_lines_crate_id_idx ON transfers_crate_lines (crate_id);
CREATE INDEX transfers_crate_lines_transfer_request_id_idx ON transfers_crate_lines (transfer_request_id);

CREATE TABLE transfers_crate_receipts (
    id           VARCHAR(24)  PRIMARY KEY,
    crate_id     VARCHAR(24)  NOT NULL REFERENCES transfers_crates (id),
    received_on  DATE         NOT NULL,
    lines_found  INTEGER      NOT NULL CHECK (lines_found BETWEEN 0 AND 500)
);

CREATE INDEX transfers_crate_receipts_crate_id_idx ON transfers_crate_receipts (crate_id);
