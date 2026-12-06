-- Public computers: tables used by loans/publicpc/stores.py

CREATE TABLE publicpc_public_computers (
    id          VARCHAR(24)  PRIMARY KEY,
    branch_id   VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    asset_tag   VARCHAR(16)  NOT NULL,
    accessible  BOOLEAN      NOT NULL
);

CREATE INDEX publicpc_public_computers_branch_id_idx ON publicpc_public_computers (branch_id);

CREATE TABLE publicpc_computer_bookings (
    id                  VARCHAR(24)  PRIMARY KEY,
    public_computer_id  VARCHAR(24)  NOT NULL REFERENCES publicpc_public_computers (id),
    member_id           VARCHAR(12)  NOT NULL REFERENCES members (id),
    booked_for          DATE         NOT NULL,
    starts_at           CHAR(5)      NOT NULL,
    minutes             INTEGER      NOT NULL CHECK (minutes BETWEEN 15 AND 240)
);

CREATE INDEX publicpc_computer_bookings_public_computer_id_idx ON publicpc_computer_bookings (public_computer_id);
CREATE INDEX publicpc_computer_bookings_member_id_idx ON publicpc_computer_bookings (member_id);

CREATE TABLE publicpc_print_price_bands (
    id              VARCHAR(24)  PRIMARY KEY,
    code            VARCHAR(8)   NOT NULL,
    label           VARCHAR(40)  NOT NULL,
    pence_per_page  INTEGER      NOT NULL CHECK (pence_per_page >= 0)
);

CREATE TABLE publicpc_print_jobs (
    id                   VARCHAR(24)  PRIMARY KEY,
    public_computer_id   VARCHAR(24)  NOT NULL REFERENCES publicpc_public_computers (id),
    print_price_band_id  VARCHAR(24)  NOT NULL REFERENCES publicpc_print_price_bands (id),
    pages                INTEGER      NOT NULL CHECK (pages BETWEEN 1 AND 500),
    printed_on           DATE         NOT NULL
);

CREATE INDEX publicpc_print_jobs_public_computer_id_idx ON publicpc_print_jobs (public_computer_id);
CREATE INDEX publicpc_print_jobs_print_price_band_id_idx ON publicpc_print_jobs (print_price_band_id);

CREATE TABLE publicpc_print_allowances (
    id               VARCHAR(24)  PRIMARY KEY,
    member_id        VARCHAR(12)  NOT NULL REFERENCES members (id),
    allowance_month  VARCHAR(7)   NOT NULL,
    free_pages       INTEGER      NOT NULL CHECK (free_pages BETWEEN 0 AND 200)
);

CREATE INDEX publicpc_print_allowances_member_id_idx ON publicpc_print_allowances (member_id);
