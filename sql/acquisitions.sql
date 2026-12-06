-- Acquisitions: tables used by loans/acquisitions/stores.py

CREATE TABLE acquisitions_suppliers (
    id            VARCHAR(24)  PRIMARY KEY,
    name          VARCHAR(120) NOT NULL,
    account_ref   VARCHAR(16)  NOT NULL,
    country_code  VARCHAR(2)   NOT NULL
);

CREATE TABLE acquisitions_funds (
    id                VARCHAR(24)  PRIMARY KEY,
    code              VARCHAR(8)   NOT NULL,
    label             VARCHAR(80)  NOT NULL,
    fund_year         INTEGER      NOT NULL CHECK (fund_year BETWEEN 2000 AND 2100),
    allocation_pence  INTEGER      NOT NULL CHECK (allocation_pence >= 0)
);

CREATE TABLE acquisitions_purchase_orders (
    id           VARCHAR(24)  PRIMARY KEY,
    supplier_id  VARCHAR(24)  NOT NULL REFERENCES acquisitions_suppliers (id),
    fund_id      VARCHAR(24)  NOT NULL REFERENCES acquisitions_funds (id),
    ordered_on   DATE         NOT NULL,
    status       VARCHAR(16)  NOT NULL
);

CREATE INDEX acquisitions_purchase_orders_supplier_id_idx ON acquisitions_purchase_orders (supplier_id);
CREATE INDEX acquisitions_purchase_orders_fund_id_idx ON acquisitions_purchase_orders (fund_id);

CREATE TABLE acquisitions_order_lines (
    id                 VARCHAR(24)  PRIMARY KEY,
    purchase_order_id  VARCHAR(24)  NOT NULL REFERENCES acquisitions_purchase_orders (id),
    edition_id         VARCHAR(24)  NOT NULL REFERENCES catalogue_editions (id),
    quantity           INTEGER      NOT NULL CHECK (quantity BETWEEN 1 AND 500),
    unit_price_pence   INTEGER      NOT NULL CHECK (unit_price_pence >= 0)
);

CREATE INDEX acquisitions_order_lines_purchase_order_id_idx ON acquisitions_order_lines (purchase_order_id);
CREATE INDEX acquisitions_order_lines_edition_id_idx ON acquisitions_order_lines (edition_id);

CREATE TABLE acquisitions_supplier_invoices (
    id                 VARCHAR(24)  PRIMARY KEY,
    purchase_order_id  VARCHAR(24)  NOT NULL REFERENCES acquisitions_purchase_orders (id),
    supplier_ref       VARCHAR(20)  NOT NULL,
    invoiced_on        DATE         NOT NULL,
    amount_pence       INTEGER      NOT NULL CHECK (amount_pence >= 0)
);

CREATE INDEX acquisitions_supplier_invoices_purchase_order_id_idx ON acquisitions_supplier_invoices (purchase_order_id);
