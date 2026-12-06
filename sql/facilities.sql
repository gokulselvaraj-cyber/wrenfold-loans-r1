-- Facilities: tables used by loans/facilities/stores.py

CREATE TABLE facilities_buildings (
    id          VARCHAR(24)  PRIMARY KEY,
    branch_id   VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    label       VARCHAR(80)  NOT NULL,
    built_year  INTEGER      NOT NULL CHECK (built_year BETWEEN 1800 AND 2100),
    listed      BOOLEAN      NOT NULL
);

CREATE INDEX facilities_buildings_branch_id_idx ON facilities_buildings (branch_id);

CREATE TABLE facilities_building_assets (
    id            VARCHAR(24)  PRIMARY KEY,
    building_id   VARCHAR(24)  NOT NULL REFERENCES facilities_buildings (id),
    asset_tag     VARCHAR(16)  NOT NULL,
    kind_code     VARCHAR(12)  NOT NULL,
    installed_on  DATE         NOT NULL
);

CREATE INDEX facilities_building_assets_building_id_idx ON facilities_building_assets (building_id);

CREATE TABLE facilities_fault_reports (
    id                 VARCHAR(24)  PRIMARY KEY,
    building_asset_id  VARCHAR(24)  NOT NULL REFERENCES facilities_building_assets (id),
    reported_on        DATE         NOT NULL,
    priority           INTEGER      NOT NULL CHECK (priority BETWEEN 1 AND 4),
    status             VARCHAR(16)  NOT NULL
);

CREATE INDEX facilities_fault_reports_building_asset_id_idx ON facilities_fault_reports (building_asset_id);

CREATE TABLE facilities_service_contracts (
    id               VARCHAR(24)  PRIMARY KEY,
    contractor_code  VARCHAR(12)  NOT NULL,
    kind_code        VARCHAR(12)  NOT NULL,
    starts_on        DATE         NOT NULL,
    ends_on          DATE         NOT NULL,
    annual_pence     INTEGER      NOT NULL CHECK (annual_pence >= 0)
);

CREATE TABLE facilities_safety_inspections (
    id            VARCHAR(24)  PRIMARY KEY,
    building_id   VARCHAR(24)  NOT NULL REFERENCES facilities_buildings (id),
    inspected_on  DATE         NOT NULL,
    kind_code     VARCHAR(12)  NOT NULL,
    passed        BOOLEAN      NOT NULL
);

CREATE INDEX facilities_safety_inspections_building_id_idx ON facilities_safety_inspections (building_id);
