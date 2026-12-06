-- Stocktake: tables used by loans/stocktake/stores.py

CREATE TABLE stocktake_shelf_counts (
    id           VARCHAR(24)  PRIMARY KEY,
    branch_id    VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    started_on   DATE         NOT NULL,
    status       VARCHAR(16)  NOT NULL,
    finished_on  DATE
);

CREATE INDEX stocktake_shelf_counts_branch_id_idx ON stocktake_shelf_counts (branch_id);

CREATE TABLE stocktake_shelf_count_lines (
    id              VARCHAR(24)  PRIMARY KEY,
    shelf_count_id  VARCHAR(24)  NOT NULL REFERENCES stocktake_shelf_counts (id),
    shelf_mark      VARCHAR(24)  NOT NULL,
    copies_scanned  INTEGER      NOT NULL CHECK (copies_scanned BETWEEN 0 AND 2000)
);

CREATE INDEX stocktake_shelf_count_lines_shelf_count_id_idx ON stocktake_shelf_count_lines (shelf_count_id);

CREATE TABLE stocktake_count_discrepancies (
    id              VARCHAR(24)  PRIMARY KEY,
    shelf_count_id  VARCHAR(24)  NOT NULL REFERENCES stocktake_shelf_counts (id),
    copy_id         VARCHAR(24)  NOT NULL REFERENCES catalogue_copies (id),
    kind_code       VARCHAR(12)  NOT NULL
);

CREATE INDEX stocktake_count_discrepancies_shelf_count_id_idx ON stocktake_count_discrepancies (shelf_count_id);
CREATE INDEX stocktake_count_discrepancies_copy_id_idx ON stocktake_count_discrepancies (copy_id);

CREATE TABLE stocktake_copy_withdrawals (
    id            VARCHAR(24)  PRIMARY KEY,
    copy_id       VARCHAR(24)  NOT NULL REFERENCES catalogue_copies (id),
    withdrawn_on  DATE         NOT NULL,
    reason_code   VARCHAR(12)  NOT NULL
);

CREATE INDEX stocktake_copy_withdrawals_copy_id_idx ON stocktake_copy_withdrawals (copy_id);

CREATE TABLE stocktake_copy_repairs (
    id           VARCHAR(24)  PRIMARY KEY,
    copy_id      VARCHAR(24)  NOT NULL REFERENCES catalogue_copies (id),
    sent_on      DATE         NOT NULL,
    binder_ref   VARCHAR(16)  NOT NULL,
    returned_on  DATE
);

CREATE INDEX stocktake_copy_repairs_copy_id_idx ON stocktake_copy_repairs (copy_id);
