-- Outreach: tables used by loans/outreach/stores.py

CREATE TABLE outreach_campaigns (
    id         VARCHAR(24)  PRIMARY KEY,
    code       VARCHAR(12)  NOT NULL,
    label      VARCHAR(120) NOT NULL,
    starts_on  DATE         NOT NULL,
    ends_on    DATE         NOT NULL
);

CREATE TABLE outreach_outreach_visits (
    id              VARCHAR(24)  PRIMARY KEY,
    campaign_id     VARCHAR(24)  NOT NULL REFERENCES outreach_campaigns (id),
    venue_label     VARCHAR(120) NOT NULL,
    visited_on      DATE         NOT NULL,
    people_reached  INTEGER      NOT NULL CHECK (people_reached BETWEEN 0 AND 5000)
);

CREATE INDEX outreach_outreach_visits_campaign_id_idx ON outreach_outreach_visits (campaign_id);

CREATE TABLE outreach_leaflet_runs (
    id           VARCHAR(24)  PRIMARY KEY,
    campaign_id  VARCHAR(24)  NOT NULL REFERENCES outreach_campaigns (id),
    printed_on   DATE         NOT NULL,
    copies       INTEGER      NOT NULL CHECK (copies BETWEEN 1 AND 20000)
);

CREATE INDEX outreach_leaflet_runs_campaign_id_idx ON outreach_leaflet_runs (campaign_id);

CREATE TABLE outreach_community_partners (
    id         VARCHAR(24)  PRIMARY KEY,
    name       VARCHAR(120) NOT NULL,
    kind_code  VARCHAR(12)  NOT NULL
);

CREATE TABLE outreach_partner_contact_logs (
    id                    VARCHAR(24)  PRIMARY KEY,
    community_partner_id  VARCHAR(24)  NOT NULL REFERENCES outreach_community_partners (id),
    contacted_on          DATE         NOT NULL,
    channel_code          VARCHAR(8)   NOT NULL
);

CREATE INDEX outreach_partner_contact_logs_community_partner_id_idx ON outreach_partner_contact_logs (community_partner_id);
