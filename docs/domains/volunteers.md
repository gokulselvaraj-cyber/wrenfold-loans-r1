# Volunteers

Organises volunteers: the roles they fill, the shifts on offer, who signed up to each shift, the training modules and who has completed them.

The code is in `loans/volunteers/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`VolunteersDesk`) and the HTTP endpoints in `api.py`, mounted under `/volunteers`. The tables are in `sql/volunteers.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `VolunteerRole` | `volunteers_volunteer_roles` | code, label, needs_check |
| `VolunteerShift` | `volunteers_volunteer_shifts` | volunteer_role_id (a `VolunteerRole`), branch_id (a `Branch`), shift_date, starts_at, hours |
| `ShiftSignup` | `volunteers_shift_signups` | volunteer_shift_id (a `VolunteerShift`), volunteer_ref, signed_up_on |
| `TrainingModule` | `volunteers_training_modules` | code, label, valid_months |
| `TrainingRecord` | `volunteers_training_records` | training_module_id (a `TrainingModule`), volunteer_ref, completed_on |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_VOLUNTEER_SHIFT_HOURS` | 4 | `VolunteerShift.hours`, highest value | The volunteering policy caps a shift at four hours so that no volunteer stands in for a paid post. |
| `MAX_SIGNUPS_PER_SHIFT` | 6 | `ShiftSignup` records sharing one `volunteer_shift_id` | Six volunteers is the most a branch supervisor can look after at once. |

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/volunteers/volunteer-roles` | add a volunteer role |
| GET | `/volunteers/volunteer-roles/{id}` | one volunteer role |
| GET | `/volunteers/volunteer-roles` | a page of volunteer roles |
| DELETE | `/volunteers/volunteer-roles/{id}` | delete a volunteer role |
| POST | `/volunteers/volunteer-shifts` | add a volunteer shift |
| GET | `/volunteers/volunteer-shifts/{id}` | one volunteer shift |
| GET | `/volunteers/volunteer-shifts` | a page of volunteer shifts |
| GET | `/volunteers/volunteer-shifts/by-volunteer-role-id/{id}` | the volunteer shifts of one volunteer role |
| GET | `/volunteers/volunteer-shifts/by-branch-id/{id}` | the volunteer shifts of one branch |
| DELETE | `/volunteers/volunteer-shifts/{id}` | delete a volunteer shift |
| POST | `/volunteers/shift-signups` | add a shift signup |
| GET | `/volunteers/shift-signups/{id}` | one shift signup |
| GET | `/volunteers/shift-signups` | a page of shift signups |
| GET | `/volunteers/shift-signups/by-volunteer-shift-id/{id}` | the shift signups of one volunteer shift |
| DELETE | `/volunteers/shift-signups/{id}` | delete a shift signup |
| POST | `/volunteers/training-modules` | add a training module |
| GET | `/volunteers/training-modules/{id}` | one training module |
| GET | `/volunteers/training-modules` | a page of training modules |
| DELETE | `/volunteers/training-modules/{id}` | delete a training module |
| POST | `/volunteers/training-records` | add a training record |
| GET | `/volunteers/training-records/{id}` | one training record |
| GET | `/volunteers/training-records` | a page of training records |
| GET | `/volunteers/training-records/by-training-module-id/{id}` | the training records of one training module |
| DELETE | `/volunteers/training-records/{id}` | delete a training record |
