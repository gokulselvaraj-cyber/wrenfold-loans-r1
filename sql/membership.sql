-- Membership: tables used by loans/membership/stores.py

CREATE TABLE membership_member_categories (
    id              VARCHAR(24)  PRIMARY KEY,
    code            VARCHAR(8)   NOT NULL,
    label           VARCHAR(60)  NOT NULL,
    item_allowance  INTEGER      NOT NULL CHECK (item_allowance BETWEEN 1 AND 60),
    minimum_age     INTEGER      NOT NULL CHECK (minimum_age BETWEEN 0 AND 120)
);

CREATE TABLE membership_memberships (
    id           VARCHAR(24)  PRIMARY KEY,
    member_id    VARCHAR(12)  NOT NULL REFERENCES members (id),
    category_id  VARCHAR(24)  NOT NULL REFERENCES membership_member_categories (id),
    home_branch  VARCHAR(8)   NOT NULL,
    started_on   DATE         NOT NULL,
    expires_on   DATE         NOT NULL,
    status       VARCHAR(16)  NOT NULL
);

CREATE INDEX membership_memberships_category_id_idx ON membership_memberships (category_id);
CREATE INDEX membership_memberships_member_id_idx ON membership_memberships (member_id);

CREATE TABLE membership_library_cards (
    id             VARCHAR(24)  PRIMARY KEY,
    membership_id  VARCHAR(24)  NOT NULL REFERENCES membership_memberships (id),
    barcode        VARCHAR(14)  NOT NULL,
    issued_on      DATE         NOT NULL,
    status         VARCHAR(16)  NOT NULL
);

CREATE INDEX membership_library_cards_membership_id_idx ON membership_library_cards (membership_id);

CREATE TABLE membership_guardian_links (
    id                  VARCHAR(24)  PRIMARY KEY,
    membership_id       VARCHAR(24)  NOT NULL REFERENCES membership_memberships (id),
    guardian_member_id  VARCHAR(12)  NOT NULL,
    relation_code       VARCHAR(8)   NOT NULL,
    linked_on           DATE         NOT NULL
);

CREATE INDEX membership_guardian_links_membership_id_idx ON membership_guardian_links (membership_id);

CREATE TABLE membership_contact_preferences (
    id             VARCHAR(24)  PRIMARY KEY,
    membership_id  VARCHAR(24)  NOT NULL REFERENCES membership_memberships (id),
    channel_code   VARCHAR(8)   NOT NULL,
    language_code  VARCHAR(3)   NOT NULL,
    opted_in       BOOLEAN      NOT NULL
);

CREATE INDEX membership_contact_preferences_membership_id_idx ON membership_contact_preferences (membership_id);
