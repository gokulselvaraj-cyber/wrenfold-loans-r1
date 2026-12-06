-- Branch shop: tables used by loans/shop/stores.py

CREATE TABLE shop_tills (
    id         VARCHAR(24)  PRIMARY KEY,
    branch_id  VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    label      VARCHAR(40)  NOT NULL
);

CREATE INDEX shop_tills_branch_id_idx ON shop_tills (branch_id);

CREATE TABLE shop_till_sessions (
    id                   VARCHAR(24)  PRIMARY KEY,
    till_id              VARCHAR(24)  NOT NULL REFERENCES shop_tills (id),
    opened_on            DATE         NOT NULL,
    opening_float_pence  INTEGER      NOT NULL CHECK (opening_float_pence >= 0),
    status               VARCHAR(16)  NOT NULL
);

CREATE INDEX shop_till_sessions_till_id_idx ON shop_till_sessions (till_id);

CREATE TABLE shop_sale_items (
    id             VARCHAR(24)  PRIMARY KEY,
    code           VARCHAR(12)  NOT NULL,
    label          VARCHAR(80)  NOT NULL,
    price_pence    INTEGER      NOT NULL CHECK (price_pence >= 0),
    vat_band_code  VARCHAR(4)   NOT NULL
);

CREATE TABLE shop_sales (
    id               VARCHAR(24)  PRIMARY KEY,
    till_session_id  VARCHAR(24)  NOT NULL REFERENCES shop_till_sessions (id),
    sold_on          DATE         NOT NULL,
    total_pence      INTEGER      NOT NULL CHECK (total_pence >= 0)
);

CREATE INDEX shop_sales_till_session_id_idx ON shop_sales (till_session_id);

CREATE TABLE shop_sale_lines (
    id            VARCHAR(24)  PRIMARY KEY,
    sale_id       VARCHAR(24)  NOT NULL REFERENCES shop_sales (id),
    sale_item_id  VARCHAR(24)  NOT NULL REFERENCES shop_sale_items (id),
    quantity      INTEGER      NOT NULL CHECK (quantity BETWEEN 1 AND 99)
);

CREATE INDEX shop_sale_lines_sale_id_idx ON shop_sale_lines (sale_id);
CREATE INDEX shop_sale_lines_sale_item_id_idx ON shop_sale_lines (sale_item_id);
