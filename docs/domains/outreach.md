# Outreach

Takes the libraries out to the community: campaigns, visits to community venues, leaflet print runs, community partners and the log of contact with them.

The code is in `loans/outreach/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`OutreachDesk`) and the HTTP endpoints in `api.py`, mounted under `/outreach`. The tables are in `sql/outreach.sql`.

## Records

| Record | Table | Fields |
|---|---|---|
| `Campaign` | `outreach_campaigns` | code, label, starts_on, ends_on |
| `OutreachVisit` | `outreach_outreach_visits` | campaign_id (a `Campaign`), venue_label, visited_on, people_reached |
| `LeafletRun` | `outreach_leaflet_runs` | campaign_id (a `Campaign`), printed_on, copies |
| `CommunityPartner` | `outreach_community_partners` | name, kind_code |
| `PartnerContactLog` | `outreach_partner_contact_logs` | community_partner_id (a `CommunityPartner`), contacted_on, channel_code |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_CAMPAIGN_DAYS` | 92 | days from `Campaign.starts_on` to `ends_on` | Campaigns are planned and reported a quarter at a time, so none runs longer than 92 days. |
| `MAX_LEAFLETS_PER_RUN` | 5,000 | `LeafletRun.copies`, highest value | The print budget is agreed per run; above 5,000 copies the job goes to the council's print contract instead of the local printer. |

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/outreach/campaigns` | add a campaign |
| GET | `/outreach/campaigns/{id}` | one campaign |
| GET | `/outreach/campaigns` | a page of campaigns |
| DELETE | `/outreach/campaigns/{id}` | delete a campaign |
| POST | `/outreach/outreach-visits` | add a outreach visit |
| GET | `/outreach/outreach-visits/{id}` | one outreach visit |
| GET | `/outreach/outreach-visits` | a page of outreach visits |
| GET | `/outreach/outreach-visits/by-campaign-id/{id}` | the outreach visits of one campaign |
| DELETE | `/outreach/outreach-visits/{id}` | delete a outreach visit |
| POST | `/outreach/leaflet-runs` | add a leaflet run |
| GET | `/outreach/leaflet-runs/{id}` | one leaflet run |
| GET | `/outreach/leaflet-runs` | a page of leaflet runs |
| GET | `/outreach/leaflet-runs/by-campaign-id/{id}` | the leaflet runs of one campaign |
| DELETE | `/outreach/leaflet-runs/{id}` | delete a leaflet run |
| POST | `/outreach/community-partners` | add a community partner |
| GET | `/outreach/community-partners/{id}` | one community partner |
| GET | `/outreach/community-partners` | a page of community partners |
| DELETE | `/outreach/community-partners/{id}` | delete a community partner |
| POST | `/outreach/partner-contact-logs` | add a partner contact log |
| GET | `/outreach/partner-contact-logs/{id}` | one partner contact log |
| GET | `/outreach/partner-contact-logs` | a page of partner contact logs |
| GET | `/outreach/partner-contact-logs/by-community-partner-id/{id}` | the partner contact logs of one community partner |
| DELETE | `/outreach/partner-contact-logs/{id}` | delete a partner contact log |
