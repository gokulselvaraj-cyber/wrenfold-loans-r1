-- Volunteers: tables used by loans/volunteers/stores.py

CREATE TABLE volunteers_volunteer_roles (
    id           VARCHAR(24)  PRIMARY KEY,
    code         VARCHAR(12)  NOT NULL,
    label        VARCHAR(80)  NOT NULL,
    needs_check  BOOLEAN      NOT NULL
);

CREATE TABLE volunteers_volunteer_shifts (
    id                 VARCHAR(24)  PRIMARY KEY,
    volunteer_role_id  VARCHAR(24)  NOT NULL REFERENCES volunteers_volunteer_roles (id),
    branch_id          VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    shift_date         DATE         NOT NULL,
    starts_at          CHAR(5)      NOT NULL,
    hours              INTEGER      NOT NULL CHECK (hours BETWEEN 1 AND 8)
);

CREATE INDEX volunteers_volunteer_shifts_volunteer_role_id_idx ON volunteers_volunteer_shifts (volunteer_role_id);
CREATE INDEX volunteers_volunteer_shifts_branch_id_idx ON volunteers_volunteer_shifts (branch_id);

CREATE TABLE volunteers_shift_signups (
    id                  VARCHAR(24)  PRIMARY KEY,
    volunteer_shift_id  VARCHAR(24)  NOT NULL REFERENCES volunteers_volunteer_shifts (id),
    volunteer_ref       VARCHAR(12)  NOT NULL,
    signed_up_on        DATE         NOT NULL
);

CREATE INDEX volunteers_shift_signups_volunteer_shift_id_idx ON volunteers_shift_signups (volunteer_shift_id);

CREATE TABLE volunteers_training_modules (
    id            VARCHAR(24)  PRIMARY KEY,
    code          VARCHAR(12)  NOT NULL,
    label         VARCHAR(80)  NOT NULL,
    valid_months  INTEGER      NOT NULL CHECK (valid_months BETWEEN 1 AND 60)
);

CREATE TABLE volunteers_training_records (
    id                  VARCHAR(24)  PRIMARY KEY,
    training_module_id  VARCHAR(24)  NOT NULL REFERENCES volunteers_training_modules (id),
    volunteer_ref       VARCHAR(12)  NOT NULL,
    completed_on        DATE         NOT NULL
);

CREATE INDEX volunteers_training_records_training_module_id_idx ON volunteers_training_records (training_module_id);
