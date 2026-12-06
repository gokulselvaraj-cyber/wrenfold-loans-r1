-- Schools library service: tables used by loans/schools/stores.py

CREATE TABLE schools_school_accounts (
    id                VARCHAR(24)  PRIMARY KEY,
    school_code       VARCHAR(8)   NOT NULL,
    name              VARCHAR(120) NOT NULL,
    pupils            INTEGER      NOT NULL CHECK (pupils BETWEEN 1 AND 3000),
    subscribed_until  DATE         NOT NULL
);

CREATE TABLE schools_exchange_rounds (
    id         VARCHAR(24)  PRIMARY KEY,
    term_code  VARCHAR(8)   NOT NULL,
    starts_on  DATE         NOT NULL,
    ends_on    DATE         NOT NULL
);

CREATE TABLE schools_topic_boxes (
    id                 VARCHAR(24)  PRIMARY KEY,
    school_account_id  VARCHAR(24)  NOT NULL REFERENCES schools_school_accounts (id),
    exchange_round_id  VARCHAR(24)  NOT NULL REFERENCES schools_exchange_rounds (id),
    topic_code         VARCHAR(12)  NOT NULL,
    status             VARCHAR(16)  NOT NULL
);

CREATE INDEX schools_topic_boxes_school_account_id_idx ON schools_topic_boxes (school_account_id);
CREATE INDEX schools_topic_boxes_exchange_round_id_idx ON schools_topic_boxes (exchange_round_id);

CREATE TABLE schools_topic_box_items (
    id            VARCHAR(24)  PRIMARY KEY,
    topic_box_id  VARCHAR(24)  NOT NULL REFERENCES schools_topic_boxes (id),
    copy_id       VARCHAR(24)  NOT NULL REFERENCES catalogue_copies (id)
);

CREATE INDEX schools_topic_box_items_topic_box_id_idx ON schools_topic_box_items (topic_box_id);
CREATE INDEX schools_topic_box_items_copy_id_idx ON schools_topic_box_items (copy_id);

CREATE TABLE schools_school_visits (
    id                 VARCHAR(24)  PRIMARY KEY,
    school_account_id  VARCHAR(24)  NOT NULL REFERENCES schools_school_accounts (id),
    visit_date         DATE         NOT NULL,
    classes_seen       INTEGER      NOT NULL CHECK (classes_seen BETWEEN 1 AND 30)
);

CREATE INDEX schools_school_visits_school_account_id_idx ON schools_school_visits (school_account_id);
