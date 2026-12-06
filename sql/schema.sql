CREATE TABLE members (
    id          VARCHAR(12) PRIMARY KEY,
    full_name   VARCHAR(120) NOT NULL,
    branch_code VARCHAR(8)   NOT NULL,
    joined_on   DATE         NOT NULL
);

CREATE TABLE titles (
    id        VARCHAR(12) PRIMARY KEY,
    title     VARCHAR(200) NOT NULL,
    author    VARCHAR(120)
);

CREATE TABLE items (
    id          VARCHAR(12) PRIMARY KEY,
    title_id    VARCHAR(12) NOT NULL,
    branch_code VARCHAR(8)  NOT NULL
);

CREATE TABLE loans (
    id         INTEGER PRIMARY KEY,
    member_id  VARCHAR(12) NOT NULL,
    item_id    VARCHAR(12) NOT NULL,
    due_on     DATE        NOT NULL,
    state      VARCHAR(10) NOT NULL
);
