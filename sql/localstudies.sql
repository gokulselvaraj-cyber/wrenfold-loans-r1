-- Local studies: tables used by loans/localstudies/stores.py

CREATE TABLE localstudies_archive_collections (
    id           VARCHAR(24)  PRIMARY KEY,
    code         VARCHAR(12)  NOT NULL,
    title        VARCHAR(200) NOT NULL,
    date_range   VARCHAR(40)  NOT NULL,
    access_code  VARCHAR(8)   NOT NULL
);

CREATE TABLE localstudies_archive_boxes (
    id                     VARCHAR(24)  PRIMARY KEY,
    archive_collection_id  VARCHAR(24)  NOT NULL REFERENCES localstudies_archive_collections (id),
    box_label              VARCHAR(16)  NOT NULL,
    store_location         VARCHAR(40)  NOT NULL
);

CREATE INDEX localstudies_archive_boxes_archive_collection_id_idx ON localstudies_archive_boxes (archive_collection_id);

CREATE TABLE localstudies_archive_items (
    id              VARCHAR(24)  PRIMARY KEY,
    archive_box_id  VARCHAR(24)  NOT NULL REFERENCES localstudies_archive_boxes (id),
    item_label      VARCHAR(20)  NOT NULL,
    description     VARCHAR(200) NOT NULL,
    fragile         BOOLEAN      NOT NULL
);

CREATE INDEX localstudies_archive_items_archive_box_id_idx ON localstudies_archive_items (archive_box_id);

CREATE TABLE localstudies_reading_room_requests (
    id               VARCHAR(24)  PRIMARY KEY,
    archive_item_id  VARCHAR(24)  NOT NULL REFERENCES localstudies_archive_items (id),
    member_id        VARCHAR(12)  NOT NULL REFERENCES members (id),
    requested_for    DATE         NOT NULL,
    status           VARCHAR(16)  NOT NULL
);

CREATE INDEX localstudies_reading_room_requests_archive_item_id_idx ON localstudies_reading_room_requests (archive_item_id);
CREATE INDEX localstudies_reading_room_requests_member_id_idx ON localstudies_reading_room_requests (member_id);

CREATE TABLE localstudies_digitisation_jobs (
    id               VARCHAR(24)  PRIMARY KEY,
    archive_item_id  VARCHAR(24)  NOT NULL REFERENCES localstudies_archive_items (id),
    requested_on     DATE         NOT NULL,
    pages            INTEGER      NOT NULL CHECK (pages BETWEEN 1 AND 2000),
    status           VARCHAR(16)  NOT NULL
);

CREATE INDEX localstudies_digitisation_jobs_archive_item_id_idx ON localstudies_digitisation_jobs (archive_item_id);
