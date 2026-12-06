-- Statistics: tables used by loans/statistics/stores.py

CREATE TABLE statistics_daily_footfall (
    id          VARCHAR(24)  PRIMARY KEY,
    branch_id   VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    counted_on  DATE         NOT NULL,
    visitors    INTEGER      NOT NULL CHECK (visitors BETWEEN 0 AND 20000)
);

CREATE INDEX statistics_daily_footfall_branch_id_idx ON statistics_daily_footfall (branch_id);

CREATE TABLE statistics_issue_tallies (
    id          VARCHAR(24)  PRIMARY KEY,
    branch_id   VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    counted_on  DATE         NOT NULL,
    issues      INTEGER      NOT NULL CHECK (issues BETWEEN 0 AND 20000),
    returns     INTEGER      NOT NULL CHECK (returns BETWEEN 0 AND 20000)
);

CREATE INDEX statistics_issue_tallies_branch_id_idx ON statistics_issue_tallies (branch_id);

CREATE TABLE statistics_enquiry_tallies (
    id            VARCHAR(24)  PRIMARY KEY,
    branch_id     VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    counted_on    DATE         NOT NULL,
    enquiries     INTEGER      NOT NULL CHECK (enquiries BETWEEN 0 AND 5000),
    channel_code  VARCHAR(8)   NOT NULL
);

CREATE INDEX statistics_enquiry_tallies_branch_id_idx ON statistics_enquiry_tallies (branch_id);

CREATE TABLE statistics_wifi_session_tallies (
    id          VARCHAR(24)  PRIMARY KEY,
    branch_id   VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    counted_on  DATE         NOT NULL,
    sessions    INTEGER      NOT NULL CHECK (sessions BETWEEN 0 AND 20000)
);

CREATE INDEX statistics_wifi_session_tallies_branch_id_idx ON statistics_wifi_session_tallies (branch_id);

CREATE TABLE statistics_monthly_returns (
    id            VARCHAR(24)  PRIMARY KEY,
    return_month  VARCHAR(7)   NOT NULL,
    prepared_on   DATE         NOT NULL,
    status        VARCHAR(16)  NOT NULL
);
