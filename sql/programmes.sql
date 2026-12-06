-- Programmes: tables used by loans/programmes/stores.py

CREATE TABLE programmes_venues (
    id         VARCHAR(24)  PRIMARY KEY,
    branch_id  VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    label      VARCHAR(60)  NOT NULL,
    seats      INTEGER      NOT NULL CHECK (seats BETWEEN 1 AND 400)
);

CREATE INDEX programmes_venues_branch_id_idx ON programmes_venues (branch_id);

CREATE TABLE programmes_programmes (
    id             VARCHAR(24)  PRIMARY KEY,
    title          VARCHAR(120) NOT NULL,
    audience_code  VARCHAR(8)   NOT NULL,
    branch_id      VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    starts_on      DATE         NOT NULL,
    ends_on        DATE         NOT NULL
);

CREATE INDEX programmes_programmes_branch_id_idx ON programmes_programmes (branch_id);

CREATE TABLE programmes_programme_sessions (
    id            VARCHAR(24)  PRIMARY KEY,
    programme_id  VARCHAR(24)  NOT NULL REFERENCES programmes_programmes (id),
    venue_id      VARCHAR(24)  NOT NULL REFERENCES programmes_venues (id),
    held_on       DATE         NOT NULL,
    starts_at     CHAR(5)      NOT NULL,
    capacity      INTEGER      NOT NULL CHECK (capacity BETWEEN 1 AND 400)
);

CREATE INDEX programmes_programme_sessions_programme_id_idx ON programmes_programme_sessions (programme_id);
CREATE INDEX programmes_programme_sessions_venue_id_idx ON programmes_programme_sessions (venue_id);

CREATE TABLE programmes_programme_bookings (
    id                    VARCHAR(24)  PRIMARY KEY,
    programme_session_id  VARCHAR(24)  NOT NULL REFERENCES programmes_programme_sessions (id),
    member_id             VARCHAR(12)  NOT NULL REFERENCES members (id),
    booked_on             DATE         NOT NULL,
    status                VARCHAR(16)  NOT NULL
);

CREATE INDEX programmes_programme_bookings_programme_session_id_idx ON programmes_programme_bookings (programme_session_id);
CREATE INDEX programmes_programme_bookings_member_id_idx ON programmes_programme_bookings (member_id);

CREATE TABLE programmes_session_feedback (
    id                    VARCHAR(24)  PRIMARY KEY,
    programme_session_id  VARCHAR(24)  NOT NULL REFERENCES programmes_programme_sessions (id),
    score                 INTEGER      NOT NULL CHECK (score BETWEEN 1 AND 5),
    comment_code          VARCHAR(12)
);

CREATE INDEX programmes_session_feedback_programme_session_id_idx ON programmes_session_feedback (programme_session_id);
