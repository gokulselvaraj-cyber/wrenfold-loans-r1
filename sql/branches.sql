-- Branches: tables used by loans/branches/stores.py

CREATE TABLE branches_branches (
    id             VARCHAR(24)  PRIMARY KEY,
    code           VARCHAR(8)   NOT NULL,
    name           VARCHAR(80)  NOT NULL,
    region_code    VARCHAR(8)   NOT NULL,
    opened_on      DATE         NOT NULL,
    floor_area_m2  INTEGER      NOT NULL CHECK (floor_area_m2 BETWEEN 20 AND 20000)
);

CREATE TABLE branches_opening_sessions (
    id         VARCHAR(24)  PRIMARY KEY,
    branch_id  VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    weekday    INTEGER      NOT NULL CHECK (weekday BETWEEN 0 AND 6),
    opens_at   CHAR(5)      NOT NULL,
    closes_at  CHAR(5)      NOT NULL
);

CREATE INDEX branches_opening_sessions_branch_id_idx ON branches_opening_sessions (branch_id);

CREATE TABLE branches_closures (
    id           VARCHAR(24)  PRIMARY KEY,
    branch_id    VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    starts_on    DATE         NOT NULL,
    ends_on      DATE         NOT NULL,
    reason_code  VARCHAR(12)  NOT NULL
);

CREATE INDEX branches_closures_branch_id_idx ON branches_closures (branch_id);

CREATE TABLE branches_service_counters (
    id            VARCHAR(24)  PRIMARY KEY,
    branch_id     VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    label         VARCHAR(40)  NOT NULL,
    self_service  BOOLEAN      NOT NULL
);

CREATE INDEX branches_service_counters_branch_id_idx ON branches_service_counters (branch_id);

CREATE TABLE branches_mobile_stops (
    id              VARCHAR(24)  PRIMARY KEY,
    route_code      VARCHAR(8)   NOT NULL,
    stop_label      VARCHAR(80)  NOT NULL,
    weekday         INTEGER      NOT NULL CHECK (weekday BETWEEN 0 AND 6),
    arrives_at      CHAR(5)      NOT NULL,
    minutes_parked  INTEGER      NOT NULL CHECK (minutes_parked BETWEEN 5 AND 240)
);
