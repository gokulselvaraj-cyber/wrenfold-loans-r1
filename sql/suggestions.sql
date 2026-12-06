-- Stock suggestions: tables used by loans/suggestions/stores.py

CREATE TABLE suggestions_purchase_suggestions (
    id            VARCHAR(24)  PRIMARY KEY,
    member_id     VARCHAR(12)  NOT NULL REFERENCES members (id),
    title_text    VARCHAR(200) NOT NULL,
    suggested_on  DATE         NOT NULL,
    status        VARCHAR(16)  NOT NULL
);

CREATE INDEX suggestions_purchase_suggestions_member_id_idx ON suggestions_purchase_suggestions (member_id);

CREATE TABLE suggestions_suggestion_votes (
    id                      VARCHAR(24)  PRIMARY KEY,
    purchase_suggestion_id  VARCHAR(24)  NOT NULL REFERENCES suggestions_purchase_suggestions (id),
    member_id               VARCHAR(12)  NOT NULL REFERENCES members (id),
    voted_on                DATE         NOT NULL
);

CREATE INDEX suggestions_suggestion_votes_purchase_suggestion_id_idx ON suggestions_suggestion_votes (purchase_suggestion_id);
CREATE INDEX suggestions_suggestion_votes_member_id_idx ON suggestions_suggestion_votes (member_id);

CREATE TABLE suggestions_suggestion_reviews (
    id                      VARCHAR(24)  PRIMARY KEY,
    purchase_suggestion_id  VARCHAR(24)  NOT NULL REFERENCES suggestions_purchase_suggestions (id),
    reviewed_on             DATE         NOT NULL,
    decision_code           VARCHAR(12)  NOT NULL
);

CREATE INDEX suggestions_suggestion_reviews_purchase_suggestion_id_idx ON suggestions_suggestion_reviews (purchase_suggestion_id);

CREATE TABLE suggestions_suggestion_replies (
    id                      VARCHAR(24)  PRIMARY KEY,
    purchase_suggestion_id  VARCHAR(24)  NOT NULL REFERENCES suggestions_purchase_suggestions (id),
    sent_on                 DATE         NOT NULL,
    channel_code            VARCHAR(8)   NOT NULL
);

CREATE INDEX suggestions_suggestion_replies_purchase_suggestion_id_idx ON suggestions_suggestion_replies (purchase_suggestion_id);
