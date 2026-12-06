-- Catalogue: tables used by loans/catalogue/stores.py

CREATE TABLE catalogue_subjects (
    id         VARCHAR(24)  PRIMARY KEY,
    code       VARCHAR(8)   NOT NULL,
    label      VARCHAR(80)  NOT NULL,
    parent_id  VARCHAR(24)  REFERENCES catalogue_subjects (id)
);

CREATE INDEX catalogue_subjects_parent_id_idx ON catalogue_subjects (parent_id);

CREATE TABLE catalogue_works (
    id               VARCHAR(24)  PRIMARY KEY,
    title            VARCHAR(200) NOT NULL,
    author_name      VARCHAR(120) NOT NULL,
    subject_id       VARCHAR(24)  NOT NULL REFERENCES catalogue_subjects (id),
    first_published  INTEGER      NOT NULL CHECK (first_published BETWEEN 1450 AND 2100),
    language_code    VARCHAR(3)   NOT NULL
);

CREATE INDEX catalogue_works_subject_id_idx ON catalogue_works (subject_id);

CREATE TABLE catalogue_series (
    id               VARCHAR(24)  PRIMARY KEY,
    name             VARCHAR(120) NOT NULL,
    publisher        VARCHAR(120) NOT NULL,
    planned_volumes  INTEGER      NOT NULL CHECK (planned_volumes BETWEEN 1 AND 200)
);

CREATE TABLE catalogue_editions (
    id              VARCHAR(24)  PRIMARY KEY,
    work_id         VARCHAR(24)  NOT NULL REFERENCES catalogue_works (id),
    publisher       VARCHAR(120) NOT NULL,
    published_year  INTEGER      NOT NULL CHECK (published_year BETWEEN 1450 AND 2100),
    format_code     VARCHAR(6)   NOT NULL,
    page_count      INTEGER      NOT NULL CHECK (page_count BETWEEN 1 AND 5000),
    series_id       VARCHAR(24)  REFERENCES catalogue_series (id)
);

CREATE INDEX catalogue_editions_work_id_idx ON catalogue_editions (work_id);
CREATE INDEX catalogue_editions_series_id_idx ON catalogue_editions (series_id);

CREATE TABLE catalogue_copies (
    id           VARCHAR(24)  PRIMARY KEY,
    edition_id   VARCHAR(24)  NOT NULL REFERENCES catalogue_editions (id),
    branch_code  VARCHAR(8)   NOT NULL,
    shelf_mark   VARCHAR(24)  NOT NULL,
    acquired_on  DATE         NOT NULL,
    status       VARCHAR(16)  NOT NULL
);

CREATE INDEX catalogue_copies_edition_id_idx ON catalogue_copies (edition_id);
