# Statistics

Collects the figures the council and the national return ask for: daily footfall, issue and enquiry tallies, public wifi sessions and the monthly return built from them.

The code is in `loans/statistics/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`StatisticsDesk`) and the HTTP endpoints in `api.py`, mounted under `/statistics`. The tables are in `sql/statistics.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `DailyFootfall` | `statistics_daily_footfall` | branch_id (a `Branch`), counted_on, visitors |
| `IssueTally` | `statistics_issue_tallies` | branch_id (a `Branch`), counted_on, issues, returns |
| `EnquiryTally` | `statistics_enquiry_tallies` | branch_id (a `Branch`), counted_on, enquiries, channel_code |
| `WifiSessionTally` | `statistics_wifi_session_tallies` | branch_id (a `Branch`), counted_on, sessions |
| `MonthlyReturn` | `statistics_monthly_returns` | return_month, prepared_on, status |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_DAILY_VISITORS` | 15,000 | `DailyFootfall.visitors`, highest value | The central library's busiest day on record had about 9,000 visitors; a count above 15,000 is a door-counter fault and is held for checking. |

## Status changes

`MonthlyReturn.status` (`MONTHLY_RETURN_MOVES`): draft to checked; checked to draft, submitted; submitted is final. A return is checked by a second person before it is submitted; once submitted it is corrected only by the next month's return.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/statistics/daily-footfall` | add a daily footfall |
| GET | `/statistics/daily-footfall/{id}` | one daily footfall |
| GET | `/statistics/daily-footfall` | a page of daily footfall |
| GET | `/statistics/daily-footfall/by-branch-id/{id}` | the daily footfall of one branch |
| DELETE | `/statistics/daily-footfall/{id}` | delete a daily footfall |
| POST | `/statistics/issue-tallies` | add a issue tally |
| GET | `/statistics/issue-tallies/{id}` | one issue tally |
| GET | `/statistics/issue-tallies` | a page of issue tallies |
| GET | `/statistics/issue-tallies/by-branch-id/{id}` | the issue tallies of one branch |
| DELETE | `/statistics/issue-tallies/{id}` | delete a issue tally |
| POST | `/statistics/enquiry-tallies` | add a enquiry tally |
| GET | `/statistics/enquiry-tallies/{id}` | one enquiry tally |
| GET | `/statistics/enquiry-tallies` | a page of enquiry tallies |
| GET | `/statistics/enquiry-tallies/by-branch-id/{id}` | the enquiry tallies of one branch |
| DELETE | `/statistics/enquiry-tallies/{id}` | delete a enquiry tally |
| POST | `/statistics/wifi-session-tallies` | add a wifi session tally |
| GET | `/statistics/wifi-session-tallies/{id}` | one wifi session tally |
| GET | `/statistics/wifi-session-tallies` | a page of wifi session tallies |
| GET | `/statistics/wifi-session-tallies/by-branch-id/{id}` | the wifi session tallies of one branch |
| DELETE | `/statistics/wifi-session-tallies/{id}` | delete a wifi session tally |
| POST | `/statistics/monthly-returns` | add a monthly return |
| GET | `/statistics/monthly-returns/{id}` | one monthly return |
| GET | `/statistics/monthly-returns` | a page of monthly returns |
| POST | `/statistics/monthly-returns/{id}/status?to=` | move to another status |
