-- Inter-library lending: tables used by loans/interlending/stores.py

CREATE TABLE interlending_partner_libraries (
    id            VARCHAR(24)  PRIMARY KEY,
    code          VARCHAR(8)   NOT NULL,
    name          VARCHAR(120) NOT NULL,
    network_code  VARCHAR(8)   NOT NULL
);

CREATE TABLE interlending_lending_requests (
    id                  VARCHAR(24)  PRIMARY KEY,
    partner_library_id  VARCHAR(24)  NOT NULL REFERENCES interlending_partner_libraries (id),
    edition_id          VARCHAR(24)  NOT NULL REFERENCES catalogue_editions (id),
    member_id           VARCHAR(12)  NOT NULL REFERENCES members (id),
    requested_on        DATE         NOT NULL,
    status              VARCHAR(16)  NOT NULL
);

CREATE INDEX interlending_lending_requests_partner_library_id_idx ON interlending_lending_requests (partner_library_id);
CREATE INDEX interlending_lending_requests_edition_id_idx ON interlending_lending_requests (edition_id);
CREATE INDEX interlending_lending_requests_member_id_idx ON interlending_lending_requests (member_id);

CREATE TABLE interlending_outbound_parcels (
    id                  VARCHAR(24)  PRIMARY KEY,
    lending_request_id  VARCHAR(24)  NOT NULL REFERENCES interlending_lending_requests (id),
    sent_on             DATE         NOT NULL,
    carrier_code        VARCHAR(8)   NOT NULL,
    carrier_ref         VARCHAR(24)  NOT NULL
);

CREATE INDEX interlending_outbound_parcels_lending_request_id_idx ON interlending_outbound_parcels (lending_request_id);

CREATE TABLE interlending_inbound_parcels (
    id                  VARCHAR(24)  PRIMARY KEY,
    lending_request_id  VARCHAR(24)  NOT NULL REFERENCES interlending_lending_requests (id),
    received_on         DATE         NOT NULL,
    carrier_code        VARCHAR(8)   NOT NULL
);

CREATE INDEX interlending_inbound_parcels_lending_request_id_idx ON interlending_inbound_parcels (lending_request_id);

CREATE TABLE interlending_partner_invoices (
    id                  VARCHAR(24)  PRIMARY KEY,
    partner_library_id  VARCHAR(24)  NOT NULL REFERENCES interlending_partner_libraries (id),
    invoice_ref         VARCHAR(20)  NOT NULL,
    invoiced_on         DATE         NOT NULL,
    amount_pence        INTEGER      NOT NULL CHECK (amount_pence >= 0)
);

CREATE INDEX interlending_partner_invoices_partner_library_id_idx ON interlending_partner_invoices (partner_library_id);
