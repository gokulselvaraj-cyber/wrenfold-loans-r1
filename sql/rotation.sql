-- Stock rotation: tables used by loans/rotation/stores.py

CREATE TABLE rotation_rotation_plans (
    id         VARCHAR(24)  PRIMARY KEY,
    label      VARCHAR(80)  NOT NULL,
    starts_on  DATE         NOT NULL,
    ends_on    DATE         NOT NULL
);

CREATE TABLE rotation_rotation_batches (
    id                VARCHAR(24)  PRIMARY KEY,
    rotation_plan_id  VARCHAR(24)  NOT NULL REFERENCES rotation_rotation_plans (id),
    from_branch_id    VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    to_branch_id      VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    planned_on        DATE         NOT NULL,
    status            VARCHAR(16)  NOT NULL
);

CREATE INDEX rotation_rotation_batches_rotation_plan_id_idx ON rotation_rotation_batches (rotation_plan_id);
CREATE INDEX rotation_rotation_batches_from_branch_id_idx ON rotation_rotation_batches (from_branch_id);
CREATE INDEX rotation_rotation_batches_to_branch_id_idx ON rotation_rotation_batches (to_branch_id);

CREATE TABLE rotation_rotation_lines (
    id                 VARCHAR(24)  PRIMARY KEY,
    rotation_batch_id  VARCHAR(24)  NOT NULL REFERENCES rotation_rotation_batches (id),
    copy_id            VARCHAR(24)  NOT NULL REFERENCES catalogue_copies (id)
);

CREATE INDEX rotation_rotation_lines_rotation_batch_id_idx ON rotation_rotation_lines (rotation_batch_id);
CREATE INDEX rotation_rotation_lines_copy_id_idx ON rotation_rotation_lines (copy_id);

CREATE TABLE rotation_weeding_lists (
    id           VARCHAR(24)  PRIMARY KEY,
    branch_id    VARCHAR(24)  NOT NULL REFERENCES branches_branches (id),
    prepared_on  DATE         NOT NULL,
    status       VARCHAR(16)  NOT NULL
);

CREATE INDEX rotation_weeding_lists_branch_id_idx ON rotation_weeding_lists (branch_id);

CREATE TABLE rotation_weeding_lines (
    id               VARCHAR(24)  PRIMARY KEY,
    weeding_list_id  VARCHAR(24)  NOT NULL REFERENCES rotation_weeding_lists (id),
    copy_id          VARCHAR(24)  NOT NULL REFERENCES catalogue_copies (id),
    reason_code      VARCHAR(12)  NOT NULL
);

CREATE INDEX rotation_weeding_lines_weeding_list_id_idx ON rotation_weeding_lines (weeding_list_id);
CREATE INDEX rotation_weeding_lines_copy_id_idx ON rotation_weeding_lines (copy_id);
