-- Digital lending: tables used by loans/digital/stores.py

CREATE TABLE digital_digital_licences (
    id                  VARCHAR(24)  PRIMARY KEY,
    edition_id          VARCHAR(24)  NOT NULL REFERENCES catalogue_editions (id),
    supplier_id         VARCHAR(24)  NOT NULL REFERENCES acquisitions_suppliers (id),
    model_code          VARCHAR(8)   NOT NULL,
    concurrent_readers  INTEGER      NOT NULL CHECK (concurrent_readers BETWEEN 1 AND 100),
    expires_on          DATE         NOT NULL
);

CREATE INDEX digital_digital_licences_edition_id_idx ON digital_digital_licences (edition_id);
CREATE INDEX digital_digital_licences_supplier_id_idx ON digital_digital_licences (supplier_id);

CREATE TABLE digital_digital_lendings (
    id                  VARCHAR(24)  PRIMARY KEY,
    digital_licence_id  VARCHAR(24)  NOT NULL REFERENCES digital_digital_licences (id),
    member_id           VARCHAR(12)  NOT NULL REFERENCES members (id),
    started_on          DATE         NOT NULL,
    ends_on             DATE         NOT NULL
);

CREATE INDEX digital_digital_lendings_digital_licence_id_idx ON digital_digital_lendings (digital_licence_id);
CREATE INDEX digital_digital_lendings_member_id_idx ON digital_digital_lendings (member_id);

CREATE TABLE digital_reader_devices (
    id             VARCHAR(24)  PRIMARY KEY,
    member_id      VARCHAR(12)  NOT NULL REFERENCES members (id),
    platform_code  VARCHAR(8)   NOT NULL,
    registered_on  DATE         NOT NULL
);

CREATE INDEX digital_reader_devices_member_id_idx ON digital_reader_devices (member_id);

CREATE TABLE digital_licence_waitlists (
    id                  VARCHAR(24)  PRIMARY KEY,
    digital_licence_id  VARCHAR(24)  NOT NULL REFERENCES digital_digital_licences (id),
    member_id           VARCHAR(12)  NOT NULL REFERENCES members (id),
    joined_on           DATE         NOT NULL
);

CREATE INDEX digital_licence_waitlists_digital_licence_id_idx ON digital_licence_waitlists (digital_licence_id);
CREATE INDEX digital_licence_waitlists_member_id_idx ON digital_licence_waitlists (member_id);

CREATE TABLE digital_licence_usage (
    id                  VARCHAR(24)  PRIMARY KEY,
    digital_licence_id  VARCHAR(24)  NOT NULL REFERENCES digital_digital_licences (id),
    usage_month         VARCHAR(7)   NOT NULL,
    lendings_counted    INTEGER      NOT NULL CHECK (lendings_counted BETWEEN 0 AND 100000)
);

CREATE INDEX digital_licence_usage_digital_licence_id_idx ON digital_licence_usage (digital_licence_id);
