-- Book clubs: tables used by loans/bookclubs/stores.py

CREATE TABLE bookclubs_book_clubs (
    id             VARCHAR(24)  PRIMARY KEY,
    code           VARCHAR(8)   NOT NULL,
    label          VARCHAR(80)  NOT NULL,
    branch_id      VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    meets_weekday  INTEGER      NOT NULL CHECK (meets_weekday BETWEEN 0 AND 6)
);

CREATE INDEX bookclubs_book_clubs_branch_id_idx ON bookclubs_book_clubs (branch_id);

CREATE TABLE bookclubs_book_sets (
    id          VARCHAR(24)  PRIMARY KEY,
    set_code    VARCHAR(12)  NOT NULL,
    edition_id  VARCHAR(24)  NOT NULL REFERENCES catalogue_editions (id),
    copies      INTEGER      NOT NULL CHECK (copies BETWEEN 1 AND 30)
);

CREATE INDEX bookclubs_book_sets_edition_id_idx ON bookclubs_book_sets (edition_id);

CREATE TABLE bookclubs_set_bookings (
    id            VARCHAR(24)  PRIMARY KEY,
    book_set_id   VARCHAR(24)  NOT NULL REFERENCES bookclubs_book_sets (id),
    book_club_id  VARCHAR(24)  NOT NULL REFERENCES bookclubs_book_clubs (id),
    starts_on     DATE         NOT NULL,
    ends_on       DATE         NOT NULL,
    status        VARCHAR(16)  NOT NULL
);

CREATE INDEX bookclubs_set_bookings_book_set_id_idx ON bookclubs_set_bookings (book_set_id);
CREATE INDEX bookclubs_set_bookings_book_club_id_idx ON bookclubs_set_bookings (book_club_id);

CREATE TABLE bookclubs_club_meetings (
    id            VARCHAR(24)  PRIMARY KEY,
    book_club_id  VARCHAR(24)  NOT NULL REFERENCES bookclubs_book_clubs (id),
    met_on        DATE         NOT NULL,
    attendees     INTEGER      NOT NULL CHECK (attendees BETWEEN 0 AND 60)
);

CREATE INDEX bookclubs_club_meetings_book_club_id_idx ON bookclubs_club_meetings (book_club_id);

CREATE TABLE bookclubs_set_damage_notes (
    id               VARCHAR(24)  PRIMARY KEY,
    book_set_id      VARCHAR(24)  NOT NULL REFERENCES bookclubs_book_sets (id),
    noted_on         DATE         NOT NULL,
    copies_affected  INTEGER      NOT NULL CHECK (copies_affected BETWEEN 1 AND 30)
);

CREATE INDEX bookclubs_set_damage_notes_book_set_id_idx ON bookclubs_set_damage_notes (book_set_id);
