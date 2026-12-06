-- Home library service: tables used by loans/homeservice/stores.py

CREATE TABLE homeservice_home_routes (
    id       VARCHAR(24)  PRIMARY KEY,
    code     VARCHAR(8)   NOT NULL,
    label    VARCHAR(80)  NOT NULL,
    weekday  INTEGER      NOT NULL CHECK (weekday BETWEEN 0 AND 6)
);

CREATE TABLE homeservice_home_reader_profiles (
    id               VARCHAR(24)  PRIMARY KEY,
    member_id        VARCHAR(12)  NOT NULL REFERENCES members (id),
    home_route_id    VARCHAR(24)  NOT NULL REFERENCES homeservice_home_routes (id),
    large_print      BOOLEAN      NOT NULL,
    audio            BOOLEAN      NOT NULL,
    items_per_visit  INTEGER      NOT NULL CHECK (items_per_visit BETWEEN 1 AND 20)
);

CREATE INDEX homeservice_home_reader_profiles_home_route_id_idx ON homeservice_home_reader_profiles (home_route_id);
CREATE INDEX homeservice_home_reader_profiles_member_id_idx ON homeservice_home_reader_profiles (member_id);

CREATE TABLE homeservice_home_visits (
    id                      VARCHAR(24)  PRIMARY KEY,
    home_route_id           VARCHAR(24)  NOT NULL REFERENCES homeservice_home_routes (id),
    home_reader_profile_id  VARCHAR(24)  NOT NULL REFERENCES homeservice_home_reader_profiles (id),
    visit_date              DATE         NOT NULL,
    status                  VARCHAR(16)  NOT NULL
);

CREATE INDEX homeservice_home_visits_home_route_id_idx ON homeservice_home_visits (home_route_id);
CREATE INDEX homeservice_home_visits_home_reader_profile_id_idx ON homeservice_home_visits (home_reader_profile_id);

CREATE TABLE homeservice_visit_items (
    id             VARCHAR(24)  PRIMARY KEY,
    home_visit_id  VARCHAR(24)  NOT NULL REFERENCES homeservice_home_visits (id),
    copy_id        VARCHAR(24)  NOT NULL REFERENCES catalogue_copies (id)
);

CREATE INDEX homeservice_visit_items_home_visit_id_idx ON homeservice_visit_items (home_visit_id);
CREATE INDEX homeservice_visit_items_copy_id_idx ON homeservice_visit_items (copy_id);

CREATE TABLE homeservice_driver_shifts (
    id             VARCHAR(24)  PRIMARY KEY,
    home_route_id  VARCHAR(24)  NOT NULL REFERENCES homeservice_home_routes (id),
    shift_date     DATE         NOT NULL,
    starts_at      CHAR(5)      NOT NULL,
    stops_planned  INTEGER      NOT NULL CHECK (stops_planned BETWEEN 1 AND 40)
);

CREATE INDEX homeservice_driver_shifts_home_route_id_idx ON homeservice_driver_shifts (home_route_id);
