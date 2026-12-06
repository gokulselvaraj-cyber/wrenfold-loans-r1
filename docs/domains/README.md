# Back-office domains

Each package under `loans/` below serves one part of the libraries' back office. Every package has the same shape: records (`models.py`), rules with their reasons (`rules.py`, explained in the page linked here), storage (`stores.py`), operations (`desk.py`) and HTTP endpoints (`api.py`).

| Package | Page | What it covers |
|---|---|---|
| `loans/catalogue/` | [Catalogue](catalogue.md) | Holds what the libraries own: works, their editions, the physical copies on the shelves, the subject headings used to browse them and the series they belong to. |
| `loans/membership/` | [Membership](membership.md) | Records who may borrow: membership categories, each person's membership and library cards, the adult linked to a child's membership and how each member likes to be contacted. |
| `loans/branches/` | [Branches](branches.md) | Describes the places the service runs from: branches, their opening sessions, planned closures, the counters inside them and the mobile library's stops. |
| `loans/transfers/` | [Transfers](transfers.md) | Moves copies between branches: a request for a copy to go elsewhere, the crates it travels in, the lines of each crate, the van runs that carry them and the receipt at the other end. |
| `loans/acquisitions/` | [Acquisitions](acquisitions.md) | Buys new stock: suppliers, the yearly funds money comes from, purchase orders and their lines, and the suppliers' invoices. |
| `loans/accounts/` | [Member accounts](accounts.md) | Keeps each member's money matters: kinds of charge, charges raised, payments made, charges waived and payments refunded. |
| `loans/stocktake/` | [Stocktake](stocktake.md) | Checks the shelves against the catalogue: shelf counts, their lines, the differences found, copies withdrawn from stock and copies sent for repair. |
| `loans/programmes/` | [Programmes](programmes.md) | Runs the libraries' activities: programmes, their sessions, the bookings members make, the venues they are held in and the feedback after each session. |
| `loans/digital/` | [Digital lending](digital.md) | Lends e-books and e-audio: the licences bought for each edition, the loans made under them, the devices members read on, the waiting lists and the monthly usage the supplier is paid on. |
| `loans/interlending/` | [Inter-library lending](interlending.md) | Borrows from and lends to partner libraries: the partners, requests for items, the parcels sent out and back, and the partners' invoices. |
| `loans/volunteers/` | [Volunteers](volunteers.md) | Organises volunteers: the roles they fill, the shifts on offer, who signed up to each shift, the training modules and who has completed them. |
| `loans/homeservice/` | [Home library service](homeservice.md) | Takes books to members who cannot reach a branch: delivery routes, visits, each reader's profile, the items left at a visit and the drivers' shifts. |
| `loans/localstudies/` | [Local studies](localstudies.md) | Looks after the local history collection: collections, boxes, the items inside them, reading-room requests and digitisation jobs. |
| `loans/schools/` | [Schools library service](schools.md) | Serves the schools that subscribe: their accounts, the topic boxes lent to classes, what is in each box, visits to schools and the exchange rounds when boxes are swapped. |
| `loans/statistics/` | [Statistics](statistics.md) | Collects the figures the council and the national return ask for: daily footfall, issue and enquiry tallies, public wifi sessions and the monthly return built from them. |
| `loans/facilities/` | [Facilities](facilities.md) | Keeps the buildings running: buildings, the assets in them, fault reports, service contracts and safety inspections. |
| `loans/publicpc/` | [Public computers](publicpc.md) | Runs the public computers and printing: the machines, bookings, print jobs, print price bands and members' free print allowances. |
| `loans/suggestions/` | [Stock suggestions](suggestions.md) | Lets members suggest items to buy: the suggestions, votes for them, the stock team's reviews and the replies sent back. |
| `loans/bookclubs/` | [Book clubs](bookclubs.md) | Supports the book clubs that meet in branches: the clubs, the sets of copies they read, bookings of a set, the clubs' meetings and notes of damage found when a set comes back. |
| `loans/shop/` | [Branch shop](shop.md) | Sells small items at the counter: the tills, each till session, the items for sale, the sales and their lines. |
| `loans/outreach/` | [Outreach](outreach.md) | Takes the libraries out to the community: campaigns, visits to community venues, leaflet print runs, community partners and the log of contact with them. |
| `loans/rotation/` | [Stock rotation](rotation.md) | Keeps stock fresh across branches: rotation plans, the batches of copies moved under them and their lines, and the weeding lists of copies to take out of stock. |
